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
