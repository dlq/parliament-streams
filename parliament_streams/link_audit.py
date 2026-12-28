"""Reachability audit for non-media links recorded in the catalogue."""

from __future__ import annotations

import hashlib
from concurrent.futures import ThreadPoolExecutor
from typing import Literal, TypedDict

from .healthcheck import fetch_url
from .models import Catalogue, FallbackCatalogue
from .schedule_collection import utc_timestamp

LinkStatus = Literal["reachable", "access_blocked", "not_found", "error"]


class LinkAuditResult(TypedDict):
    url: str
    status: LinkStatus
    http_status: int | None
    failure_reason: str | None
    content_type: str | None
    response_bytes: int
    body_sha256: str | None
    final_url: str | None
    attempts: int
    channel_ids: list[str]
    fallback_ids: list[str]
    roles: list[str]


class LinkAuditReport(TypedDict):
    generated_at: str
    counts: dict[str, int]
    links: list[LinkAuditResult]


def catalogue_links(
    catalogue: Catalogue, fallbacks: FallbackCatalogue | None = None
) -> dict[str, dict[str, set[str]]]:
    """Return unique non-playback, non-EPG links with their catalogue roles."""
    grouped: dict[str, dict[str, set[str]]] = {}

    def record(url: str, role: str, *channel_ids: str, fallback_id: str | None = None) -> None:
        item = grouped.setdefault(
            url, {"channel_ids": set(), "fallback_ids": set(), "roles": set()}
        )
        item["channel_ids"].update(channel_ids)
        item["roles"].add(role)
        if fallback_id:
            item["fallback_ids"].add(fallback_id)

    for channel in catalogue["channels"]:
        channel_id = channel["id"]
        record(channel["official_url"], "official_page", channel_id)
        for url in channel["permission"]["evidence"]:
            record(url, "permission_evidence", channel_id)
        for source in channel["identity_sources"]:
            record(source["url"], f"identity_{source['source']}", channel_id)
        embed = channel.get("embed")
        if embed:
            record(embed["url"], "embed", channel_id)
            record(embed["live_url"], "embed_live_page", channel_id)
    if fallbacks is not None:
        for fallback in fallbacks["fallbacks"]:
            ids = fallback["related_channel_ids"]
            record(fallback["official_url"], "fallback_page", *ids, fallback_id=fallback["id"])
            for url in fallback["evidence_urls"]:
                record(url, "fallback_evidence", *ids, fallback_id=fallback["id"])
    return grouped


def _status(http_status: int | None) -> LinkStatus:
    if http_status is not None and http_status < 400:
        return "reachable"
    if http_status in {401, 403, 429}:
        return "access_blocked"
    if http_status in {404, 410}:
        return "not_found"
    return "error"


def _failure_reason(http_status: int | None, body: bytes) -> str | None:
    """Describe the failure without retaining server text or exception details."""
    if http_status is None:
        message = body.lower()
        if b"timed out" in message or b"timeout" in message:
            return "timeout"
        if b"certificate_verify_failed" in message:
            return "certificate_verification"
        return "request_error"
    if http_status == 403:
        page = body.lower()
        if b"<title>just a moment..." in page or b"cf-chl-" in page:
            return "browser_challenge"
        if b"<title>waf block page" in page:
            return "firewall_block"
        return "forbidden"
    return "http_error" if http_status >= 400 else None


def audit_catalogue_links(
    catalogue: Catalogue,
    fallbacks: FallbackCatalogue | None = None,
    *,
    timeout: int = 12,
    retries: int = 0,
    workers: int = 8,
) -> LinkAuditReport:
    """Check each supporting URL once across the catalogue and its fallbacks."""
    grouped = catalogue_links(catalogue, fallbacks)

    def check(item: tuple[str, dict[str, set[str]]]) -> LinkAuditResult:
        url, metadata = item
        http_status, headers, body, final_url, attempts = fetch_url(url, timeout, retries)
        status = _status(http_status)
        return {
            "url": url,
            "status": status,
            "http_status": http_status,
            "failure_reason": _failure_reason(http_status, body),
            "content_type": headers.get("content-type"),
            "response_bytes": len(body),
            "body_sha256": hashlib.sha256(body).hexdigest() if status == "reachable" else None,
            "final_url": final_url,
            "attempts": attempts,
            "channel_ids": sorted(metadata["channel_ids"]),
            "fallback_ids": sorted(metadata["fallback_ids"]),
            "roles": sorted(metadata["roles"]),
        }

    with ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        results = list(executor.map(check, sorted(grouped.items())))

    counts = {status: 0 for status in ("reachable", "access_blocked", "not_found", "error")}
    for result in results:
        counts[result["status"]] += 1
    counts["links"] = len(results)
    return {
        "generated_at": utc_timestamp(),
        "counts": counts,
        "links": results,
    }
