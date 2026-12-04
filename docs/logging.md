# Operational Logs And Retention

[Documentation index](README.md) · [Workflow operation and recovery](github-actions.md)

Keep compact operational history, detailed diagnostic evidence and reviewed
research decisions in their appropriate stores. There is no central log server
or visitor-activity logging added by this mechanism.

## Find The Records

| Record | Where to look | Retention |
| --- | --- | --- |
| Execution logs, CI and CodeQL results | Repository Actions runs and Security alerts | Repository Actions retention is 90 days; alert lifecycle is separate |
| Common operational summaries | `operational-<run>-<attempt>-<job>` artifacts on Pages, catalogue audit, discovery and inventory runs | 90 days |
| Detailed daily health, collector and EPG quality reports | `catalogue-audit-<run>` artifact | 30 days |
| Weekly browser and monthly discovery/inventory evidence | Respective workflow artifacts | 90 days |
| Pages upload bundle | `github-pages` deployment artifact | One day; expiry does not remove the deployed website |
| Latest public schedule and guide-quality snapshots | [Schedule JSON](https://dlq.ca/parliament-streams/data/schedules.json) and [quality JSON](https://dlq.ca/parliament-streams/data/epg-quality.json) | Replaced on publication; not a historical archive |
| Working comparison baselines | Actions caches, or retained inventory artifacts | Caches can be evicted; they are not permanent logs or backups |
| Accepted research findings and decision evidence | Git-tracked reports and decision ledgers | Preserve with their references; no automatic rotation |
| Independent missed-publication history | Third-party monitoring deferred as of 2026-12-04 | Not configured; no independent history is recorded |

GitHub automatically expires the artifacts; no cleanup cron or filesystem
`logrotate` process is needed. Small source-outcome/timing summaries last 90 days
alongside job summaries, while the larger daily diagnostic reports last 30 days.
Do not commit generated operational logs or routine snapshots into Git. If an
incident needs evidence beyond the retention window, preserve a small dated,
sanitized finding with the run link and relevant decision.

List runs and download their common records:

```sh
gh run list --repo dlq/parliament-streams --limit 20
gh run download RUN_ID --repo dlq/parliament-streams \
  --pattern 'operational-*' --dir /tmp/parliament-operational-history
```

GitHub names each downloaded artifact directory when several match. Each contains
`operational-log.json`. No public source page or programme title is needed to
inspect these operational records.

## Shared Format

[Schema v1](../schema/operational-log.schema.json) defines a small JSON envelope:

- `recorded_at`: UTC recording time.
- `run`: workflow, job, triggering event, run ID/attempt, revision and GitHub run
  URL. These are shared by every event in the file.
- `events`: timestamp, component, name and outcome, with optional elapsed seconds,
  numeric metrics, last actual attempt/success and next retry time.

The [shared recorder action](../.github/actions/record-operation/action.yml) runs
after the operational work, including on failure when a checkout is available.
It uses the standard-library [recorder](../tools/record_operation.py), avoiding a
new service, runtime dependency or duplicated logging shell code. The recording
step and artifact upload are visible failures if they fail; neither hides a
failed operation. An unavailable checkout, force-cancelled runner or job that
never starts may have no common record; native Actions status remains available
when GitHub created a run.

The job outcome is captured **before recording/uploading the log**, so GitHub's
final job conclusion remains authoritative. For Pages, the deployment record is
made after the deployment action, while the revision-gate job has its own record.
CI and CodeQL keep their existing native logs rather than duplicate reports.

Report events say `recorded`, `missing` or `failure`. A file's existence does not
certify a successful audit or validate its contents. Existing schema, evidence
safety and deployment gates remain responsible for that validation.

Collector events distinguish `success`, `empty`, `failure` and `deferred`.
An empty agenda does not mean a broadcast is confirmed; a deferred access retry
does not mean recovery. Failed and skipped collectors remain separate from the
overall publication result. The collector's `duration_seconds` measures elapsed
fetch/retry/parse work for this pass. A cooldown has zero duration, preserves the
actual previous attempt time and does not increment the failure streak or extend
last-good expiry. Older snapshots without timings remain valid; absent timings
are not invented as zero.

The recorder copies only numeric aggregate metrics and selected operational
fields. It replaces raw error messages with categories such as `http_403` and
`timeout`. It does not copy response bodies, URLs, query parameters, headers,
programme text, cookies, credentials or the process environment into the log.
Detailed evidence remains subject to the existing sanitization rules.

## Deferred Third-Party Monitoring

Third-party monitoring is deferred as of 2026-12-04. Use the existing Actions
logs, operational artifacts, collector timings and manual recovery procedure for
now. No external account setup or heartbeat configuration is pending.

An Actions artifact cannot record a trigger GitHub never delivers. If external
monitoring is revisited, keep it independent of GitHub's scheduler. Target
publication every twelve hours and mark the live snapshot overdue after
**more than 24 hours**.

Before reporting a future success heartbeat, verify that the newly generated snapshot
is publicly accessible with the expected `generated_at`; a successful collection,
upload or deployment request alone must not reset the monitor. Retain successful
publications, overdue transitions and recovery, without sending raw collector
reports or secrets in heartbeat payloads. Store the heartbeat URL in a repository
secret, not in source or logs. External-service history rotates under that
service's policy. Revisit account configuration and verify a first heartbeat only
if third-party monitoring is taken out of deferred status.
