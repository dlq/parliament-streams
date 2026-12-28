"""Read the dedicated ERT Vouli TV guide, including overnight broadcasts."""

from __future__ import annotations

import re
from datetime import UTC, date, datetime, timedelta
from html.parser import HTMLParser
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from .common import FetchRequest, ParsedSchedule, ScheduleEvent, ScraperSource, normalized_events

URL = "https://www.ert.gr/tv/program/vouli-tv/"
CHANNEL = "greece-hellenic-parliament-tv"
ATHENS = ZoneInfo("Europe/Athens")
SOURCE: ScraperSource = {
    "id": "ert-vouli-tv",
    "channel_ids": [CHANNEL],
    "url": URL,
    "method": "GET",
    "notes": "ERT Vouli TV broadcast days with explicit offset-bearing starts and stops.",
}


def _days(now: datetime) -> list[date]:
    today = now.astimezone(ATHENS).date()
    # The previous broadcast day usually continues until about 09:00 local time.
    return [today + timedelta(days=offset) for offset in (-1, 0, 1)]


def request_specs(now: datetime) -> list[FetchRequest]:
    return [{"url": f"{URL}?dt={day}", "method": "GET", "headers": {}} for day in _days(now)]


def source_url_for_channel(channel_id: str, urls: list[str]) -> str:
    return URL


def _time(value: str) -> datetime:
    stamp = datetime.strptime(value, "%Y-%m-%d %H:%M:%S%z")
    if stamp.utcoffset() != stamp.astimezone(ATHENS).utcoffset():
        raise ValueError("ERT broadcast offset disagrees with Europe/Athens")
    return stamp


class _Guide(HTMLParser):
    def __init__(self, day: date) -> None:
        super().__init__()
        self.day = day
        self.canonical = False
        self.events: list[ScheduleEvent] = []
        self.event: ScheduleEvent | None = None
        self.in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        fields = {key: value or "" for key, value in attrs}
        classes = fields.get("class", "").split()
        if tag == "link" and fields.get("rel") == "canonical":
            self.canonical = fields.get("href") in (URL, urlsplit(URL).path)
        if tag == "article" and (
            "broadcast" in classes or fields.get("id", "").startswith("broadcast_")
        ):
            match = re.fullmatch(r"broadcast_(\d+)", fields.get("id", ""))
            if not match or self.event is not None:
                raise ValueError("Invalid ERT broadcast identity")
            start = _time(fields.get("data-start-time", ""))
            end = _time(fields.get("data-end-time", ""))
            if end <= start or start.date() not in (self.day, self.day + timedelta(days=1)):
                raise ValueError("Invalid ERT broadcast interval")
            self.event = {
                "event_id": match[1],
                "start": start,
                "end": end,
                "title": "",
                "language": "el",
                "url": f"{URL}?dt={self.day}#{match[0]}",
            }
        if tag == "strong" and self.event is not None and "section-title" in classes:
            self.in_title = True

    def handle_data(self, data: str) -> None:
        if self.in_title and self.event is not None:
            self.event["title"] += data

    def handle_endtag(self, tag: str) -> None:
        if tag == "strong":
            self.in_title = False
        if tag == "article" and self.event is not None:
            self.event["title"] = " ".join(self.event["title"].split())
            if not self.event["title"] or self.in_title:
                raise ValueError("Missing ERT broadcast title")
            self.events.append(self.event)
            self.event = None


def parse(*payloads: str, now: datetime | None = None) -> ParsedSchedule:
    now = now or datetime.now(UTC)
    events: list[ScheduleEvent] = []
    seen: set[str] = set()
    for day, payload in zip(_days(now), payloads, strict=True):
        guide = _Guide(day)
        guide.feed(payload)
        guide.close()
        if not guide.canonical or guide.event is not None:
            raise ValueError("Invalid or incomplete ERT Vouli TV page")
        if not guide.events and "Δεν υπάρχει καταχωρημένο πρόγραμμα" in payload:
            continue
        if not guide.events or guide.events[0]["start"].date() != day:
            raise ValueError("Expected dated ERT Vouli TV broadcasts")
        for event in guide.events:
            if event["event_id"] in seen:
                raise ValueError("Duplicate ERT broadcast ID")
            seen.add(event["event_id"])
            events.append(event)
    if not events:
        return {}
    return {
        CHANNEL: {
            "current_event_title": None,
            "current_event_time": None,
            "next_event_title": None,
            "next_event_time": None,
            "confidence": "official_broadcast_schedule",
            "events": normalized_events(CHANNEL, events, now, source_timezone=ATHENS.key),
        }
    }
