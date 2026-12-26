# Source review, 26 December 2026

The [catalogue audit](https://github.com/dlq/parliament-streams/actions/runs/51979603624)
passed its stable-stream gate. The following findings came from the broader checks.

## Knesset Channel 99

The hosted collector saw programme 282736 (08:30–09:00) after 20:00–20:30
on 27 December and retained 127 last-good events. The [official guide](https://www.knesset.tv/עכשיו-מנגן-בערוץ/)
retrieved locally listed 282736 in the morning and 282745 in the evening.
The failed HTML was unavailable. Moving 282736 immediately after 282745
in the local copy reproduced the reported clock order. The revised parser
produced the same 127 events in both orders, including 282736 at 06:30 UTC
on 27 December.

The [Pages run on commit 25aec2c](https://github.com/dlq/parliament-streams/actions/runs/51981450290)
fetched the same official route at 17:26:47 UTC on 26 December. Normal collection
returned 126 fresh programmes with zero consecutive failures and
`used_last_good: false`. All 126 matched the local guide by official ID,
title, start and end time. All appeared in XMLTV. The live JSON and XMLTV
files matched the deployment artifact byte for byte.

The collector reads the dated HTML table and reminder attributes, interprets
clocks in `Asia/Jerusalem` and advances the broadcast date only at a connected
midnight boundary. Programme 282736 appeared on 27 December at 08:30–09:00
local time (06:30–07:00 UTC) in both products. The hosted run confirmed
access and publication. The local replay tested the previously failing order.
This resolves the [guide access investigation](https://github.com/dlq/parliament-streams/issues/56).
Normal retries and the 24-hour last-good limit remain in effect.

## Recording sites and TLS

Both servers presented only the leaf certificate. Python and OpenSSL could
not build the issuer chain. Local curl retrieved both official pages with
verification enabled. OpenSSL verified each hostname and chain against the
existing trust store when supplied the published intermediate via
`-untrusted`. No trust settings changed.

| Official page | Missing intermediate | Officially linked alternative |
| --- | --- | --- |
| [Incheon](https://www.icouncil.go.kr/) | TuringSign RSA Secure CA 3 | [Council channel](https://www.youtube.com/c/인천광역시의회) |
| [Montevideo](https://www.juntamvd.gub.uy/public/) | Thawte TLS RSA CA G1 | [Council broadcasts](https://www.youtube.com/@juntadepartamentaldemontev2072/streams) |

[Incheon's recording archive](https://record.icouncil.go.kr/vod/index.do)
also failed issuer verification. Both linked YouTube URLs returned HTTP 200
to the project client. No media was played. Retain the institutional links
and strict TLS checks. The site operators can correct the served chains.
Recheck with the unmodified audit client before clearing the access notes.

## Czech Chamber of Deputies

The master playlist returned HTTP 200 on 17 December, then HTTP 404 in
11 consecutive audits from 18–26 December and on local recheck. The
[official Stream 1 page](https://www.psp.cz/stream/1) still advertised
the catalogue URL. These checks alone cannot establish a failure during a
live plenary. Retain sitting-only availability pending verification.

### Sitting-day recheck

The [41st sitting](https://www.psp.cz/sqw/ischuze.sqw?o=10&s=41&pozvanka=1)
is scheduled to start on 12 January 2027 at 14:00 Europe/Prague
(13:00 UTC, 08:00 Toronto). Confirm the [weekly plan](https://www.psp.cz/sqw/hp.sqw?k=203)
and actual plenary activity before testing. If postponed or in recess,
wait for confirmed proceedings.

1. Compare the current official external-player URL with the catalogue.
2. Run `uv run --locked parliament-streams health-check --id czech-chamber-of-deputies --timeout 12 --retries 1`.
3. Confirm that the selected media playlist advances across two samples
   spaced at least one target duration apart. Record the UTC time, sitting
   evidence, status and sequence change without saving signed URLs.
4. If unavailable, repeat from a second network during the same sitting.
   Check for a replacement official feed before changing playback policy.
