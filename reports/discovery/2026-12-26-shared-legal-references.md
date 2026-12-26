# Shared legal references and inventory redirects · 26 December 2026

The [hosted review](https://github.com/dlq/parliament-streams/actions/runs/52006576692)
observed 1,258 of 1,739 URLs. Of the 481 access gaps, 110 URLs served multiple
records. Across 940 eligible records, 102 lacked a current observation from a
directly linked source. Of those, 80 also lacked a retained observation.
These counts describe access to evidence. Eligibility, viewing availability
and rights decisions remain unchanged.

## Redirect decisions

- **Pitcairn** — Dismissed the URL comparison for the [UN working paper A/AC.109/2026/12](https://digitallibrary.un.org/record/4102971/files/A_AC.109_2026_12-EN.pdf).
  HTML entity decoding had turned the start of `&registerDownload=1` into a
  registered trademark symbol. Both snapshots have the same PDF SHA-256
  (`3dcc1f9f1808ad4a2a092b531ea4e74400679420fe4a62dfaf813d2133ec4eab`).
- **Costa Rica** — Accepted the move from pgrweb.go.cr to
  [SINALEVI](https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=871&param2=85571&param3=1&param4=).
  The redirected and direct pages identify the same Constitución Política
  of 7 November 1949, record 871, version 85571.

Both decisions apply only to the specific findings. Neither recurred in the
targeted local comparison.

## Shared sources checked locally

| Jurisdiction | Evidence checked | Eligible records gaining a current observation locally |
| --- | --- | ---: |
| Philippines | [Local Government Code, Book III](https://region5.dilg.gov.ph/camarinessur/wp-content/uploads/2018/05/LGC-Book-III.pdf#page=48), section 468 on provincial legislatures | 30 |
| India | [India Code constitution](https://indiacode.gov.in/server/api/core/bitstreams/2bd776ff-891e-444c-9344-f63df7b299fc/content#page=176), article 246 and Sixth Schedule | 17 |
| Australia | [Federal Register constitution](https://www.legislation.gov.au/constitution), [ACT section 22](https://www.legislation.gov.au/C2004A03699/2024-12-11/2024-12-11/text/1/epub/OEBPS/document_1/document_1.html) and [Northern Territory section 6](https://www.legislation.gov.au/C2004A01857/2024-12-11/2024-12-11/text/1/epub/OEBPS/document_1/document_1.html) | 6 |
| France | Senate reports supplementing the primary acts for [Saint-Barthélemy and Saint-Martin](https://www.senat.fr/rap/l10-273/l10-273_mono.html), [Saint-Pierre-et-Miquelon](https://www.senat.fr/rap/l19-634-2/l19-634-23.html), [New Caledonia provinces](https://www.senat.fr/rap/r24-759/r24-75910.html) and [Martinique](https://www.senat.fr/rap/r22-878/r22-87810.html) | 4 |
| Colombia | [Constitution](https://apps.procuraduria.gov.co/Normograma/compilacion/docs/constitucion_politica_1991.htm), articles 299–300, and [Law 2200 of 2022](https://apps.procuraduria.gov.co/Normograma/compilacion/docs/ley_2200_2022.htm), article 19 | 3 |
| Canada | [Federal explanation of legislative powers](https://www.canada.ca/en/intergovernmental-affairs/services/federation/distribution-legislative-powers.html) supplementing section 92 | 1 |

The revised plan has 1,748 URLs. All 13 new URLs passed the local monitor.
Useful institutional pages remain available for discovery alongside PDFs.
Some original links may still fail even where an alternate source succeeds.

## Larger documents and follow-up

Of 53 responses exceeding 2 MiB, 38 URLs ended in .pdf. With the 8 MiB PDF
limit, 27 passed locally, nine remained oversized, one returned HTTP 403 and
one timed out. These checks covered download integrity. Selected texts were
also inspected, including [Sri Lanka’s constitution](https://www.parliament.lk/files/pdf/constitution/constitution-upto-21st.pdf#page=189),
article 154G. The larger downloads provided a current observation for three
additional records in Sri Lanka and one in Greece.

Combining the targeted checks with the hosted baseline leaves 37 of the 102
records without current evidence, including 23 with no retained observation.
Verify those totals in the next full GitHub run before reporting a new access
gap count. Prioritize the 23 records and check the remaining oversized
responses individually. Keep host cooldowns and certificate checks in place.
