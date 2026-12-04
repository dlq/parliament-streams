# Refresh lag, Italian Senate and Taiwan review

## Scheduled publication

The Pages workflow is active on default branch `main`, with cron
`17 */6 * * *` (UTC). The latest scheduled runs started as soon as they were
created and completed successfully:

| Run | Created/start time (UTC) | Total duration |
| --- | --- | --- |
| [47293907977](https://github.com/dlq/parliament-streams/actions/runs/47293907977) | 2026-12-04 08:01:09 | 216 seconds |
| [47060604941](https://github.com/dlq/parliament-streams/actions/runs/47060604941) | 2026-12-03 07:45:45 | 173 seconds |
| [46799071549](https://github.com/dlq/parliament-streams/actions/runs/46799071549) | 2026-12-02 02:58:25 | 207 seconds |
| [46561664244](https://github.com/dlq/parliament-streams/actions/runs/46561664244) | 2026-12-01 02:30:59 | 206 seconds |

Consecutive creation gaps were 24.26, 28.79 and 24.46 hours. The preceding gap
from November 30 to December 1 was 17.86 hours. No scheduled run was recorded
between these successful runs. The workflow was not disabled and there was no
long-running job or queued run accounting for those gaps.

This localizes the observed lag to scheduled-event delivery before run creation,
not collector duration, publication gating or concurrency cancellation.
[GitHub documents delayed and dropped scheduled events under load](https://docs.github.com/en/actions/how-tos/troubleshoot-workflows).
The API does not expose the original intended firing time or a reason for a
missing trigger, so a particular platform incident or scheduling rule is not
confirmed. Moving the existing off-hour minute or adding a second GitHub cron
would not establish a refresh guarantee.

## Recovery and Italian Senate recheck

The morning snapshot recorded one Italian Senate read timeout. A bounded local
recheck with production settings (15-second timeout, one retry, verified TLS)
retrieved all three day requests in 0.50, 1.02 and 0.62 seconds, with response
sizes 11291, 2 and 2 bytes. The parser returned no upcoming eligible programmes.

A manually dispatched [Pages run 47406456945](https://github.com/dlq/parliament-streams/actions/runs/47406456945)
refreshed the live snapshot to `2026-12-04T19:16:48Z`. Italian Senate succeeded
from the hosted runner, reporting `status: empty`, `no_events_in_window`, and
zero consecutive failures. This is a recovered transient timeout, not evidence
of persistent denial or a parser regression. No timeout increase or Italian
Senate demotion is warranted by these observations.

The manual refresh restores freshness once; it does not repair GitHub's cron
delivery. An independent freshness monitor/trigger is recorded in PLANS.md.

## Taiwan disposition

The latest actual hosted attempt at `2026-12-04T08:02:08Z` returned HTTP 403,
bringing the consecutive failure count to seven. Last successful collection was
`2026-11-28T08:01:16Z`; no last-good listings remain. The manual run preserved
those timestamps/counts and reported `access_retry_pending` rather than making
another request before the configured cooldown expired. It was not an eighth
failed attempt.

The sustained hosted failures justify changing the reviewed access classification
from `intermittent` to `blocked` and reducing recovery probes from daily to
weekly after HTTP 403. The daily endpoint audit will report the reviewed block
without redundant requests. Keep the implemented parser and official viewing
links, normal last-good expiry, and XMLTV quality gates. A successful recovery
probe resumes ordinary collection; sustained hosted recovery is needed before
reviewing the catalogue classification. Earlier local successes do not establish
reliable hosted collection or identify the publisher's exact blocking rule.

This Taiwan policy change accompanies this report; the diagnostic run above
used the preceding daily-probe policy on `4b173e3`.
