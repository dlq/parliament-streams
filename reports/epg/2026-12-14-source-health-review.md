# Source health review — 2026-12-14

## Knesset guide

The [December 13 audit](https://github.com/dlq/parliament-streams/actions/runs/49171245358)
reported three consecutive failures because a broadcast-day clock rollback lacked
an explicit connecting time boundary. The latest [Pages run](https://github.com/dlq/parliament-streams/actions/runs/49207769229)
retained 112 events from the last successful collection at
`2026-12-13T04:30:37Z`; these are marked stale and remain subject to the 24-hour TTL.

A local fetch of the official guide on December 14 parsed 93 events successfully.
The failed response body was not retained, so the exact offending row and root
cause cannot be established. The parser now includes the programme ID, source
clock range, broadcast date and preceding start/end in rollover errors. A
regression test checks that evidence while preserving rejection of ambiguous
dates. No programme dates are inferred more loosely and no viewing-source
demotion is justified by this guide-only error. Hosted recovery remains to be
verified after publication.

## Blocked collectors

- New York Senate: the latest hosted attempt at `2026-12-14T03:48:53Z` returned
  HTTP 403, bringing the consecutive failure count to 103. Keep the existing
  `blocked` classification and weekly recovery probes.
- Taiwan: eight actual failed attempts, last attempted on December 11. The
  December 14 publication reports `access_retry_pending`, with the next retry
  at `2026-12-18T17:32:30Z`. A skipped cooldown is not another failed request.
  Keep the existing `blocked` classification and official viewing links.

These are collection-access findings, not proof that official browser viewing
is unavailable. Catalogue notes now record the latest evidence separately.

## Dominican Republic rights evidence

The official Chamber homepage still advertises `/terminos-de-uso`, but the
supporting-link audit reports HTTP 404, matching the earlier catalogue review.
Remove that broken URL from active permission evidence while retaining the
dated finding in the notes and this report. The homepage remains evidence of
official ownership, not a reuse grant. Retain link-out playback and pending
rights review; no replacement permission terms have been established.

## Refresh cadence

Successful scheduled Pages runs were created on December 12 at 05:53:12 UTC,
December 13 at 04:29:32 UTC and December 14 at 03:47:36 UTC. Creation gaps were
22 hours 36 minutes and 23 hours 18 minutes. No intervening Pages run appears in
the run history. Jobs finish in minutes, so the observed gap is before run
creation rather than collector execution. Keep the twelve-hour requested cadence,
24-hour overdue threshold and exact-revision checks. Moving an already off-hour
cron minute does not establish reliability; independent monitoring remains
deferred. Manual dispatch remains the available recovery action.
