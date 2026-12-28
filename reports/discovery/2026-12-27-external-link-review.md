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
