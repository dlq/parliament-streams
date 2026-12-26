# Legislature inventory follow-up, 26 December 2026

[Hosted review](https://github.com/dlq/parliament-streams/actions/runs/51992759105)
for [#51](https://github.com/dlq/parliament-streams/issues/51) after the
[initial triage](2026-12-26-inventory-triage.md). IDs below are the first
eight characters of the hosted finding IDs. Counts refer to findings, not bodies.

Of 76 priorities, 30 new Jeonnam–Gwangju bulletin posts and one changed
[contest notice](https://council.jeonnam-gwangju.go.kr/jngjassem/board/42/read/2292)
(`68968f22`) move to publications. This applies only to unknown post links on
that council's board. Known links, withdrawals and directory pages retain review.

The remaining 45 comprise 15 decisions, 17 obsolete access routes removed
from the current plan and 13 gaps still tracked. This is a local replay and
source-plan comparison. The next hosted run will collect fresh responses.
No evidence here warrants adding or removing a legislature or changing its powers.

## Redirects and documents

The [decision journal](../../data/discovery/inventory-review-decisions.json)
records exact changes. I rechecked the destinations and extracted text from
the PDFs. Previous snapshots have hashes, not the full historical text.

| Finding | Result |
| --- | --- |
| 140f5c39 | Ghana PPA still serves [Entity Categorization](https://www.ppa.gov.gh/procurement-centre/entity-categorization) with a changed hostname and slash. |
| 177cec01 | Sorsogon returned an account suspension page. Replaced it with the [regional DILG roster](https://region5.dilg.gov.ph/wp-content/uploads/2026/05/Masterlist-of-Local-Officials-2025-2028.pdf#page=31), page 31, listing provincial board members. |
| 59ca923a | [Diputados TV](https://dtv.hcdn.gob.ar/) confirmed on the dedicated Argentine Chamber host. |
| 64a97a59 | [Senado Multimídia](https://www12.senado.leg.br/multimidia/) added a slash. |
| 6bcc10cd | Japan's [House webcast](https://www.shugiintv.go.jp/) moved to the root. |
| 72f483b3 | [Santa Fe Chamber](https://diputadossantafe.gov.ar/) dropped the web subdirectory. |
| 7bc39e5b | India Code returned its homepage. Two government copies of the [Jammu and Kashmir Reorganisation Act](https://cdnbbsr.s3waas.gov.in/s3ec04d494020ff8ec181ef98ed97ac3f2/uploads/2023/11/2023110440.pdf) matched byte for byte. Verified Act 34 of 2019, 55 pages. |
| 7ee88131 | [Thurgau GRvisio](https://grvisio.tg.ch/) changed the default agenda item and language parameter on the same service. |
| f1fdf8dc | Replaced the HTTP reference with the confirmed [Shimane Assembly HTTPS page](https://www.pref.shimane.lg.jp/gikai/). |
| 402440f8 | [Basic Law on the Knesset](https://main.knesset.gov.il/EN/activity/documents/BasicLawsPDF/BasicLawTheKnesset.pdf) returned 22 pages matching the latest hosted hash after the earlier maintenance redirect. |
| 61e2c418, 959f2f10 | The Belgian Chamber's [Brussels Parliament sheet 26.00](https://www.lachambre.be/kvvcr/pdf_sections/pri/fiche/fr_26_00.pdf) returned to a previously observed hash. Confirmed the current two-page document. |
| 679f2bef, 8b60bc7f, c45e0b6c | Panama's [Law 188 summary](https://infojuridica.procuraduria-admon.gob.pa/t_normas_print.php?numsec=55500) identifies Naso Tjër Di and Gazette 29170-A. Two extractions 30 seconds apart differed only in the printed Fecha time. Earlier text changes cannot be ruled out. Future hashes can still trigger review. |

## Retired access routes

Each replacement was fetched locally. A working reference establishes identity
or supplies evidence. It does not verify a broadcast, schedule or licence.

| Finding | Current reference |
| --- | --- |
| 1032d84d | [Statistics Finland definition](https://stat.fi/en/luokitukset/sektoriluokitus/sektoriluokitus_1_20000101/code/S13132) for 40 joint municipal authority references. |
| 13c09262, ace3261f, d27d88a6 | Appenzell Innerrhoden [politics](https://www.ai.ch/themen/staat-und-recht/politik), [Landsgemeinde](https://www.ai.ch/themen/staat-und-recht/politik/landsgemeinde) and [Grosser Rat](https://www.ai.ch/themen/staat-und-recht/politik/grosser-rat). The standing page replaces a dated event. |
| 221ca7e2 | [Puducherry Legislative Assembly](https://puddu.neva.gov.in/). |
| 2321fe1c, 8fd23a2d | Rhode Island [Senate](https://www.rilegislature.gov/senators/Pages/default.aspx) and [House](https://www.rilegislature.gov/representatives/). |
| 2f60dd9c | Swedish [Sámi Parliament](https://sametinget.se/) homepage replaces the missing English path. |
| 548e8d6a | [Davao del Sur elected officials](https://davaodelsur.gov.ph/province/elected-officials) includes the provincial board. |
| 6645473b | [DILG Aurora provincial directory](https://www.riseaurora.region3.dilg.gov.ph/lgus/pg-aurora) lists the board while the provincial site is under maintenance. |
| 7829960a, 8b385358 | Alaska [House](https://akleg.gov/house.php) and [Senate](https://akleg.gov/senate.php) member pages work without www. |
| 954f9021 | Iceland's [Local Authorities Act 138/2011](https://www.government.is/library/04-Legislation/Local%20Authorities%20Act%20No%20138_2011.pdf), English version dated January 2019. |
| b922c3a4 | Puerto Rico's Vimeo listing returned 410. Kept [Cámara TV](https://www.camara.pr.gov/en/camara-tv/) with the House only. Corrected the [Senate](https://senado.pr.gov/) reference and removed House media from its record. |
| cf3ecf71 | Retained the [Dutch statute](https://wetten.overheid.nl/BWBR0028142/) for all three public bodies. Removed the broken English mirror. |
| f3d409ed | [Michigan Senate TV](https://tv.senate.michigan.gov/) works. The linked Castus archive still returns 404, including its HOME variant. |
| f64c1631 | [Suriname constitution](https://www.dna.sr/media/vyjchhar/grondwet-suriname.pdf) at the Assembly's new file path, covering ten district references. |

## Still tracked

| Finding | Evidence and next check |
| --- | --- |
| d813de72 | IPU matched 102/102 expected chamber IDs but supplied usable names and websites for 0/102. Retry the full export before drawing retirement conclusions. |
| 0b263117 | Polish Senate constitution page lost directory links on GitHub and returned 403 locally. Compare a complete render before replacing the baseline. |
| 1beb7eb8, 3c4e98ed, fafe6559 | Tynwald Legislative Council, homepage and House of Keys returned 23/90, 12/74 and 37/104 previous link counts respectively. The pages identify the correct bodies. Missing links included shared navigation and none matched known record URLs. Keep the collapse guard until a complete comparison. |
| 1b41ccc1 | Added the [Thai Senate English page](https://www.senate.go.th/view/1/Senate_Homepage/EN-US) to the maintained routes. The separately recorded IPU root still returns 404. Preserve the published value for comparison. |
| 20dcead0 | Bodoland Territorial Council root returned 404 with and without www. Department sites do not identify the Assembly secretariat. |
| 4cf8c49a | Yunlin's old index returned 404 on GitHub. The [council page](https://www.ylcc.gov.tw/cp.aspx?n=22112) and root timed out locally. Verify before switching. |
| 5fc94975 | Guyana Order 13 of 2004 returned 404. The old parliamentary host failed DNS. Locate the exact order before replacing ten references. |
| 60ccc5f9 | Panama's 2025 ministry report returned 404. Find the complete report for both comarca records. Law 188 alone does not cover both. |
| a5098f23 | North Macedonia's Vardar programme PDF returned 404. Check for a government archive copy and review applicability across nine regions. |
| bd8f7da5 | Gauteng's HTTP root returned 404. The [HTTPS legislature](https://www.gpl.gov.za/our-legislature/about-us/) returned 403, including the home variants. Confirm access before promotion. |
| d238f0a1 | Meghalaya's spaced elections path returned 404 on GitHub. The [2025 elections page](https://megdca.gov.in/pages/elections/2025/2025.html) and results timed out locally. Check both council listings. |
