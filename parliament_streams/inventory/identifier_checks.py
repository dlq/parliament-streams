"""Corroborate catalogue identifiers independently of public page availability."""

from __future__ import annotations

import json
import re
import time
from collections.abc import Iterable
from typing import Literal
from urllib.parse import urlencode

from ..healthcheck import fetch_url
from .sources import ipu_api_url, parse_ipu_page

IdentifierStatus = Literal["confirmed", "unmatched", "unverified"]
WIKIDATA = "https://www.wikidata.org/"
PARLINE = "https://data.ipu.org/"


def check_parline(
    urls: Iterable[str], day: str, timeout: int
) -> tuple[dict[str, IdentifierStatus], bool]:
    """Match country references at country level and chamber references by exact code."""
    codes = {
        url: match.groups()
        for url in urls
        if (match := re.match(r"https://data\.ipu\.org/parliament/([A-Z]{2})/([^/]*)", url))
    }
    if not codes:
        return {}, False
    unknown: dict[str, IdentifierStatus] = dict.fromkeys(codes, "unverified")
    status, _, body, _, _ = fetch_url(ipu_api_url(day), timeout, 0, max_response_bytes=5_000_000)
    if status != 200:
        return unknown, status in (429, 503)
    try:
        page = parse_ipu_page(json.loads(body), {country for country, _ in codes.values()})
    except ValueError:
        return unknown, False
    if not page.complete:
        return unknown, False
    known = {(row.country_code, row.external_id) for row in page.chambers}
    known.update((row.country_code, "") for row in page.chambers)
    return {
        url: "confirmed" if code in known else "unmatched" for url, code in codes.items()
    }, False


def check_wikidata(urls: Iterable[str], timeout: int) -> tuple[dict[str, IdentifierStatus], bool]:
    """Check exact item IDs in serial batches. Stop on throttling, including maxlag."""
    items = {
        url: url.rsplit("/", 1)[1]
        for url in urls
        if re.fullmatch(r"https://www\.wikidata\.org/wiki/Q[1-9][0-9]*", url)
    }
    results: dict[str, IdentifierStatus] = dict.fromkeys(items, "unverified")
    keys = sorted(items)
    for start in range(0, len(keys), 50):
        if start:
            time.sleep(1)
        batch = keys[start : start + 50]
        query = urlencode(
            {
                "action": "wbgetentities",
                "ids": "|".join(items[u] for u in batch),
                "props": "info",
                "format": "json",
                "maxlag": 5,
            }
        )
        status, _, body, _, _ = fetch_url(WIKIDATA + "w/api.php?" + query, timeout, 0)
        if status in (429, 503):
            return results, True
        if status != 200:
            break
        try:
            payload = json.loads(body)
        except ValueError:
            break
        if not isinstance(payload, dict):
            break
        error = payload.get("error")
        if isinstance(error, dict) and error.get("code") in ("maxlag", "ratelimited"):
            return results, True
        entities = payload.get("entities")
        if not isinstance(entities, dict):
            break
        for url in batch:
            item = entities.get(items[url])
            if isinstance(item, dict):
                if "missing" in item:
                    results[url] = "unmatched"
                elif item.get("id") == items[url] and item.get("type") == "item":
                    results[url] = "confirmed"
    return results, False
