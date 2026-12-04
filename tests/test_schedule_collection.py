import copy
import json
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from email.message import Message
from pathlib import Path
from types import ModuleType
from unittest.mock import patch

from jsonschema import Draft202012Validator, FormatChecker

from parliament_streams import schedule_collection
from parliament_streams.epg_audit import audit_epg_sources

ROOT = Path(__file__).resolve().parents[1]


class ScheduleCollectionTests(unittest.TestCase):
    def test_legacy_six_hour_snapshot_remains_valid_after_cadence_change(self):
        with patch.object(schedule_collection, "SCRAPERS", {}):
            snapshot = schedule_collection.collect_schedules()
        self.assertEqual(snapshot["refresh_interval_hours"], 12)
        snapshot["refresh_interval_hours"] = 6
        with tempfile.TemporaryDirectory() as directory:
            schedule_collection.write_snapshot(Path(directory) / "previous.json", snapshot)

    def test_endpoint_audit_does_not_bypass_reviewed_access_demotion(self):
        catalogue = {
            "channels": [
                {
                    "id": "ny",
                    "epg_sources": [
                        {
                            "scraper": "new-york-senate-calendar",
                            "scraper_status": "implemented",
                            "access_status": "blocked",
                            "url": "https://www.nysenate.gov/session/calendar-download",
                            "method": "GET",
                        }
                    ],
                }
            ]
        }
        with patch("parliament_streams.epg_audit.fetch_text") as fetch:
            report = audit_epg_sources(catalogue)
        fetch.assert_not_called()
        self.assertEqual(report["sources"][0]["status"], "access_blocked")
        self.assertIn("probe skipped", report["sources"][0]["detail"])

    def test_access_cooldown_preserves_failure_evidence_and_retries_on_schedule(self):
        source = ModuleType("source")
        source.SOURCE = {
            "id": "source",
            "channel_ids": ["channel"],
            "url": "https://example.test/calendar",
            "access_retry_hours": 168,
        }
        source.parse = lambda _payload, now=None: {}
        now = datetime(2026, 11, 29, 8, tzinfo=UTC)
        attempts = []

        def blocked(*_args):
            attempts.append(1)
            raise RuntimeError("HTTP 403")

        with patch.object(schedule_collection, "SCRAPERS", {"source": source}):
            failed = schedule_collection.collect_schedules(now=now, fetcher=blocked)
            for hours in (6, 24, 167):
                failed = schedule_collection.collect_schedules(
                    now=now + timedelta(hours=hours), previous=failed, fetcher=blocked
                )
                result = failed["sources"]["source"]
                self.assertEqual(result["status"], "error")
                self.assertEqual(result["outcome_detail"], "access_retry_pending")
                self.assertEqual(result["duration_seconds"], 0)
                self.assertEqual(result["consecutive_failures"], 1)
                self.assertEqual(result["fetched_at"], "2026-11-29T08:00:00Z")
                self.assertEqual(result["next_retry_at"], "2026-12-06T08:00:00Z")
            self.assertEqual(len(attempts), 1)
            retried = schedule_collection.collect_schedules(
                now=now + timedelta(hours=168), previous=failed, fetcher=blocked
            )
            self.assertEqual(len(attempts), 2)
            self.assertEqual(retried["sources"]["source"]["consecutive_failures"], 2)
            recovered = schedule_collection.collect_schedules(
                now=now + timedelta(hours=336), previous=retried, fetcher=lambda *_args: "[]"
            )
            self.assertEqual(recovered["sources"]["source"]["status"], "empty")
            self.assertEqual(recovered["sources"]["source"]["consecutive_failures"], 0)
            self.assertNotIn("next_retry_at", recovered["sources"]["source"])
            with tempfile.TemporaryDirectory() as directory:
                schedule_collection.write_snapshot(Path(directory) / "snapshot.json", failed)

    def test_access_cooldown_does_not_delay_other_errors(self):
        source = ModuleType("source")
        source.SOURCE = {
            "id": "source",
            "url": "https://example.test/calendar",
            "access_retry_hours": 24,
        }
        now = datetime(2026, 11, 29, 8, tzinfo=UTC)
        with patch.object(schedule_collection, "SCRAPERS", {"source": source}):

            def broken(*_args):
                raise RuntimeError("HTTP 500")

            failed = schedule_collection.collect_schedules(now=now, fetcher=broken)
            retried = schedule_collection.collect_schedules(
                now=now + timedelta(hours=6), previous=failed, fetcher=broken
            )
        self.assertEqual(retried["sources"]["source"]["consecutive_failures"], 2)
        self.assertNotIn("next_retry_at", retried["sources"]["source"])

    def test_access_cooldown_does_not_refresh_or_extend_last_good_listings(self):
        source = ModuleType("source")
        source.SOURCE = {
            "id": "source",
            "url": "https://example.test/calendar",
            "access_retry_hours": 168,
        }
        source.parse = lambda _payload, now=None: {
            "channel": {
                "current_event_title": None,
                "current_event_time": None,
                "next_event_title": "Future meeting",
                "next_event_time": "Later",
                "next_event_start": "2026-12-01T08:00:00Z",
                "confidence": "fixture",
            }
        }
        now = datetime(2026, 11, 29, 8, tzinfo=UTC)
        with patch.object(schedule_collection, "SCRAPERS", {"source": source}):
            previous = schedule_collection.collect_schedules(now=now, fetcher=lambda *_: "fixture")

            def blocked(*_args):
                raise RuntimeError("HTTP 403")

            failed = schedule_collection.collect_schedules(
                now=now + timedelta(hours=6), previous=previous, fetcher=blocked
            )
            with patch.object(schedule_collection, "fetch_text") as unused:
                for hours in (12, 25):
                    failed = schedule_collection.collect_schedules(
                        now=now + timedelta(hours=hours), previous=failed, fetcher=unused
                    )
                    if hours == 12:
                        self.assertTrue(failed["channels"]["channel"]["stale"])
                        self.assertEqual(
                            failed["channels"]["channel"]["last_success_at"],
                            previous["generated_at"],
                        )
                    else:
                        self.assertEqual(failed["channels"], {})
                        self.assertFalse(failed["sources"]["source"]["used_last_good"])
                unused.assert_not_called()

    def test_epg_audit_deduplicates_and_classifies_sources(self):
        catalogue = {
            "schema_version": 1,
            "generated_from": "test",
            "generated_on": "2026-08-17",
            "description": "test",
            "channels": [
                {
                    "id": "one",
                    "epg_sources": [
                        {
                            "scraper": "planned",
                            "scraper_status": "planned",
                            "url": "https://example.test/schedule",
                            "method": "GET",
                            "kind": "calendar",
                        }
                    ],
                },
                {
                    "id": "two",
                    "epg_sources": [
                        {
                            "scraper": "planned",
                            "scraper_status": "planned",
                            "url": "https://example.test/schedule",
                            "method": "GET",
                            "kind": "calendar",
                        },
                        {
                            "scraper": "planned",
                            "scraper_status": "planned",
                            "url": "https://example.test/blocked",
                            "method": "GET",
                            "kind": "calendar",
                        },
                    ],
                },
            ],
        }

        def fetcher(spec, _timeout, _retries):
            if spec["url"].endswith("blocked"):
                raise RuntimeError("HTTP 403")
            return "schedule"

        with patch("parliament_streams.epg_audit.fetch_text", side_effect=fetcher):
            report = audit_epg_sources(
                catalogue,  # type: ignore[arg-type]
                now=datetime(2026, 8, 17, 12, tzinfo=UTC),
            )

        self.assertEqual(report["counts"]["sources"], 2)
        self.assertEqual(report["counts"]["reachable"], 1)
        self.assertEqual(report["counts"]["access_blocked"], 1)
        self.assertEqual(report["sources"][1]["channel_ids"], ["one", "two"])

    def test_collects_successful_sources_and_records_failures(self):
        good = ModuleType("good")
        good.SOURCE = {
            "id": "good",
            "channel_ids": ["channel"],
            "url": "https://example.test/schedule",
            "method": "GET",
        }
        good.parse = lambda _payload, now=None: {
            "channel": {
                "current_event_title": "Question period",
                "current_event_time": "Live now",
                "next_event_title": None,
                "next_event_time": None,
                "confidence": "fixture",
            }
        }
        broken = ModuleType("broken")
        broken.SOURCE = {
            "id": "broken",
            "channel_ids": ["missing"],
            "url": "https://example.test/broken",
            "method": "GET",
        }
        broken.parse = lambda _payload, now=None: {}

        def fetcher(spec, _timeout, _retries):
            if spec["url"].endswith("broken"):
                raise RuntimeError("temporary failure")
            return "fixture"

        with (
            patch.object(schedule_collection, "SCRAPERS", {"good": good, "broken": broken}),
            patch(
                "parliament_streams.schedule_collection.time.monotonic",
                side_effect=[10, 10.25, 20, 21.5],
            ),
        ):
            snapshot = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 17, 12, tzinfo=UTC), fetcher=fetcher
            )

        self.assertEqual(
            snapshot["counts"],
            {
                "ok": 1,
                "empty": 0,
                "error": 1,
                "channels": 1,
                "current": 1,
                "upcoming": 0,
                "complete": 0,
                "events": 1,
                "events_with_official_id": 0,
                "events_with_url": 0,
                "events_with_end": 0,
                "fresh_channels": 1,
                "stale_channels": 0,
            },
        )
        self.assertEqual(snapshot["channels"]["channel"]["scraper"], "good")
        self.assertEqual(
            snapshot["channels"]["channel"]["events"][0]["identifier_kind"],
            "generated",
        )
        self.assertEqual(snapshot["sources"]["good"]["event_count"], 1)
        self.assertEqual(snapshot["sources"]["good"]["channels_expected"], 1)
        self.assertEqual(snapshot["sources"]["broken"]["status"], "error")
        self.assertEqual(snapshot["sources"]["good"]["duration_seconds"], 0.25)
        self.assertEqual(snapshot["sources"]["broken"]["duration_seconds"], 1.5)

        schema = json.loads((ROOT / "schema/schedules.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator(schema, format_checker=FormatChecker()).validate(snapshot)

    def test_collector_supports_discovery_based_sources(self):
        discovered = ModuleType("discovered")
        discovered.SOURCE = {
            "id": "discovered",
            "channel_ids": ["channel"],
            "url": "https://example.test/index",
            "method": "GET",
        }
        discovered.collect = lambda _fetcher, _now, _timeout, _retries: (
            {
                "channel": {
                    "current_event_title": "Sitting",
                    "current_event_time": "10:00 AM ET",
                    "next_event_title": None,
                    "next_event_time": None,
                    "confidence": "fixture",
                }
            },
            ["https://example.test/index", "https://example.test/data.json"],
        )
        discovered.source_url_for_channel = lambda _channel_id, urls: urls[-1]
        with patch.object(schedule_collection, "SCRAPERS", {"discovered": discovered}):
            snapshot = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 17, 12, tzinfo=UTC)
            )
        self.assertEqual(snapshot["counts"]["ok"], 1)
        self.assertEqual(
            snapshot["channels"]["channel"]["source_url"],
            "https://example.test/data.json",
        )
        self.assertEqual(
            snapshot["sources"]["discovered"]["urls"][-1],
            "https://example.test/data.json",
        )

    def test_collector_preserves_human_time_when_event_has_no_timestamp(self):
        source = ModuleType("source")
        source.SOURCE = {
            "id": "source",
            "channel_ids": ["channel"],
            "url": "https://example.test/schedule",
            "method": "GET",
        }
        source.parse = lambda _payload, now=None: {
            "channel": {
                "current_event_title": None,
                "current_event_time": None,
                "next_event_title": "House next meets",
                "next_event_time": "Tuesday, 15 September 2026",
                "confidence": "fixture",
            }
        }
        with patch.object(schedule_collection, "SCRAPERS", {"source": source}):
            snapshot = schedule_collection.collect_schedules(
                now=datetime(2026, 9, 5, 12, tzinfo=UTC),
                fetcher=lambda *_args: "fixture",
            )

        self.assertEqual(
            snapshot["channels"]["channel"]["next_event_time"],
            "Tuesday, 15 September 2026",
        )

    def test_fetch_text_encodes_json_post(self):
        headers = Message()
        headers["Content-Type"] = "application/json; charset=utf-8"

        class Response:
            def __init__(self):
                self.headers = headers

            def read(self, _limit):
                return b'{"d": []}'

            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return False

        with patch.object(schedule_collection, "urlopen", return_value=Response()) as opener:
            result = schedule_collection.fetch_text(
                {
                    "url": "https://example.test/api",
                    "method": "POST",
                    "headers": {},
                    "body": {"codeLangue": "fr"},
                },
                timeout=2,
                retries=0,
            )
        self.assertEqual(result, '{"d": []}')
        request = opener.call_args.args[0]
        self.assertEqual(request.method, "POST")
        self.assertEqual(request.data, b'{"codeLangue": "fr"}')

    def test_write_snapshot_creates_json_file(self):
        with patch.object(schedule_collection, "SCRAPERS", {}):
            snapshot = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 17, 12, tzinfo=UTC)
            )
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "nested" / "schedules.json"
            schedule_collection.write_snapshot(output, snapshot)
            self.assertEqual(json.loads(output.read_text())["schema_version"], 3)

    def test_write_snapshot_rejects_malformed_products_before_writing(self):
        with patch.object(schedule_collection, "SCRAPERS", {}):
            snapshot = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 17, 12, tzinfo=UTC)
            )
        missing_sources = copy.deepcopy(snapshot)
        del missing_sources["sources"]
        invalid_timestamp = copy.deepcopy(snapshot)
        invalid_timestamp["generated_at"] = "not-a-timestamp"
        negative_count = copy.deepcopy(snapshot)
        negative_count["counts"]["events"] = -1
        with tempfile.TemporaryDirectory() as directory:
            existing = Path(directory) / "schedules.json"
            schedule_collection.write_snapshot(existing, snapshot)
            original_bytes = existing.read_bytes()
            new_output = Path(directory) / "new" / "schedules.json"
            for malformed in (missing_sources, invalid_timestamp, negative_count):
                with self.subTest(snapshot=malformed):
                    for output in (existing, new_output):
                        with self.assertRaisesRegex(ValueError, "Invalid schedule snapshot"):
                            schedule_collection.write_snapshot(output, malformed)
                    self.assertEqual(existing.read_bytes(), original_bytes)
                    self.assertFalse(new_output.parent.exists())

    def test_error_can_retain_unexpired_future_events_from_previous_snapshot(self):
        source = ModuleType("source")
        source.SOURCE = {
            "id": "source",
            "channel_ids": ["channel"],
            "url": "https://example.test/schedule",
            "method": "GET",
        }
        source.parse = lambda _payload, now=None: {
            "channel": {
                "current_event_title": None,
                "current_event_time": None,
                "next_event_title": "Committee meeting",
                "next_event_time": "6:00 PM",
                "next_event_start": "2026-08-17T18:00:00Z",
                "confidence": "fixture",
            }
        }
        with patch.object(schedule_collection, "SCRAPERS", {"source": source}):
            previous = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 17, 12, tzinfo=UTC),
                fetcher=lambda *_args: "fixture",
            )

            def broken_fetcher(*_args):
                raise RuntimeError("temporary failure")

            current = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 17, 13, tzinfo=UTC),
                fetcher=broken_fetcher,
                previous=previous,
            )

        self.assertTrue(current["channels"]["channel"]["stale"])
        self.assertEqual(current["channels"]["channel"]["current_event_title"], None)
        self.assertEqual(current["channels"]["channel"]["next_event_title"], "Committee meeting")
        self.assertTrue(current["sources"]["source"]["used_last_good"])
        self.assertEqual(current["sources"]["source"]["consecutive_failures"], 1)
        self.assertEqual(current["counts"]["stale_channels"], 1)

    def test_error_drops_expired_last_good_snapshot(self):
        source = ModuleType("source")
        source.SOURCE = {
            "id": "source",
            "channel_ids": ["channel"],
            "url": "https://example.test/schedule",
            "method": "GET",
        }
        source.parse = lambda _payload, now=None: {
            "channel": {
                "current_event_title": None,
                "current_event_time": None,
                "next_event_title": "Future sitting",
                "next_event_time": "Later",
                "next_event_start": "2026-08-20T18:00:00Z",
                "confidence": "fixture",
            }
        }
        with patch.object(schedule_collection, "SCRAPERS", {"source": source}):
            previous = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 17, 12, tzinfo=UTC),
                fetcher=lambda *_args: "fixture",
            )
            current = schedule_collection.collect_schedules(
                now=datetime(2026, 8, 19, 13, tzinfo=UTC),
                fetcher=lambda *_args: (_ for _ in ()).throw(RuntimeError("failure")),
                previous=previous,
            )

        self.assertEqual(current["channels"], {})
        self.assertFalse(current["sources"]["source"]["used_last_good"])


if __name__ == "__main__":
    unittest.main()
