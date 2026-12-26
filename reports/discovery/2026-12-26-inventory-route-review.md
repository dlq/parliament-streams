# Inventory route review, 26 December 2026

Reviewed the 17 priorities in [run 51997891798](https://github.com/dlq/parliament-streams/actions/runs/51997891798)
for [#51](https://github.com/dlq/parliament-streams/issues/51). The eight-character
IDs identify the original findings. No change to eligibility, rights or playback.

The local replay classified two findings as routine changes, accounted for
three Tynwald directory changes and replaced eleven old targets. One priority
remains from that set. The updated plan has 1,739 targets. This was a targeted
recheck, not a fresh hosted scan. The 518 unresolved fetches in the old run
included ordinary access failures outside the priority queue.

## Four new findings

| ID | Observation and disposition |
| --- | --- |
| a9b6130e | The [ANC link](https://www.parliament.gov.za/group-details?party=ANC) filters the South African Parliament's member directory by party. Only party-only queries for unknown links move to publications. Chamber links, known URLs and withdrawals remain reviewable. |
| e80b4448 | Two more downloads of Panama's [Infojurídica Law 188 summary](https://infojuridica.procuraduria-admon.gob.pa/t_normas_print.php?numsec=55500) differed in extracted text only on the printed time line. Keep this exact print view's digest changes under page drift. A substantive edit to this summary would also appear there. Other documents keep normal review. The full [Gazette](https://www.gacetaoficial.gob.pa/storage/gacetas/2020/12/29170_A/GacetaNo_29170a_20201207.pdf) exceeds the fetch limit. No claim of legal continuity follows from these hashes. |
| a5b36d66 | The attorney general's old PDF routed to an HTML homepage. The [Assembly's copy](https://www.tha.gov.tt/wp-content/uploads/2025/12/Tobago-House-of-Assembly-Act-THA.pdf) identifies the Tobago House of Assembly Act, chapter 25:03. Retained the separate amendment links. |
| adad1bac | The Thuringian homepage gave GitHub 410 but worked locally. [Landtag Live](https://www.thueringer-landtag.de/landtag-live/) loaded twice and lists live and recorded proceedings. Switched the catalogue, planned schedule reference and maintained inventory to that page. The original rights citation stays in place. No playback test. |

## Earlier findings

| ID | Observation and disposition |
| --- | --- |
| d813de72 | The [IPU explorer](https://data.ipu.org/) omitted the last requested field. A trailing comma restored website values for 102/102 expected chambers, compared with 0/102 without it. All 102 IDs matched. Translated names remained unavailable for all 102, including on a second date. Keep the last complete baseline and withhold retirement proposals. The Colombian Senate now has one IPU website. Its [Senate homepage](https://www.senado.gov.co/) still links to the [Secretaría General](http://www.secretariasenado.gov.co/), retained independently. |
| 0b263117 | The Polish Senate copy had fewer links on GitHub and returned 403 locally. Confirmed Article 94 in the [Sejm's English constitutional text](https://www.sejm.gov.pl/prawo/konst/angielski/konse.htm#94) for the country and 16 regional references. |
| 1b41ccc1 | IPU still lists Thailand's broken Senate root. Preserve it in the comparison data. Public and scheduled access use the verified [Senate page](https://www.senate.go.th/view/1/Senate_Homepage/EN-US) and [other IPU page](https://www.senate.go.th/view/1/HOME/EN-US), both observed in the hosted run. |
| 1beb7eb8, 3c4e98ed, fafe6559 | The [Legislative Council](https://www.tynwald.im/about/legislative-council), [Tynwald](https://www.tynwald.im/) and [House of Keys](https://www.tynwald.im/about/house-of-keys) retained 23/90, 12/74 and 37/104 links in main content. Every missing URL was present elsewhere in anchors, including an HTTP to HTTPS upgrade. Reviewed nine exact label changes including branch descriptions, member wording and procedural navigation. Different labels can trigger fresh findings. |
| 5fc94975 | Guyana's Order 13 of 2004 remains unavailable at the original path. The [Local Democratic Organs Act, chapter 28:09, section 7](https://mola.gov.gy/laws/Volume%208%20Cap.%2028.04%20-%2036.011696911949.pdf#page=12) directly addresses the approval requirement. Retained the ministry volume and replaced the dead reference with [government guidance](https://dpi.gov.gy/know-your-local-government/) on council types. This does not recover the historical order. |
| 60ccc5f9 | [Panama's ministry archive](https://www.mingob.gob.pa/memoria-institucional/) now embeds the [2025 report](https://www.mingob.gob.pa/wp-content/uploads/2026/01/Memoria-2025-FINAL-BAJA-5.pdf) ending in -5 instead of -1. Monitor the archive for both comarca records. The new PDF exceeds 2 MiB, so its full contents remain unchecked. |
| a5098f23 | The Vardar development programme was unavailable. The [regional centre's consolidated statute](https://eastregion.mk/wp-content/uploads/2023/04/zakon-za-ramnomeren-regionalen-razvoj-prechiosten-tekst.pdf#page=10), Article 22, describes regional planning, projects and coordination across the country. Updated the shared basis for nine records. Skopje retains separate municipal evidence. |

### Confirm identity separately from fetch availability

The four remaining old routes were replaced using official cross-references or
indexed government pages. Confirm these on the next hosted run. Timeouts and
access restrictions remain reportable even when the inventory link is correct.

| ID | Evidence and local access |
| --- | --- |
| 20dcead0 | The [Assam Governor's Sixth Schedule page](https://lokbhavan.assam.gov.in/information-and-services/roles-honourable-governor-sixth-schedule-areas) identifies Bodoland Territorial Council. This is an institutional reference. A dedicated Assembly portal remains unconfirmed. Local timeout. |
| 4cf8c49a | The [county government](https://www.yunlin.gov.tw/) links directly to the [Yunlin County Council](https://www.ylcc.gov.tw/) root and indexed content confirms its identity. Local fetch timed out. |
| bd8f7da5 | The [Gauteng legislature page](https://www.gpl.gov.za/our-legislature/about-us/) is indexed but returned 403 locally. The [national government directory](https://www.gov.za/about-government/contact-directory/provincial-gov/gauteng-provincial-government) loaded and identifies the Speaker and legislature address. |
| d238f0a1 | The indexed [Meghalaya elections page](https://www.megdca.gov.in/pages/elections/2025/2025.html) lists both the Khasi Hills and Jaintia Hills elections. Local fetch timed out. |
