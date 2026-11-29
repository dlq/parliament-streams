# New York and Taiwan schedule access review

## Hosted evidence

The [29 November Pages run](https://github.com/dlq/parliament-streams/actions/runs/46239027052)
successfully deployed main `adfa0dd`. Its schedule snapshot, generated at
2026-11-29T07:40:57Z, recorded:

| Collector | Current result | Failure streak | Last success | Retained data |
| --- | --- | --- | --- | --- |
| New York Senate calendar | HTTP 403 | 100 | Not recorded in current snapshot | None |
| Taiwan Parliamentary TV | HTTP 403 | 2 | 2026-11-28T08:01:16Z | 23 stale events, subject to the existing 24-hour limit |

These are collection failures, not evidence that official viewing is unavailable.
The New York streak establishes persistent hosted failure; it does not establish
that every historical failure had an identical security rule. Taiwan has recent
hosted success and must not be described as a continuous outage.

## Bounded local recheck

On 2026-11-29, requests used the production collector user agent, Accept header,
Python urllib and verified TLS, without credentials or cookies:

- New York's official `/session/calendar-download` returned HTTP 403 with
  `Server: cloudflare` and `CF-Mitigated: challenge`.
- All six Taiwan requests (both feeds for the three-day Asia/Taipei window)
  returned HTTP 200. Response sizes in request order were 1065, 1119, 441, 441,
  495 and 495 bytes. Local HTTP success does not establish reliable hosted access.

The [20 November comparison](2026-11-20-hosted-access-comparison.md) retains
earlier Linux/macOS and CDN response evidence. The exact publisher-side blocking
rules still require operator logs or a supported access arrangement. No bypass,
proxy or browser challenge automation was introduced.

## Disposition and recovery

- Mark New York's EPG source `access_status: blocked`; probe weekly after a 403.
  The daily endpoint audit reports the reviewed block without another request.
- Mark Taiwan's EPG source `access_status: intermittent`; probe daily after a 403.
- Preserve their catalogue entries, official viewing links and parser code.
  Do not promote retained listings to fresh schedules or loosen XMLTV admission.
- During cooldown, keep error status and the actual failed-attempt timestamp,
  preserve the failure streak, publish the next retry time, and expire last-good
  data normally. A cooldown is not a successful or empty collection.
- Resume six-hour collection after a successful recovery probe. Review the
  catalogue access classification after sustained hosted recovery. New York
  needs a publisher-supported feed/access route if the weekly probes stay blocked.

The run linked above predates the new cooldown policy. The policy takes effect
when a deployment includes the collector changes accompanying this review.
