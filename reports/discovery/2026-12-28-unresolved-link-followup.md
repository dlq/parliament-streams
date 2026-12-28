# Follow-up on 83 catalogue URLs, 28 December 2026

[Hosted audit 52349213028](https://github.com/dlq/parliament-streams/actions/runs/52349213028)
reported 167 unsuccessful requests. This review covers all 83 outside the
84 Parline pages with separately confirmed identifiers. Each received a
local GET with a 20-second timeout, certificate verification and no retries.
Each host handled one request at a time. No media was played.

Of the 83, 11 returned HTTP 200 locally. The other responses were 45 access
blocks, 15 timeouts, 11 certificate errors and one DNS error. The differences
between clients do not establish a general outage or recovery.

## Viewing decisions

All eight new listings returned HTTP 200 with the expected channel and
meeting metadata. The five replacement destinations cover recorded business.
The general institutional websites remain in permission evidence. Rights,
embedding, guide collection and playlist eligibility have not changed.

| Source | Decision and evidence |
| --- | --- |
| Córdoba | Keep VIVO, which loaded in 2.2 seconds. It links to [Legislatura de Córdoba](https://www.youtube.com/channel/UCuBF5oa2wSvwj7EYHK2EOKQ/streams), now an alternative with the 22nd and 23rd ordinary sittings. |
| Incheon | The local issuer check failed again. The [council’s designated channel](../health/2026-12-26-source-review.md) resolves to [this listing](https://www.youtube.com/channel/UCxCyE790GB1rpMBWkFGTzlw/streams) with the 314th session. The earlier [313th session sample](https://www.youtube.com/watch?v=wwSSXfjA9KY) matches the council identity. |
| Daegu | The council homepage links directly to [this channel](https://www.youtube.com/channel/UCb5fdR-nG-jXdSgo5DGBVhA/streams), which lists 330th session plenaries. The [reviewed 329th session](https://www.youtube.com/watch?v=AwSD2kvqCvk) links back to the council. |
| Catamarca | The [Senate listing](https://www.youtube.com/channel/UC2HnM2bfuyDnqg1BTeBd8Eg/streams) matches the [reviewed channel ID](2026-10-23-argentina-eleven-publication-review.json) and lists special and extraordinary sittings. |
| Goiás and Pernambuco | [Goiás](https://www.youtube.com/channel/UC62tBsh6awMUD5cyBrjvr8Q/streams) matches the [assembly designation](2026-10-23-brazil-nine-publication-review.json). Pernambuco’s designated handle resolves to [the assembly channel](https://www.youtube.com/channel/UCkyG4rLP-0_83lgIS38LXiQ/streams). Both list December proceedings. |
| Northwest Territories | Keep the multilingual portal with committee playlists and interpretation links. Its [main channel](https://www.youtube.com/channel/UCIq8Byxm2nyaAjTZ_-8ovrA/streams) provides an alternative covering days 107–109 of the 20th Assembly. |
| Taiwan | Keep the portal and its existing collector restrictions. Its [linked channel](https://www.youtube.com/channel/UCBVkoTHzszNtJsG7fWaHbsg/streams) lists plenary, economic and foreign affairs meetings. |
| Wales | Replace the blocked calendar shortcut with the [Senedd timetable](https://senedd.wales/senedd-business/senedd-timetable/). This page returned 200 and links to both the weekly timetable and full calendar. The calendar collector remains planned. |

## Remaining work

- Check the three new alternative listings and five primary listings from the next hosted run. A successful listing request does not verify live playback.
- Revisit Geneva’s session archive at year rollover. Its undated index, 2026 archive and institutional pages timed out.
- Keep the [previous holds](2026-12-27-external-link-review.md) for Navarre and the Australian chambers. Alternate NSW, Western Australia and Queensland routes also met access blocks. The NSW upper-house page returned both 200 and 403 on separate checks.
- Keep the congressional video index and its existing archive fallback. A House committee calendar is insufficient evidence of a video archive.
- Retain blocked rights evidence pending a verified replacement. A channel listing alone cannot establish redistribution rights.

## URL checks

The first local response is shown below. The first table contains all 21
distinct primary viewing URLs in the hosted failures. The other 62 were
supporting references only. An evidence-only result means the URL remains
monitored after a viewing link changed.

### Viewing pages

| URL | Hosted | Local | Action |
| --- | --- | --- | --- |
| [council.daegu.go.kr/](https://council.daegu.go.kr/) | timeout | 200 | Evidence only |
| [ge.ch/grandconseil/sessions/videos/](https://ge.ch/grandconseil/sessions/videos/) | timeout | timeout | Keep |
| [legislaturacba.gob.ar/vivo/](https://legislaturacba.gob.ar/vivo/) | timeout | 200 | Add alternative |
| [news.osce.org/live](https://news.osce.org/live) | browser challenge | browser challenge | Keep |
| [parlamentodenavarra.es/es/pruebalive1.htm](https://parlamentodenavarra.es/es/pruebalive1.htm) | browser challenge | browser challenge | Keep |
| [portal.al.go.leg.br/](https://portal.al.go.leg.br/) | dns error | 200 | Evidence only |
| [sansadtv.nic.in/](https://sansadtv.nic.in/) | timeout | timeout | Keep |
| [senadodecatamarca.gob.ar/](https://senadodecatamarca.gob.ar/) | timeout | 200 | Evidence only |
| [www.alepe.pe.gov.br/](https://www.alepe.pe.gov.br/) | timeout | 200 | Evidence only |
| [www.camara.cl/prensa/television.aspx](https://www.camara.cl/prensa/television.aspx) | browser challenge | browser challenge | Keep |
| [www.coe.int/en/web/portal/live](https://www.coe.int/en/web/portal/live) | browser challenge | browser challenge | Keep |
| [www.congress.gov/committees/video](https://www.congress.gov/committees/video) | browser challenge | browser challenge | Keep |
| [www.ft.dk/da/aktuelt/tv-fra-folketinget/tv_kanalen_folketinget](https://www.ft.dk/da/aktuelt/tv-fra-folketinget/tv_kanalen_folketinget) | browser challenge | browser challenge | Keep |
| [www.hellenicparliament.gr/Enimerosi/Vouli-Tileorasi/](https://www.hellenicparliament.gr/Enimerosi/Vouli-Tileorasi/) | forbidden | forbidden | Keep |
| [www.icouncil.go.kr/](https://www.icouncil.go.kr/) | timeout | certificate verification | Evidence only |
| [www.ntlegislativeassembly.ca/legislative-business/watch-session](https://www.ntlegislativeassembly.ca/legislative-business/watch-session) | forbidden | 200 | Add alternative |
| [www.nysenate.gov/events](https://www.nysenate.gov/events) | browser challenge | browser challenge | Keep |
| [www.parliament.nsw.gov.au/webcasts](https://www.parliament.nsw.gov.au/webcasts) | browser challenge | browser challenge | Keep |
| [www.parliament.qld.gov.au/Work-of-the-Assembly/Live-and-Archi…](https://www.parliament.qld.gov.au/Work-of-the-Assembly/Live-and-Archived-Broadcasts/live) | firewall block | firewall block | Keep |
| [www.parliament.wa.gov.au/watch/live/chamber/lh](https://www.parliament.wa.gov.au/watch/live/chamber/lh) | firewall block | firewall block | Keep |
| [www.parliamentarytv.org.tw/](https://www.parliamentarytv.org.tw/) | forbidden | 200 | Add alternative |

### Supporting references

| URL | Hosted | Local | Action |
| --- | --- | --- | --- |
| [council.daegu.go.kr/kr/cms/copyright](https://council.daegu.go.kr/kr/cms/copyright) | timeout | 200 | Keep |
| [dprd.kepriprov.go.id/](https://dprd.kepriprov.go.id/) | timeout | forbidden | Keep |
| [ge.ch/grandconseil/index/](https://ge.ch/grandconseil/index/) | timeout | timeout | Keep |
| [ge.ch/grandconseil/sessions/videos/2026/](https://ge.ch/grandconseil/sessions/videos/2026/) | timeout | timeout | Keep |
| [ladc.mizoram.gov.in/](https://ladc.mizoram.gov.in/) | forbidden | forbidden | Keep |
| [mediateca.cortsvalencianes.es/live](https://mediateca.cortsvalencianes.es/live) | timeout | timeout | Keep |
| [pace.coe.int/en/sessions/livestream](https://pace.coe.int/en/sessions/livestream) | browser challenge | browser challenge | Keep |
| [parlament.mt/en/reference-material/media](https://parlament.mt/en/reference-material/media?date=&tab=parliament-on-tv) | browser challenge | browser challenge | Keep |
| [parlament.tg.ch/](https://parlament.tg.ch/) | timeout | timeout | Keep |
| [parlament.tg.ch/de/datenschutz/](https://parlament.tg.ch/de/datenschutz/) | timeout | timeout | Keep |
| [parlamentodenavarra.es/sites/default/files/contenido-estatico…](https://parlamentodenavarra.es/sites/default/files/contenido-estatico-archivos/Anexo%20III%20soporte%20web.pdf) | browser challenge | browser challenge | Keep |
| [sansadtv.nic.in/about-us](https://sansadtv.nic.in/about-us) | timeout | timeout | Keep |
| [senadosalta.gob.ar/](https://senadosalta.gob.ar/) | dns error | dns error | Keep |
| [senate.be/event/20240202-plen3/20240202-plen3_nl.html](https://senate.be/event/20240202-plen3/20240202-plen3_nl.html) | browser challenge | browser challenge | Keep |
| [senedd.wales/calendar](https://senedd.wales/calendar) | firewall block | firewall block | Replace shortcut |
| [whatson.parliament.uk/](https://whatson.parliament.uk/) | browser challenge | browser challenge | Keep |
| [www.alepe.pe.gov.br/termos-de-uso-e-politica-de-privacidade/](https://www.alepe.pe.gov.br/termos-de-uso-e-politica-de-privacidade/) | timeout | 200 | Keep |
| [www.althingi.is/utsendingar/](https://www.althingi.is/utsendingar/) | browser challenge | browser challenge | Keep |
| [www.aph.gov.au/News_and_Events/Watch_Parliament](https://www.aph.gov.au/News_and_Events/Watch_Parliament) | firewall block | firewall block | Keep |
| [www.asamblea.go.cr/p/SitePages/Transmisi%C3%B3n%20en%20vivo.aspx](https://www.asamblea.go.cr/p/SitePages/Transmisi%C3%B3n%20en%20vivo.aspx) | timeout | timeout | Keep |
| [www.asamblea.gob.pa/](https://www.asamblea.gob.pa/) | certificate verification | certificate verification | Keep |
| [www.botswanaspeaks.gov.bw/article/373/watch-live](https://www.botswanaspeaks.gov.bw/article/373/watch-live) | timeout | timeout | Keep |
| [www.botswanaspeaks.gov.bw/disclaimer](https://www.botswanaspeaks.gov.bw/disclaimer) | timeout | timeout | Keep |
| [www.coe.int/en/web/portal/audiovisual-services1](https://www.coe.int/en/web/portal/audiovisual-services1) | browser challenge | browser challenge | Keep |
| [www.coe.int/en/web/portal/copyright-licensing-permissions](https://www.coe.int/en/web/portal/copyright-licensing-permissions) | browser challenge | browser challenge | Keep |
| [www.congreso.es/es/actualidad/canal-parlamento](https://www.congreso.es/es/actualidad/canal-parlamento) | forbidden | forbidden | Keep |
| [www.congreso.es/es/cem/faqs](https://www.congreso.es/es/cem/faqs) | forbidden | forbidden | Keep |
| [www.congreso.es/es/cem/mas-informacion](https://www.congreso.es/es/cem/mas-informacion) | forbidden | forbidden | Keep |
| [www.congreso.es/es/web/guest/cem/aviso-legal](https://www.congreso.es/es/web/guest/cem/aviso-legal) | forbidden | forbidden | Keep |
| [www.congress.gov/committees](https://www.congress.gov/committees) | browser challenge | browser challenge | Keep |
| [www.consilium.europa.eu/en/about-site/copyright/](https://www.consilium.europa.eu/en/about-site/copyright/) | forbidden | forbidden | Keep |
| [www.cortsvalencianes.es/es/aviso-legal](https://www.cortsvalencianes.es/es/aviso-legal) | timeout | timeout | Keep |
| [www.europarl.europa.eu/news/en/media-services/multimedia-centre](https://www.europarl.europa.eu/news/en/media-services/multimedia-centre) | forbidden | certificate verification | Keep |
| [www.europarl.europa.eu/website/multimedia-centre/en/webstream…](https://www.europarl.europa.eu/website/multimedia-centre/en/webstreaming.html) | forbidden | certificate verification | Keep |
| [www.ft.dk/da/aktuelt/tv-fra-folketinget/deling-og-rettigheder](https://www.ft.dk/da/aktuelt/tv-fra-folketinget/deling-og-rettigheder) | browser challenge | browser challenge | Keep |
| [www.gr.be.ch/de/tools/rechtliches.html](https://www.gr.be.ch/de/tools/rechtliches.html) | timeout | timeout | Keep |
| [www.hellenicparliament.gr/](https://www.hellenicparliament.gr/) | forbidden | forbidden | Keep |
| [www.hellenicparliament.gr/Dioikitiki-Organosi/Ypiresies/Other…](https://www.hellenicparliament.gr/Dioikitiki-Organosi/Ypiresies/Other-Services/Tileoptikos-Stathmos-tis-Voulis-ton-Ellinon/) | forbidden | forbidden | Keep |
| [www.hellenicparliament.gr/termsOfUse](https://www.hellenicparliament.gr/termsOfUse) | forbidden | forbidden | Keep |
| [www.juntamvd.gub.uy/public/](https://www.juntamvd.gub.uy/public/) | certificate verification | certificate verification | Keep |
| [www.jura.ch/PLT/](https://www.jura.ch/PLT/) | forbidden | forbidden | Keep |
| [www.lrs.lt/](https://www.lrs.lt/) | browser challenge | browser challenge | Keep |
| [www.nysenate.gov/about-new-york-state-senate](https://www.nysenate.gov/about-new-york-state-senate) | browser challenge | browser challenge | Keep |
| [www.osce.org/about/terms-of-use](https://www.osce.org/about/terms-of-use) | browser challenge | browser challenge | Keep |
| [www.parlament.ch/centers/documents/fr/ERD-Winterteilsession-F…](https://www.parlament.ch/centers/documents/fr/ERD-Winterteilsession-FR-25.pdf) | forbidden | forbidden | Keep |
| [www.parlament.ch/de/services/Seiten/live-stream-einbetten.aspx](https://www.parlament.ch/de/services/Seiten/live-stream-einbetten.aspx) | forbidden | forbidden | Keep |
| [www.parlament.ch/en/nr/livestream](https://www.parlament.ch/en/nr/livestream) | forbidden | forbidden | Keep |
| [www.parlament.md/](https://www.parlament.md/) | browser challenge | browser challenge | Keep |
| [www.parlament.md/galerie-video.nspx](https://www.parlament.md/galerie-video.nspx) | browser challenge | browser challenge | Keep |
| [www.parlamento.cv/](https://www.parlamento.cv/) | timeout | timeout | Keep |
| [www.parlamento.pt/](https://www.parlamento.pt/) | forbidden | certificate verification | Keep |
| [www.parlamento.pt/Paginas/2015/dezembro/ARTV-Canal-Parlamento…](https://www.parlamento.pt/Paginas/2015/dezembro/ARTV-Canal-Parlamento-na-Web-TV.aspx) | forbidden | certificate verification | Keep |
| [www.parlamento.pt/Paginas/propriedade.aspx](https://www.parlamento.pt/Paginas/propriedade.aspx) | forbidden | certificate verification | Keep |
| [www.parliament.na/](https://www.parliament.na/) | timeout | certificate verification | Keep |
| [www.parliament.na/disclaimer/](https://www.parliament.na/disclaimer/) | timeout | certificate verification | Keep |
| [www.parliament.nsw.gov.au/copyright](https://www.parliament.nsw.gov.au/copyright) | browser challenge | browser challenge | Keep |
| [www.parliament.nsw.gov.au/webcasts/lc-webcast](https://www.parliament.nsw.gov.au/webcasts/lc-webcast) | browser challenge | 200 | Keep |
| [www.parlimen.gov.my/](https://www.parlimen.gov.my/) | certificate verification | certificate verification | Keep |
| [www.sejm.gov.pl/](https://www.sejm.gov.pl/) | forbidden | forbidden | Keep |
| [www.senado.cl/comunicaciones/noticias/todo-listo-para-el-mens…](https://www.senado.cl/comunicaciones/noticias/todo-listo-para-el-mensaje-presidencial-2025) | browser challenge | browser challenge | Keep |
| [www.sg.ch/politik-verwaltung/kantonsrat.html](https://www.sg.ch/politik-verwaltung/kantonsrat.html) | timeout | timeout | Keep |
| [www.sobranie.mk/](https://www.sobranie.mk/) | forbidden | 200 | Keep |

## Hosted follow-up and viewing-page review

[Run 52354432396](https://github.com/dlq/parliament-streams/actions/runs/52354432396)
returned HTTP 200 for all nine new URLs. Of the original 83, four recovered
(Córdoba, both Daegu references and the Riau Islands), one was replaced,
52 were blocked and 26 returned errors. Two additional Luxembourg requests
timed out. The direct Chamber TV page opened in local Chromium. The count of
unreachable primary URLs fell from 21 to 16. All 22 fallback pages responded.

The audit checked 664 of 924 URLs. A Wikidata API cooldown deferred 260 page
requests before the first page check. The report does not distinguish the
specific API trigger. All 84 Parline codes were confirmed despite blocked pages.

Muted Chromium checks with media requests blocked produced these results.
No active broadcast or playback was verified.

| Destination | Observation and decision |
| --- | --- |
| [Geneva](https://ge.ch/grandconseil/sessions/videos/) | Both the undated archive and 2026 page timed out after 23 seconds. Indexed content shows session lists. Keep the undated address and check rollover during the first 2027 sitting. |
| [Navarre](https://parlamentodenavarra.es/es/pruebalive1.htm) | The portal and homepage presented browser challenges. Indexed content lists original and interpreted audio alongside a legacy Flash prompt. Verify the player and both audio options during a sitting. |
| [Queensland](https://www.parliament.qld.gov.au/Work-of-the-Assembly/Live-and-Archived-Broadcasts/live) | HTTP 200 with chamber and committee sections and no current committee broadcast. Retain the combined page. |
| [Western Australia](https://www.parliament.wa.gov.au/watch/live/chamber/lh) | HTTP 200 with a Legislative Assembly off-air notice and sitting calendar. Retain the lower-house page. |
| [New South Wales](https://www.parliament.nsw.gov.au/webcasts) | The hub and lower-house route presented browser challenges. Indexed content showed no active webcasts and included caption instructions. Keep the combined hub pending a sitting-day check. |
