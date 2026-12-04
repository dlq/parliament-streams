"""Write compact, allowlisted operational events without copying raw network evidence."""

from __future__ import annotations

import argparse
import json
import math
import os
import re
from collections.abc import Mapping
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

OUTCOMES = {"success", "failure", "cancelled", "skipped", "unknown"}
NAME = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,99}\Z")


def timestamp(value: object) -> str | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            return None
        return parsed.astimezone(UTC).isoformat(timespec="seconds").replace("+00:00", "Z")
    except ValueError:
        return None


def metrics(value: object) -> dict[str, int | float]:
    if not isinstance(value, dict):
        return {}
    return {
        key: number
        for key, number in value.items()
        if isinstance(key, str)
        and re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_]{0,63}", key)
        and isinstance(number, (int, float))
        and not isinstance(number, bool)
        and math.isfinite(number)
        and number >= 0
    }


def error_kind(value: object) -> str:
    text = str(value).lower()
    match = re.search(r"http (\d{3})", text)
    if match:
        return "http_" + match[1]
    if "timed out" in text or "timeout" in text:
        return "timeout"
    return "fetch_or_parse_error"


def build_log(
    reports: list[Path], environment: Mapping[str, str], now: datetime | None = None
) -> dict[str, Any]:
    now = now or datetime.now(UTC)
    recorded_at = now.astimezone(UTC).isoformat(timespec="seconds").replace("+00:00", "Z")
    outcome = environment.get("OPERATION_OUTCOME", "unknown")
    if outcome not in OUTCOMES:
        outcome = "unknown"
    run: dict[str, Any] = {
        "workflow": environment.get("GITHUB_WORKFLOW", "local")[:200],
        "job": environment.get("GITHUB_JOB", "local")[:100],
        "trigger": environment.get("GITHUB_EVENT_NAME", "local")[:100],
        "outcome": outcome,
    }
    run_id = environment.get("GITHUB_RUN_ID", "")
    repository = environment.get("GITHUB_REPOSITORY", "")
    if run_id.isdigit() and re.fullmatch(r"[\w.-]+/[\w.-]+", repository):
        run["id"] = run_id
        run["url"] = f"https://github.com/{repository}/actions/runs/{run_id}"
    attempt = environment.get("GITHUB_RUN_ATTEMPT", "")
    if attempt.isdigit():
        run["attempt"] = int(attempt)
    revision = environment.get("GITHUB_SHA", "")
    if re.fullmatch(r"[a-f0-9]{40}", revision):
        run["revision"] = revision
    work: dict[str, Any] = {
        "timestamp": recorded_at,
        "component": "job",
        "name": "work",
        "outcome": outcome,
    }
    if started := timestamp(environment.get("OPERATION_STARTED_AT")):
        work["duration_seconds"] = round(
            max(0, (now - datetime.fromisoformat(started)).total_seconds()), 3
        )
    events = [work]
    for path in reports:
        # Report paths and contents are never copied verbatim to the log.
        name = path.name if NAME.fullmatch(path.name) else "report"
        event: dict[str, Any] = {"timestamp": recorded_at, "component": "report", "name": name}
        events.append(event)
        if not path.is_file():
            event["outcome"] = "missing"
            continue
        try:
            report = json.loads(path.read_text())
            if not isinstance(report, dict):
                raise ValueError("Report is not an object")
        except (OSError, UnicodeError, ValueError):
            event.update(outcome="failure", error_kind="unreadable_report")
            continue
        event.update(outcome="recorded", metrics=metrics(report.get("counts")))
        if generated := timestamp(report.get("generated_at")):
            event["snapshot_generated_at"] = generated
        sources = report.get("sources", {})
        if not isinstance(sources, dict):
            continue
        for source_id, source in sorted(sources.items()):
            if not NAME.fullmatch(source_id) or not isinstance(source, dict):
                continue
            if source.get("status") not in {"ok", "empty", "error"}:
                continue
            deferred = source.get("outcome_detail") == "access_retry_pending"
            record: dict[str, Any] = {
                "timestamp": recorded_at,
                "component": "collector",
                "name": source_id,
                "outcome": "deferred"
                if deferred
                else {"ok": "success", "empty": "empty", "error": "failure"}[source["status"]],
                "metrics": metrics(
                    {
                        key: source[key]
                        for key in (
                            "event_count",
                            "channel_count",
                            "channels_expected",
                            "consecutive_failures",
                        )
                        if key in source
                    }
                ),
                "retained_last_good": source.get("used_last_good") is True,
            }
            duration = metrics({"duration_seconds": source.get("duration_seconds")})
            record.update(duration)
            for field, original in (
                ("last_attempt_at", "fetched_at"),
                ("last_success_at", "last_success_at"),
                ("next_retry_at", "next_retry_at"),
            ):
                if value := timestamp(source.get(original)):
                    record[field] = value
            if source.get("error"):
                record["error_kind"] = error_kind(source["error"])
            events.append(record)
    return {"schema_version": 1, "recorded_at": recorded_at, "run": run, "events": events}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path, action="append", default=[])
    args = parser.parse_args()
    reports = args.report or [
        Path(line) for line in os.environ.get("OPERATION_REPORTS", "").splitlines() if line.strip()
    ]
    log = build_log(reports, os.environ)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(log, indent=2, sort_keys=True, allow_nan=False) + "\n")
    print(f"Recorded {len(log['events'])} operational events ({log['run']['outcome']}).")
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary).open("a") as stream:
            stream.write(
                f"\n## Operational log\n\nWork outcome at recording: **{log['run']['outcome']}**. "
                f"Retained {len(log['events'])} compact events in the operational artifact. "
                "The final job result remains authoritative.\n"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
