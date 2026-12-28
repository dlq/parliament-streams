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

## Continuous feeds and remaining holds

Prioritize an official channel-specific XMLTV, JSON or calendar feed for any
continuous channel as soon as one is verified. No such feed was confirmed here.

- **Brazil** — [TV Câmara](https://www.camara.leg.br/tv/programacao-semanal)
  returned a presentation table. The [events API](https://dadosabertos.camara.leg.br/api/v2/eventos)
  supplied one institutional event without a verified TV slot. TV Senado has a different feed.
- **India** — [Sansad TV](https://sansadtv.nic.in/program-schedule) and its
  [Rajya Sabha schedule](https://sansadtv.nic.in/fpc-rs) timed out locally.
  Require distinct TV 1 and TV 2 listings before sharing a collector.
- **Greece** — the [programme page](https://www.hellenicparliament.gr/Enimerosi/Vouli-Tileorasi/programma/)
  returned 403, as did [Spain](https://www.congreso.es/programacion) and
  [Denmark](https://www.ft.dk/da/aktuelt/tv-fra-folketinget/tv_kanalen_folketinget).
  [Thailand](https://tpchannel.org/schedule/tv) linked a monthly PDF.
- **Ontario** — the House calendar gives starts. Require feed-specific intervals
  for the House, both committees, media and room 151. **New Zealand** also
  needs a reviewed broadcast mapping. **Chile, Czechia, Jalisco and Slovakia**
  remain discovery leads from the [input register](2026-10-28-unimplemented-collectors.md).
  These entries were triaged from catalogue and collector metadata, without
  a fresh search of each publisher.

Apply the [selection rules](../../docs/schedules-and-iptv.md#source-selection).
Never derive stops from the next start or copy another channel's guide.
