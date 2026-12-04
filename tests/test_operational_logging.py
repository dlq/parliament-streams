"""Operational logs preserve outcomes without reproducing diagnostic secrets."""

from __future__ import annotations

import json
import tempfile
import unittest
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import patch

from parliament_streams.data_contracts import require_json_schema
from tools.record_operation import build_log, main, metrics

NOW = datetime(2026, 12, 4, 20, tzinfo=UTC)
ENV = {
    "GITHUB_WORKFLOW": "Deploy GitHub Pages",
    "GITHUB_JOB": "deploy",
    "GITHUB_REPOSITORY": "dlq/parliament-streams",
    "GITHUB_RUN_ID": "123",
    "GITHUB_RUN_ATTEMPT": "2",
    "GITHUB_SHA": "a" * 40,
    "GITHUB_EVENT_NAME": "schedule",
    "OPERATION_OUTCOME": "success",
    "OPERATION_STARTED_AT": "2026-12-04T19:59:00Z",
}


class OperationalLoggingTests(unittest.TestCase):
    def test_records_source_failures_and_cooldowns_without_raw_error_or_url(self):
        report = {
            "generated_at": "2026-12-04T20:00:00Z",
            "counts": {"error": 1},
            "sources": {
                "blocked-source": {
                    "status": "error",
                    "outcome_detail": "access_retry_pending",
                    "duration_seconds": 0,
                    "consecutive_failures": 7,
                    "error": "HTTP 403 https://example.test/?token=TOPSECRET",
                    "fetched_at": "2026-12-03T08:00:00Z",
                    "next_retry_at": "2026-12-10T08:00:00Z",
                    "urls": ["https://example.test/?token=TOPSECRET"],
                },
                "slow-source": {
                    "status": "error",
                    "error": "The read operation timed out",
                    "duration_seconds": 30.5,
                },
                "empty-source": {"status": "empty", "event_count": 0},
                "good-source": {"status": "ok", "event_count": 5, "used_last_good": False},
            },
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "schedules.json"
            path.write_text(json.dumps(report))
            log = build_log([path], ENV, NOW)
        require_json_schema(log, "operational-log.schema.json", label="operational log")
        self.assertEqual(
            log["run"]["url"], "https://github.com/dlq/parliament-streams/actions/runs/123"
        )
        self.assertEqual(log["run"]["attempt"], 2)
        self.assertEqual(log["events"][0]["duration_seconds"], 60)
        sources = {
            event["name"]: event for event in log["events"] if event["component"] == "collector"
        }
        self.assertEqual(sources["blocked-source"]["outcome"], "deferred")
        self.assertEqual(sources["blocked-source"]["last_attempt_at"], "2026-12-03T08:00:00Z")
        self.assertEqual(sources["slow-source"]["outcome"], "failure")
        self.assertEqual(sources["slow-source"]["error_kind"], "timeout")
        self.assertEqual(sources["empty-source"]["outcome"], "empty")
        self.assertEqual(sources["good-source"]["outcome"], "success")
        self.assertNotIn("TOPSECRET", json.dumps(log))
        self.assertNotIn("example.test", json.dumps(log))

    def test_missing_and_malformed_reports_are_not_successful_observations(self):
        with tempfile.TemporaryDirectory() as directory:
            bad = Path(directory) / "broken.json"
            bad.write_text("not JSON: private data")
            log = build_log([bad, Path(directory) / "missing.json"], {}, NOW)
        self.assertEqual([e["outcome"] for e in log["events"]], ["unknown", "failure", "missing"])
        self.assertNotIn("private data", json.dumps(log))
        require_json_schema(log, "operational-log.schema.json", label="operational log")

    def test_metrics_are_numeric_finite_and_allowlisted_by_key_shape(self):
        self.assertEqual(
            metrics(
                {
                    "ok": 2,
                    "url": "https://private/",
                    "bool": True,
                    "nan": float("nan"),
                    "negative": -1,
                    "bad token": 5,
                }
            ),
            {"ok": 2},
        )
        self.assertEqual(metrics([]), {})
        log = build_log(
            [], {**ENV, "OPERATION_STARTED_AT": "invalid", "OPERATION_OUTCOME": "unexpected"}, NOW
        )
        self.assertEqual(log["run"]["outcome"], "unknown")
        self.assertNotIn("duration_seconds", log["events"][0])

    def test_cli_creates_summary_and_log_without_dependencies_or_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "output" / "operational-log.json"
            summary = Path(directory) / "summary.md"
            with (
                patch.dict(
                    "os.environ",
                    {
                        **ENV,
                        "GITHUB_STEP_SUMMARY": str(summary),
                        "OPERATION_REPORTS": "missing.json",
                    },
                    clear=True,
                ),
                patch("sys.argv", ["record", "--output", str(output)]),
            ):
                self.assertEqual(main(), 0)
            log = json.loads(output.read_text())
            require_json_schema(log, "operational-log.schema.json", label="operational log")
            self.assertIn("final job result remains authoritative", summary.read_text())

    def test_all_operational_workflows_use_the_same_retained_record(self):
        root = Path(__file__).resolve().parents[1]
        for filename, jobs in (
            ("pages.yml", 2),
            ("catalogue-audit.yml", 2),
            ("candidate-discovery.yml", 1),
            ("legislature-inventory-review.yml", 1),
        ):
            text = (root / ".github/workflows" / filename).read_text()
            self.assertEqual(text.count("uses: ./.github/actions/record-operation"), jobs)
            self.assertEqual(text.count("OPERATION_STARTED_AT=$(date"), jobs)
        action = (root / ".github/actions/record-operation/action.yml").read_text()
        self.assertIn("retention-days: 90", action)
        self.assertIn("if: always()", action)
        self.assertNotIn("GH_TOKEN", action)
