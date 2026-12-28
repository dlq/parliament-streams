"""Reachability audit for non-media links recorded in the catalogue."""

from __future__ import annotations

import hashlib
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from typing import Literal, TypedDict
from urllib.parse import urlsplit

from .healthcheck import fetch_url
from .inventory.identifier_checks import (
    PARLINE,
    WIKIDATA,
    IdentifierStatus,
    check_parline,
    check_wikidata,
)
from .models import Catalogue, FallbackCatalogue
from .schedule_collection import utc_timestamp

LinkStatus = Literal["reachable", "access_blocked", "not_found", "error", "deferred"]


class LinkAuditResult(TypedDict):
    url: str
    status: LinkStatus
    previous_status: LinkStatus | None
    review: str
    http_status: int | None
    failure_reason: str | None
    identifier_status: IdentifierStatus | None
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
    review_counts: dict[str, int]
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
        if any(
            marker in message
            for marker in (
                b"nodename nor servname",
                b"name or service not known",
                b"name resolution",
                b"getaddrinfo failed",
            )
        ):
            return "dns_error"
        return "request_error"
    if http_status == 429:
        return "rate_limited"
    if http_status == 403:
        page = body.lower()
        if b"<title>just a moment..." in page or b"cf-chl-" in page:
            return "browser_challenge"
        if b"<title>waf block page" in page or b"<title>azure waf" in page:
            return "firewall_block"
        return "forbidden"
    return "http_error" if http_status >= 400 else None


def _review(status: LinkStatus, prior: LinkAuditResult | None) -> str:
    """Keep observed HTTP status separate from conclusions across runs."""
    if status == "deferred":
        return "deferred"
    if not prior or prior["status"] == "deferred":
        return status
    before = prior["status"]
    if status == "reachable":
        return "reachable" if before == "reachable" else "recovered"
    if before == status:
        return {
            "not_found": "confirmed_not_found",
            "access_blocked": "repeated_access_block",
            "error": "repeated_error",
        }[status]
    if before == "reachable":
        if prior.get("previous_status") == status:
            return "intermittent"
        return "new_failure"
    return "changed_failure"


def audit_catalogue_links(
    catalogue: Catalogue,
    fallbacks: FallbackCatalogue | None = None,
    *,
    timeout: int = 12,
    retries: int = 0,
    workers: int = 8,
    previous: LinkAuditReport | None = None,
) -> LinkAuditReport:
    """Check each supporting URL once across the catalogue and its fallbacks."""
    grouped = catalogue_links(catalogue, fallbacks)
    prior_by_url = {row["url"]: row for row in previous["links"]} if previous else {}

    identifiers, ipu_paused = check_parline(
        (url for url, meta in grouped.items() if "identity_ipu_parline" in meta["roles"]),
        utc_timestamp()[:10],
        timeout,
    )
    wiki_ids, wiki_paused = check_wikidata(
        (url for url, meta in grouped.items() if "identity_wikidata" in meta["roles"]), timeout
    )
    identifiers.update(wiki_ids)

    def check(url: str, deferred: bool) -> LinkAuditResult:
        metadata = grouped[url]
        prior = prior_by_url.get(url)
        headers: dict[str, str]
        if deferred:
            http_status, headers, body, final_url, attempts = None, {}, b"", None, 0
        else:
            http_status, headers, body, final_url, attempts = fetch_url(
                url, timeout, 0 if url.startswith((WIKIDATA, PARLINE)) else retries
            )
        status: LinkStatus = "deferred" if deferred else _status(http_status)
        return {
            "url": url,
            "status": status,
            "previous_status": prior["status"] if prior else None,
            "review": _review(status, prior),
            "http_status": http_status,
            "failure_reason": "host_cooldown" if deferred else _failure_reason(http_status, body),
            "identifier_status": identifiers.get(url),
            "content_type": headers.get("content-type"),
            "response_bytes": len(body),
            "body_sha256": hashlib.sha256(body).hexdigest() if status == "reachable" else None,
            "final_url": final_url,
            "attempts": attempts,
            "channel_ids": sorted(metadata["channel_ids"]),
            "fallback_ids": sorted(metadata["fallback_ids"]),
            "roles": sorted(metadata["roles"]),
        }

    def check_host(urls: list[str]) -> list[LinkAuditResult]:
        # Keep other hosts moving while a busy directory is paced or paused.
        wiki = urls[0].startswith(WIKIDATA)
        paused = (wiki and wiki_paused) or (urls[0].startswith(PARLINE) and ipu_paused)
        checked = []
        for url in urls:
            if wiki and not paused:
                time.sleep(1)
            row = check(url, paused)
            checked.append(row)
            if row["http_status"] == 429:
                paused = True
        return checked

    hosts: dict[str, list[str]] = defaultdict(list)
    for url in sorted(grouped):
        hosts[urlsplit(url).hostname or ""].append(url)
    queues = sorted(hosts.values(), key=len, reverse=True)
    with ThreadPoolExecutor(max_workers=max(1, workers)) as executor:
        results = [row for batch in executor.map(check_host, queues) for row in batch]
    results.sort(key=lambda row: row["url"])

    counts = {status: 0 for status in ("reachable", "access_blocked", "not_found", "error")}
    for result in results:
        status = result["status"]
        counts[status] = counts.get(status, 0) + 1
    counts["links"] = len(results)
    return {
        "generated_at": utc_timestamp(),
        "counts": counts,
        "review_counts": dict(Counter(row["review"] for row in results)),
        "links": results,
    }
