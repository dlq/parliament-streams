# External link review, 27 December 2026

The five published pages exposed 1,831 distinct external targets. Of these,
1,454 returned HTTP 200 in the first audit. Of the remaining 377, we retried
376 with certificate verification and deferred the Cayman Islands privacy
policy after HTTP 429. Córdoba and the Parliament of Catalonia returned 200
on retry. HTTP success alone does not establish content, playback or rights.

## Changes to 13 destinations

The inventory changes affect 94 records. Dated reports and IPU-supplied values
remain available for comparison. No legislature changed scope.

- Albania (12 records). The former court hostname failed DNS resolution.
  The Shkodër prefecture publishes the Albanian Constitution. Articles 110–114
  cover regional government and local powers.
- Guyana (10). Both old Parliament links failed DNS resolution. Parliament
  and the Ministry of Labour serve identical copies of Chapter 1:01, 2012
  revision. See articles 71–78 on local government. These are two access
  paths to one text.
- Botswana (31). The City of Francistown hosts the Local Government Act
  No. 18 of 2012. The separate ministry directory still failed TLS.
- Namibia (14). The Legal Assistance Centre hosts an annotated Constitution,
  including article 108 on regional councils. This is a non-government copy.
- Czechia (14). Act 129/2000 is listed in e-Sbírka. One browser request was
  blocked, so the inventory also links to the text on Zákony pro lidi.
  This is regional framework evidence, not Prague's separate city statute.
- Australia (10). Use Home Affairs' citizenship transcript for the roles
  of the three levels of government. Retain the earlier Parliamentary
  Education Office finding on chamber counts in the reconciliation history.
- India (2). Use the Andhra Pradesh and Karnataka legislative council NeVA
  hostnames without the invalid www prefix, including in reviewed routes.
- Brazil (1). Use the Senate's current HTTPS homepage in place of the
  redirecting address supplied by IPU.
- Sansad TV (two channels). Link to Parliament's English policy page.
  Permission remains pending.
- Rio de Janeiro. The assembly's [service guide](https://transparencia.alerj.rj.gov.br/carta-de-servicos/arquivos/3086)
  identifies TV ALERJ on page 22. Link directly to its channel and streams
  archive. This remains a link-out without a new playback claim.
- Estonia. Use the Riigikogu's working schedule for readers. The collector
  still supplies dates to the plenary API. The weekly timetable does not
  establish a particular day's agenda.

## Open checks

362 original targets remain unconfirmed, including 25 official viewing
addresses. Of the 362, 264 returned 403, 62 timed out, 14 returned 202,
10 failed in transport, three failed TLS and nine had other outcomes
(including the deferred retry). Keep these separate from confirmed removals.
Recheck from the scheduled runner before changing catalogue status.

## Follow-up on the 362 unconfirmed targets

Compared the prior results with the [catalogue link and browser audits](https://github.com/dlq/parliament-streams/actions/runs/52119154723)
and the [inventory checks](https://github.com/dlq/parliament-streams/actions/runs/52164015245).
Retried 78 timeout, transport, TLS, redirect and service-error cases locally.
The hosted runs predate these edits. HTTP 304 means the runner revalidated a
cached response. A 202 or an access challenge did not count as a recovery.

### Official viewing addresses

Of 25 original addresses, six have replacement viewing routes, four returned
200 in at least one check and 15 remain unconfirmed. These counts refer to
distinct URLs. The two Sansad TV channels share one address.

| Source | Decision and evidence |
| --- | --- |
| Portugal ARTV | The [Assembly's TV service](https://canal.parlamento.pt/) rendered live, plenary and committee navigation. |
| Swiss National Council | The [official instructions](https://www.parlament.ch/de/services/Seiten/live-stream-einbetten.aspx) identify the [original-language player](https://live.parlament.ch/content?externalid=-1&themeColor=AA9E72). It returned 200 locally and on GitHub. Keep link-out only. |
| Mato Grosso and Paraíba | The [assemblies' recorded links](2026-10-23-brazil-nine-publication-review.json) match [TV Assembleia MT](https://www.youtube.com/channel/UCIxlLEYzjWPLb_CXpc-e74w/streams) and [TV Assembleia PB](https://www.youtube.com/@LegislativoPB/streams). Both list December 2026 sittings. |
| Valencia and Cabo Verde | The [institutional link review](2026-10-23-full-queue-access.json) identifies both providers. [Les Corts](https://www.youtube.com/user/lescortsvalencianes/streams) lists plenaries and the [National Assembly](https://www.youtube.com/channel/UC5ACfRTTXZPcxtPyWQ6idGA/streams) lists the 17 December 2026 sitting. |
| U.S. Senate floor and committee pages, Santa Catarina, Catalonia | Keep. The first three returned 200 on GitHub. Catalonia returned 200 there and on local retry. |
| Navarre, Chile, Council of Europe, Spanish Congress, U.S. House committee video, Denmark, Greece, New York Senate, OSCE, Queensland, Western Australia and New South Wales | Local and hosted requests returned 403. Keep the institutional links pending a normal visitor check. Several hosted browser results showed access challenges. |
| European Parliament | The hosted webstreaming index returned 202 with zero response bytes. Verify the public index separately from the programme collector. |
| Geneva and Sansad TV | Timed out locally and failed in the hosted checks. Recheck Geneva's year-specific archive at rollover and Sansad's two channel listings when the site responds. |

Five previous URLs remain as supporting evidence for the original service or
permission review. Only Cabo Verde's old ANTV index was completely replaced
across these six entries. No new media playback or rights validation was
performed. No playback permissions changed.

### Supporting addresses

Of 337 supporting targets, eight returned HTTP 200 and four revalidated with
304. Seven replacements affect 102 inventory records, including two references
shared by the same 38 Indonesian records.

- Canada (10). Justice Canada's [Constitution Acts PDF](https://www.canada.ca/content/dam/ocmj-cjmc/files/Constitution%20Act%201867.pdf), section 92, PDF page 38.
- Namibia (14). Legal Assistance Centre [annotated Regional Councils Act 22 of 1992](https://www.lac.org.na/laws/annoSTAT/Regional%20Councils%20Act%2022%20of%201992.pdf), a secondary host.
- Indonesia (38). Government copies of the [Constitution](https://jdih.bpip.go.id/common/dokumen/the1945constitutionoftherepublicofindonesiaofficial.pdf), article 18, and [Law 23 of 2014](https://www.bkn.go.id/wp-content/uploads/2015/02/UU-NOMOR-23-TAHUN-2014-PEMERINTAH-DAERAH.pdf) on regional government.
- New Zealand (17). [Internal Affairs](https://www.dia.govt.nz/Resource-material-Our-Policy-Advice-Areas-Local-Government-Policy) describes the regional and territorial authorities.
- Italy (22). The [Presidency of the Council of Ministers](https://presidenza.governo.it/USRI/confessioni/norme/cost_art_117.html) publishes article 117 on legislative powers.
- U.S. House (1). Use the [House's own viewing page](https://www.house.gov/watch-houselive). Retain the IPU-supplied address for comparison.

318 supporting targets remain unconfirmed. These include 84 Parline links
whose country or chamber identifiers match the hosted IPU data. Matching an
identifier does not verify a profile or a specific subsection. Keep the
original primary references where an equivalent replacement was unavailable.

## Viewing follow-up, 28 December 2026

Reviewed all 15 distinct unresolved viewing addresses from the previous pass.
They cover 16 catalogue entries because both Sansad TV feeds use the same site.
Five primary destinations changed. Nine addresses gained a more specific
alternative, including three with a primary change. Four were retained without
a new alternative. A reader can open **Viewing and checks** in source details
to find the secondary links.

The evidence below distinguishes the official site's navigation, indexed
content and direct requests. The [previous hosted audit](https://github.com/dlq/parliament-streams/actions/runs/52119154723)
predates these changes. An indexed page can still block automated requests.
All nine new alternative listings returned HTTP 200 and contained relevant
material. These checks did not test media playback, continuity or reuse rights.
The alternative listings are link-outs with no programme mapping.

### More specific primary destinations

- **Spain.** The [Congress channel page](https://www.congreso.es/es/actualidad/canal-parlamento)
  points to the [Canal Parlamento player](https://app.congreso.es/AudiovisualCongreso/playerCanalParlamentoWeb).
  The player returned 200 and referenced the same manifest as the catalogue.
  [Congress recordings](https://www.youtube.com/channel/UCT3tvU3bVxOa3ZiVD-B7h9g/streams)
  include original and translated sittings. The channel ID also matches the
  [institution review](2026-10-24-published-institution-claim-review.json).
- **Denmark.** The [Folketing](https://www.ft.dk/) links directly to
  [Live-tv](https://www.ft.dk/da/aktuelt/tv-fra-folketinget/tv_kanalen_folketinget).
  The indexed navigation confirms the destination. Local HTTP 403 persists.
- **Greece.** The [parliamentary TV section](https://www.hellenicparliament.gr/Enimerosi/Vouli-Tileorasi/)
  links to multiple WebTV choices and [selected recordings](https://www.youtube.com/user/hellenicparliamenttv/streams).
  Local HTTP 403 persists on Parliament's site. The separate WebTV application
  returned an HTML shell, insufficient to identify a particular feed.
- **OSCE.** The former URL redirects to the [newsroom live page](https://news.osce.org/live).
  Local requests still returned 403. The [OSCE listing](https://www.youtube.com/channel/UCubFTvPe-ScfgiM6Zmtp5vg/streams)
  includes the same Lugano ministerial events as the indexed newsroom.
- **Geneva.** The [undated Grand Conseil video index](https://ge.ch/grandconseil/sessions/videos/)
  redirected to the 2026 archive in indexed content. This avoids fixing the
  year in the viewing link. Local requests timed out. Keep the dated archive
  as evidence of the prior recordings and check the redirect again in January.

### Additional viewing choices

- **Chile.** The [Chamber](https://www.camara.cl/) still points to CDTV.
  [Diputadas y Diputados de Chile](https://www.youtube.com/channel/UCYd5k2TyOyOmUJNx0SH17KA/streams)
  links back to the Chamber and lists broadcasts under the name used in
  [Chamber documents](https://www.camara.cl/verDoc.aspx?prmID=360300&prmTipo=DOCUMENTO_COMISION).
  Many titles omit the meeting name.
- **Council of Europe.** The [webcast portal](https://www.coe.int/en/web/portal/live)
  covers more than PACE. [PACE TV](https://www.youtube.com/channel/UCwDH2OWHMWX1ARsxg-YTGgg/streams)
  links back to the Assembly and lists autumn sittings and Standing Committee meetings.
- **U.S. House committees.** The [House](https://www.house.gov/the-house-explained/open-government)
  links to [C-SPAN's committee archive](https://www.c-span.org/congress/committees/).
  This independent service has House and Senate selectors. Both committee
  entries now use it in place of the generic C-SPAN Congress fallback.
  Floor entries keep the existing link. Congress.gov remains the House index.
- **New York.** The [Senate](https://www.nysenate.gov/about) directs visitors
  to the event calendar. [NYSenate](https://www.youtube.com/channel/UCVJzgJ1u9YANbvHDHryZO2g/streams)
  lists both session and committee recordings and matches the reviewed channel ID.
- **European Parliament.** The Multimedia Centre returned a verification
  prompt. The [Parliament's channel](https://www.youtube.com/channel/UCvU4p_w08osQsrNi_I4ZtDA/streams)
  matches the reviewed ID and includes selected debates and hearings. Keep
  the original multilingual meeting index and collector.
- **India.** [Sansad TV](https://sansadtv.nic.in/rajyasabha/a-a-rahims-remarks-private-members-legislative-business)
  identifies its [shared channel](https://www.youtube.com/channel/UCISgnSNwqQ2i8lhCun3KtQg/streams).
  Both Lok Sabha and Rajya Sabha listings were present. They do not establish
  two permanent simulcasts. Retain both linear feeds and their own schedules.

### Retained without a replacement

- [Navarre](https://parlamentodenavarra.es/es/pruebalive1.htm) lists original
  and interpreted audio. The indexed page also contains a legacy Flash prompt.
  Check both choices during a sitting. Navarra Televisión is a different service.
- [Queensland](https://www.parliament.qld.gov.au/Work-of-the-Assembly/Live-and-Archived-Broadcasts/)
  describes both chamber and committee coverage. The alternative YouTube
  listing showed special events and youth parliament. Verify a regular sitting
  and committee broadcast before changing the destination.
- [Western Australia's instructions](https://www.parliament.wa.gov.au/WebCMS/webcms.nsf/content/howtowatchparl)
  explain how to watch the Assembly. The alternative Assembly page also
  returned 403. Confirm the lower-house link when the chamber sits.
- [New South Wales](https://www.parliament.nsw.gov.au/webcasts) lists live
  webcasts and caption controls. The alternative video listing covered events
  and interviews. Retain the combined chamber and committee hub.
