# IPTV programme coverage and collector priorities

On 28 December 2026 at 18:25:20 UTC, the [published schedule](https://dlq.ca/parliament-streams/data/schedules.json)
and [quality report](https://dlq.ca/parliament-streams/data/epg-quality.json) counted 497 events.
[XMLTV](https://dlq.ca/parliament-streams/data/epg.xml) contained 377 programmes on six channels.
Only the Knesset's 94 programmes matched a playlist channel. The other 283 were
for Oireachtas TV, TV Senado, CPAC, Rhode Island and the Bundestag.

| Playlist | IDs defined in XMLTV | IDs with programmes | Programmes |
| --- | ---: | ---: | ---: |
| [Continuous](https://dlq.ca/parliament-streams/data/stable-hls.m3u) | 4/4 | 0 | 0 |
| [All supported](https://dlq.ca/parliament-streams/data/validated-hls.m3u) | 38/38 | 1 | 94 |

The four continuous channels are included in the 38. To repeat the comparison,
join unique M3U `tvg-id` values to XMLTV `channel/@id`, count `programme/@channel`
matches and inspect `coverage.channels[id].state` in the same refresh. The broader
playlist had 19 empty, 15 parser planned, one mapping unverified, one quality
hold, one collection error and one guide available. Repeat during sittings.
An empty holiday snapshot cannot establish long-term coverage.

## Verification on 28 December

| Feed | Result | Remaining check |
| --- | --- | --- |
| Netherlands | Replayed the [16 December](https://api.debatdirect.tweedekamer.nl/api/agenda/2026-12-16) and [17 December](https://api.debatdirect.tweedekamer.nl/api/agenda/2026-12-17) agendas through the parser and XMLTV exporter with the clock set to each date. All 22 plenary programmes and one Aletta Jacobszaal programme exported. | Check a future hosted refresh when both rooms have listings. Historical data can include actual ends added after a sitting. |
| Portugal | The parliamentary index still returned 403. ARTV identified channel 18 and its catalogue stream. The agenda contained zero items for eight dates. | Capture a populated agenda and verify the item-to-channel relationship separately from #101. |
| Italy | [29 December WebTV1](https://webtv.senato.it/webtv/assemblea/seduta-di-assemblea-n-490-0) appeared three times in the daily API. The parser produced one start. Neither the listing nor the detail supplied a stop. | A YouTube button expiry describes a UI control. Do not use it as the broadcast end. |
| Estonia | The [14–21 December request](https://api.riigikogu.ee/api/agenda/plenary?startDate=2026-12-14&endDate=2026-12-21&lang=ET&querySteno=false) yielded five starts. Enabling transcripts added links without sitting ends. | Require an explicit broadcast interval. The week boundary is unrelated to individual stops. |
| Québec | Both production-format POSTs returned empty arrays. The [webcast page](https://www.assnat.qc.ca/fr/video-audio/en-direct-webdiffusion.html) and its [renderer](https://www.assnat.qc.ca/scripts/Video.min.js) display upcoming dates, times and titles without establishing a feed or stop. | Compare populated responses during concurrent meetings. The fields displayed by the page alone cannot establish what else the API returns. |

The replay checks historical export eligibility only. No archived listings were
inserted into the published guide.

## Work order

1. **Verify the two Dutch rooms on a sitting day.** [Debat Direct](https://api.debatdirect.tweedekamer.nl/api/agenda)
   already has reviewed room mappings for Plenaire Zaal and Aletta Jacobszaal.
   Check dated JSON for paired `startsAt` and `endsAt` and confirm both IDs in the
   published programmes. Keep Actualiteitenkanaal separate until it has its own
   broadcast identifier.
2. **Sample Portugal's ARTV agenda during a broadcast.** This is the strongest
   new structured lead in this pass. See the checks below.
3. **Look for explicit ends on the [Italian Senate](https://webtv.senato.it/api/palimpsest)
   and [Estonian Live 1](https://api.riigikogu.ee/api/agenda/plenary).** Both
   have reviewed mappings. Italy had two starts and no stops. The sampled
   JSON had no programme end or duration. Estonia's collector records starts
   only. Require a publisher stop or broadcast duration before exporting.
4. **Check Québec for a join across its 14 signals.** Compare the
   [live](https://www.assnat.qc.ca/Gabarits/RefonteVA_Accueil.aspx/ObtenirListeEnDirect)
   and [upcoming](https://www.assnat.qc.ca/Gabarits/RefonteVA_Accueil.aspx/ObtenirListeAVenir)
   JSON on a busy day. Require a stable activity ID, a specific canal01–14
   signal and a complete broadcast interval. A live signal alone cannot assign
   a future meeting to that feed. The separate linear canal17 is outside this set.

## Portugal access and broadcast evidence

Keep [#101](https://github.com/dlq/parliament-streams/issues/101) open.
Both the [agenda index](https://www.parlamento.pt/Cidadania/Paginas/DABoletimInformativo.aspx)
and [open data directory](https://www.parlamento.pt/Cidadania/paginas/dadosabertos.aspx)
returned HTTP 403 locally. The deployed collector last succeeded on December 17
at 17:57 UTC and last attempted on December 22 at 15:23 UTC (ten failures).
The December 28 refresh reused the access error. The next weekly retry is due
from December 29 at 15:23:58 UTC. Confirm index, legislature folder and JSON
retrieval on a hosted run before clearing the hold. The denial precedes parsing.

[Canal Parlamento](https://canal.parlamento.pt/) uses two distinct public JSON
responses. The [live listing](https://artvapi.livextend.cloud/api/v1/services/100000/channels/getlives)
returned ARTV ID 18 with the same stream host and path as `portugal-artv`.
The [agenda](https://artvapi.livextend.cloud/api/v1/services/100000/channels/agenda)
returned HTTP 200 with eight dates from December 28 through January 4 and
an empty `sched`. The viewer reads `sched[].items[].start_time` and `end_time`.
Verify a populated item identifies the linear channel, has a title, and supplies
unambiguous offsets or confirmed Lisbon local times. Compare a simultaneous
web-only event to guard against mixing feeds. Save a minimal fixture without
stream URLs. Keep the institutional agenda and broadcast guide distinct.

## Next structured candidates after the four checks

### 1. Greece — local XMLTV export verified

The [ERT Vouli TV guide](https://www.ert.gr/tv/program/vouli-tv/) is the strongest
lead for the continuous playlist. The parliamentary site returned 403, while
the public broadcaster served a dedicated guide for the same Vouli TV channel.
The canonical path, ΒΟΥΛΗ TV heading and logo agree with the catalogue's
ERT VOULITV stream. This check used guide metadata only.

| Athens broadcast date | Programmes | First start | Last stop (following day) |
| --- | ---: | --- | --- |
| [27 December](https://www.ert.gr/tv/program/vouli-tv/?dt=2026-12-27) | 17 | 08:30 | 08:55 |
| 28 December (default page at review) | 19 | 08:55 | 08:55 |
| [29 December](https://www.ert.gr/tv/program/vouli-tv/?dt=2026-12-29) | 19 | 08:55 | 08:55 |
| [30 December](https://www.ert.gr/tv/program/vouli-tv/?dt=2026-12-30) | 19 | 08:55 | 08:55 |

All 74 broadcast articles had distinct IDs, one nonempty title and positive
intervals. Offsets matched Europe/Athens. No gaps or overlaps appeared across
the four pages. This includes overnight repeat blocks. Keep each block as
published rather than expanding it into individual repeats.

The `ert-vouli-tv` collector uses the site's `?dt=YYYY-MM-DD` navigation
and reads the prior, current and following Athens broadcast days. It takes
IDs from broadcast articles, titles from their section headings and explicit
offset-bearing `data-start-time` and `data-end-time` values. An October archive
request returned no listings, so an offline fixture exercises the autumn
clock change.

At 18:53 UTC on 28 December, the production collector ran locally against ERT
for 27–29 December. All **55 programmes** had official IDs and explicit stops.
All 55 XMLTV titles and UTC intervals matched the collected events. Both M3U
playlists and their M3U8 equivalents use `greece-hellenic-parliament-tv`.

A local preview combined those events with the 18:25 UTC snapshot above.
XMLTV grew from 377 to 432 programmes, covering 1/4 continuous and 2/38
supported channels. Verify a hosted refresh separately after deployment.

### 2. Ontario — room identities verified, intervals pending

On 28 December the [Assembly livestream schedule](https://www.ola.org/en/legislative-business/video/committees)
paired each room with an embedded player. The players' stream names matched
the three catalogue paths. Each schedule had empty mobile and desktop views.

| Room | Official player | Catalogue channel |
| --- | --- | --- |
| 151 | [rm151-en](https://video.isilive.ca/ontla/rm151-en-new.html) | `ontario-rm151-en` |
| 1 | [committee_1-en](https://video.isilive.ca/ontla/committee-1-en.html) | `ontario-committee-1-en` |
| 2 | [committee_2-en](https://video.isilive.ca/ontla/committee-2-en.html) | `ontario-committee-2-en` |

The [weekly notice](https://www.ola.org/en/legislative-business/committees/committee-meetings-weekly-notice)
listed six travelling hearings for 5–7 January 2027 in Parry Sound, Capreol
and Espanola. The hidden numeric date for the first hearing, `1799143200`,
decodes to 10:00 UTC (05:00 Toronto). The visible time is 10:00. No stop
times appeared. Do not assign these hearings to a fixed room.

The [House page](https://www.ola.org/en/legislative-business/video/house)
shows a recurring order of business. Retain dated House starts only. Requests
for past calendar days and the media studio page returned 403 locally.
Recheck an occupied fixed room for dated start and end fields, using one layout
and excluding travelling meetings.

### 3. Jalisco — some explicit channel references, no verified stops

The [Congress calendar](https://www.congresojal.gob.mx/agenda-parlamentaria/mes)
provided 75 November and 53 December RDFa starts. The January view was empty.
A title alone cannot identify a broadcast. The [30 November ordinary session](https://www.congresojal.gob.mx/agenda/sesi-n-ordinaria-265)
listed only a venue, while the [3 December](https://www.congresojal.gob.mx/agenda/sesi-n-solemne-25)
and [10 December](https://www.congresojal.gob.mx/agenda/sesi-n-ordinaria-266)
notices explicitly mentioned terrestrial Canal Parlamento 17.3 in the location
text. None gave broadcast stops. The [29 October notice](https://www.congresojal.gob.mx/agenda/sesi-n-ordinaria-264)
encoded 13:00 at UTC−05:00, conflicting with UTC−06:00 in America/Mexico_City.
The November and December offsets agreed with the zone.

The [Congress live page](https://www.congresojal.gob.mx/trabajo/transmisiones_en_vivo)
embeds a [player](https://conceptoweb-studio.com/radio/video/srtc/) using
`/srtc/videosrtc/`. The catalogue now uses that [verified 720p feed](../health/2026-12-28-jalisco-hls.json).
It matched the old feed during a 47-second muted Chrome comparison. The old
master's 486p, 360p and 288p playlists consistently returned HTTP 404, including
when explicitly selected in Chrome. Its 720p playlist still worked.
The online comparison does not establish a simulcast of terrestrial 17.3.
Confirm that relationship and find publisher-supplied stops before XMLTV export.

A text-only check of variant manifests for all five Ontario feeds and both
Jalisco URLs found no programme date ranges. Segment durations cannot establish
programme boundaries.

### Remaining holds

- **Brazil and India (continuous)** — [TV Câmara](https://www.camara.leg.br/tv/programacao-semanal)
  had page metadata and a visual start-time table. Its [events API](https://dadosabertos.camara.leg.br/api/v2/eventos)
  does not identify TV slots. [Sansad TV](https://sansadtv.nic.in/program-schedule)
  and the [Rajya Sabha schedule](https://sansadtv.nic.in/fpc-rs) timed out.
  Distinguish the two channels before sharing a collector.
- **Denmark** — the [OData schema](https://oda.ft.dk/api/$metadata) exposes
  a meeting date and start note on Møde, without a broadcast stop or TV feed.
  The mobile TV page returned 403.
- **New Zealand** — [Freeview identifies channel 31](https://freeviewnz.tv/channels/parliament-tv/).
  Its [guide](https://freeviewnz.tv/whats-on/tv-guide/) showed human-readable
  clock ranges and recess information. No verified structured broadcast
  interval was found.
- **Czechia, Spain and Thailand** — the [Chamber calendar](https://www.psp.cz/sqw/hp.sqw?k=203),
  [Congress player](https://app.congreso.es/AudiovisualCongreso/playerCanalParlamentoWeb)
  and [TPchannel TV page](https://tpchannel.org/broadcasts/tv) yielded no
  usable structured guide in this sample. Thailand's schedule links a PDF.
- **Chile and Slovakia** — [Cámara TV](https://www.camara.cl/prensa/television.aspx)
  and [TV NR SR](https://tv.nrsr.sk/) returned 403. Access remains unresolved.

Apply the [selection rules](../../docs/schedules-and-iptv.md#source-selection).
Never derive stops from the next start or copy another channel's guide.
