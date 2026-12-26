# Legislature inventory review, 26 December 2026

Reviewed [#51](https://github.com/dlq/parliament-streams/issues/51) using the
[5 December report and snapshot](https://github.com/dlq/parliament-streams/actions/runs/47546830636).
The inventory has 1,412 entries across 71 country groups. This pass changes
eight evidence routes. Membership, eligibility, catalogue links and playback
remain unchanged.

## Replaying the report

The hosted run observed 1,263 of 1,741 sources. Its 1,475 findings included
earlier pending observations. For an offline replay I reused successful snapshot
observations, the recorded errors and the IPU response requested again for
5 December. The revised prioritization selected 58 findings before individual
decisions and 36 afterwards. This is a replay of the old source set. The next
hosted run will test the replacements and any new changes.

| December evidence | Raw | Disposition |
| --- | ---: | --- |
| Directory links | 19 | Reports, programmes, news, legal texts, competition notices, a calendar and a glossary. No new institution identified. |
| Changed label | 1 | A Uruguay news article changed from generic link text to its headline. |
| Redirects | 29 | Two accepted findings for Manipur and 27 dismissed as institutional changes. |
| Changed page fingerprints | 948 | 945 HTML changes in the full report. Three PDF observations remain priorities. |
| Access gaps | 478 | 33 priorities and 445 additional access observations in the full report. |

See the [49 exact decisions](../../data/discovery/inventory-review-decisions.json).
The 945 HTML changes were classified by evidence type. No substantive legal
review of every page is implied. Sensitive query values are omitted.

## National coverage

The [IPU data explorer](https://data.ipu.org/) response for both 5 December
and 26 December contained 286 distinct chamber IDs. All 102 expected in-scope
IDs matched, with no additional in-scope ID. All 286 chamber names were
“No information available” and the website column was absent. The old parser
rejected the entire export. The new check compares IDs, activity and available
metadata, records the gap, withholds retirements and preserves any previous
complete observation. Names and websites need a future complete export. The
crosswalk does not cover every constitutional body in the inventory.

## Route follow-up

I rechecked the 477 non-IPU gaps with the repository fetcher (six workers,
10-second timeout, 2 MiB response limit and host backoff). Of those, 59 passed
the initial response and content checks. This includes unrelated destinations
and partial directories. No automatic recovery or identity decision follows.
The IPU export was checked separately. I also checked the 26 distinct redirect
sources other than the obsolete Manipur domain. Three Slovak routes returned
bot detection pages with HTTP 200. They remain access gaps.

The following replacements returned HTTP 200 with institutional identification.
The old references remain in the dated service register. Their exact URLs are
excluded from the monthly service-reference input for the corresponding body.

| Record | Replacement | Reason |
| --- | --- | --- |
| india--manipur | [Manipur Legislative Assembly](https://assembly.mn.gov.in/) | Historical domain redirected to unrelated gambling sites in two observations. |
| south-africa--north-west | [North West Provincial Legislature](https://nwpl.gov.za/) | Old domain led to a music download site. |
| india--telangana | [Telangana Legislative Assembly](https://tsla.neva.gov.in/) | Old page title only repeated the domain. The government portal names the Assembly. |
| india--nagaland | [Nagaland Legislative Assembly](https://nagaland.neva.gov.in/) | Previous government directory path returned 404. |
| germany--bremische-burgerschaft | [Bremische Bürgerschaft](https://www.bremische-buergerschaft.de/) | Old mobile query returned 404. The root identifies the parliament and warns of service limitations. |
| japan--nara | [Nara Prefectural Assembly](https://www.pref.nara.lg.jp/n161/1690.html) | Old menu path returned 404. |
| taiwan--nantou | [Nantou County Council](https://www.ntcc.gov.tw/) | Retired index path returned 404. |
| taiwan--taitung | [Taitung County Council](https://www.taitungcc.gov.tw/) | Retired index path returned 404. |

## Remaining priority checks

- Of the original 28 HTTP 404s and one 410, five have replacements above.
  The Missouri Senate chamber URL returned a Missouri House page locally.
  Check chamber identity before accepting that route. Recheck Yunlin and
  Jaintia Hills, which returned no local HTTP status.
- Remaining missing pages cover Gauteng, three Appenzell Innerrhoden routes,
  Aurora, Davao del Sur, Bodoland, Michigan Senate, Puducherry, Puerto Rico
  House, both Alaska and Rhode Island chambers, Thailand Senate and supporting
  documents for Iceland, North Macedonia, Guyana, Suriname, Panama and the
  Caribbean Netherlands. Preserve the distinction between a missing document
  and a missing legislature.
- Tynwald, House of Keys and Legislative Council pages displayed their titles
  but yielded 12, 37 and 23 links against 74, 104 and 90 previously. Inspect
  the redesign before replacing the comparison baseline. No link withdrawal
  was inferred.
- The Knesset Basic Law PDF matched the December fingerprint locally after a
  prior maintenance redirect. Two earlier Panama observations concern the
  same legal document (numsec 55500), which again changed bytes. Review the
  legal text independently before treating either as a legal change.
- Repeat the national comparison when IPU translations and website data return.
  Review the full access and HTML groups separately for coverage and provenance.
