# Parline webcast follow-up — 27 December 2026

This revisits the [14 holds](2026-12-27-chamber-viewing-review.json) and all six
reverse flags from [inventory run 52076235525](https://github.com/dlq/parliament-streams/actions/runs/52076235525).
A local replay of the same Parline export reduced unmatched chambers from 14
to 12. The catalogue now links to both newly verified archives. The six
reverse flags are unchanged.
[Playback evidence](../health/2026-12-27-webcast-followup-deep-browser.json)
records muted samples. These checks grant no embedding or redistribution rights.

## Chambers reporting webcasts

| Chamber | Decision and supporting evidence |
| --- | --- |
| DO-UC01 | Add the [Senate channel](https://www.youtube.com/@SenadoRD/streams) as a viewing link. The [Senate](https://www.senadord.gob.do/) embeds [a video attributed to this account](https://www.youtube.com/watch?v=5TRXX6pFrvs). Sessions 153 and 155 both played. Keep the Chamber of Deputies separate. |
| BE-UC01 | The [Belgian Senate video index](https://www.senate.be/www/?LANG=nl&MIval=%2FVideo%2FVideoIndex) returned a 403 challenge. Verify a plenary recording when accessible. |
| BG-LC01 | The [Bulgarian archive](https://www.parliament.bg/bg/video?lng=1&page=archive) lists December plenaries. The [18 December sitting](https://www.parliament.bg/bg/video/ID/2058) played after selecting Видео архив 1. Add the archive as a viewing link with [navigation and playback evidence](../health/2026-12-27-bulgaria-deep-browser.json). |
| CH-UC01 | The [Swiss media library](https://www.parlament.ch/de/services/Seiten/mediathek.aspx) and Council of States route returned 403. Require an upper-house sample before extending National Council coverage. |
| CL-UC01 | Both the communications page and [TV Senado](https://tv.senado.cl/) presented a 403 challenge. Verify a full Senate sitting. |
| ES-UC01 | The [Spanish Senate live page](https://www.senado.es/web/actividadparlamentaria/actualidad/senadoendirecto/index.html?lang=es_ES) denied access (403). Confirm a Senate-specific recording. |
| FR-UC01 | Direct Sénat listed public sittings and hearings. The [Senate terms](https://www.senat.fr/mentions-legales.html) specify attribution and prior webmaster notification. Hold pending that step. No notification sent. |
| HU-LC01 | The [Hungarian live page](https://www.parlament.hu/elo-kozvetitesek) returned a CAPTCHA with HTTP 200. Verify a player on a sitting day. |
| MT-LC01 | Both Parliament’s home page and [sitting 24](https://parlament.mt/en/parliamentary-business/legislature-15/plenary-session/ps-024-19102026-0400-pm) blocked access (403). Verify the sitting media. |
| NL-UC01 | The [Eerste Kamer schedule](https://www.eerstekamer.nl/planning_livestreams) and replay help returned block pages (500). Earlier clips remain insufficient to establish a full sitting. |
| PL-UC01 | The [Polish Senate](https://www.senat.gov.pl/transmisje) presented a 403 challenge. The Sejm channel only establishes lower-house coverage. |
| SI-LC01 | The [Slovenian National Assembly](https://www.dz-rs.si/) timed out. Confirm a chamber-designated route to proceedings before using a broadcaster. |
| UY-LC01 | The [Uruguayan parliamentary portal](https://www.parlamento.gub.uy/) blocked access (403). Verify a Representatives sitting. |
| UY-UC01 | Same portal block. Obtain separate Senate evidence before mapping any shared service. |

## Reverse flags

The [IPU definition](https://data.ipu.org/data-dictionary/is_meetings_broadcast/)
requires a free channel primarily about parliament. An accessible video page
alone cannot establish this. Keep all six raw comparisons visible.

| Chamber | Parline snapshot | Evidence and proposed follow-up |
| --- | --- | --- |
| AR-LC01 | No dedicated channel, plenaries listed | [22 December special sitting](https://www.youtube.com/watch?v=3xsyDLYCuaQ) played. Ask whether the Chamber’s recurring public streams qualify. |
| BW-LC01 | No dedicated channel | [18 December meeting](https://www.youtube.com/watch?v=Ky5BHrA0UmY) played. The parliamentary account also covers Ntlo Ya Dikgosi and committees. Ask about shared-channel reporting. |
| GH-LC01 | No dedicated channel | [18 December proceedings](https://www.youtube.com/watch?v=MI63SzHL620) showed plenary debate. Broaden the committee-only display name and retain the existing ID. Ask about webcast coverage. |
| RS-LC01 | No dedicated channel, yet Webcast, TV and Radio listed | [Assembly archive](https://www.parlament.gov.rs/преноси/архива.2082.html) loaded a VideoNet frame. Ask IPU to reconcile the fields before suggesting a specific replacement. This is one of the six. |
| MU-LC01 | Dedicated TV, plenaries | [Parliament TV](https://parliamenttv.govmu.org/) offers a web guide and dated chamber meetings including 18 December. Ask whether online delivery of TV also counts as Webcast. |
| TL-LC01 | Dedicated TV and Radio, plenaries and committees | The [video archive](https://www.parlamento.tl/videos) contains embedded recordings including a July plenary. A live tab alone does not establish recurring web broadcasts. No correction proposed. |

## Why access gaps rose

Compared by source ID between [02:25 UTC](https://github.com/dlq/parliament-streams/actions/runs/52042353858)
and [07:59 UTC](https://github.com/dlq/parliament-streams/actions/runs/52076235525).
Every earlier URL was retained unchanged. The denominator grew from 1,761 to
1,776 distinct URLs. These include legal texts and institutional references.

| URL transition | Count |
| --- | ---: |
| Unresolved in both runs | 450 |
| Previously observed, now unresolved | 31 |
| Previously unresolved, now observed | 14 |
| New, observed | 14 |
| New, unresolved | 1 |

The net change was **464 to 482** (+18). Of the 32 newly unresolved checks,
17 timed out including two TLS handshakes, seven reported an unreachable
network, two failed certificate checks, two returned HTTP errors, one host
paused after HTTP 429, one connection closed and two failed redirect or
target validation. Sansad TV was the only newly added URL to fail.

A local recheck with the inventory collector observed 27 of those 32.
The five outstanding routes were Sansad TV (timeout), Kerala and Incheon
(certificate verification), Riau Islands (403) and the [Polish legal
reference](https://eli.gov.pl/eli/DU/2026/720/ogl) (500, shared across 16
records). The [official gazette entry](https://dziennikustaw.gov.pl/DU/2026/720)
also timed out locally, so retain the original citation. Recheck these in
the next hosted run. Preserve TLS, rate and
redirect safeguards. Local reachability does not clear the hosted results.

Eligible identities without any current direct observation rose from 14 to
18 of 940. Germany’s Bundesrat regained evidence. Six unreachable French
Senate URLs accounted for all five newly affected records — the Senate,
Martinique, Saint Barthélemy, Saint Pierre and Miquelon, and the Loyalty
Islands Province. All six URLs worked locally. All 18 identities retained
earlier evidence. No catalogue demotion follows from this comparison.
