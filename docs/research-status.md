# Research Status And Evidence

[Documentation index](README.md) · [Catalogue eligibility](catalogue-scope.md)

## Inventory evidence follow-up — 27 December 2026

The [hosted review](https://github.com/dlq/parliament-streams/actions/runs/52159120169)
flagged two changes to the [Italian Chamber homepage](https://www.camera.it/).
Requesting JSON reproduced the 31-byte error response and requesting HTML
reproduced the homepage. The fingerprints matched both directions of the
change. We dismissed those two transitions and kept monitoring the site.

All 77 provincial boards assessed under the Philippine Local Government
Code share three government citations. Two returned 403 and the regional
PDF timed out, leaving 36 without another current observation. The
[Lawphil copy of Republic Act 7160](https://lawphil.net/statutes/repacts/ra1991/ra_7160_1991.html)
provided Section 468 in a local check. We added it alongside the government
sources for all 77 boards. The five boards reviewed under Bangsamoro law
retain their separate references. This check covers statutory authority
only. The next hosted review will test access from GitHub.

## Parline viewing review — 27 December 2026

The [37 chamber decisions](../reports/discovery/2026-12-27-chamber-viewing-review.json)
map 13 chambers to existing services and ten to eight newly published links.
The [muted browser samples](../reports/health/2026-12-27-parline-deep-browser.json)
cover Cyprus, Poland’s Sejm, Singapore, Argentina’s Senate, Latvia, Germany’s Bundesrat, South Africa
and Trinidad and Tobago. The last two services cover both chambers. The [follow-up review](../reports/discovery/2026-12-27-webcast-followup.md)
adds the Dominican Senate and Bulgarian National Assembly and confirms Ghana
plenary coverage. That pass left 12 unmatched chambers and
six reverse flags. Of 32 newly inaccessible URLs, 27 worked on local recheck.

The [alternate source review](../reports/discovery/2026-12-27-alternate-chamber-sources.md)
then added 13 viewing links for 11 of those 12 chambers.
A [scheduled repeat on Malta Parliament TV](../reports/health/2026-12-27-malta-parliament-tv-deep-browser.json)
confirmed the last chamber. A local replay now has no unmatched Parline
webcast claims and the same six reverse flags. The catalogue has 285 sources,
including 244 official viewing links. There are 258 eligible identities with
a documented match across 271 distinct catalogue IDs. No new IPTV or XMLTV
admissions.

## US Senate hearing schedules — 26 December 2026

The [Senate XML investigation](https://github.com/dlq/parliament-streams/issues/54)
resolved the October access hold for normal hosted collection. On 13 November
the local XML request still returned HTTP 403. The [hosted collector](https://github.com/dlq/parliament-streams/actions/runs/43464244686)
read 17 hearings after the fix for dated no-hearing placeholders.
The [official listing](https://www.senate.gov/committees/hearings_meetings.htm)
gave no confirmed time for the 17 November Rules and Administration hearing
in SR-301, although the XML supplied midnight.

The [corrected run](https://github.com/dlq/parliament-streams/actions/runs/43467744797)
published 16 fresh hearings with no midnight starts. The parser omits
ambiguous midnight values, interprets timed hearings in `America/New_York`
and leaves end times unknown. These are institutional events. A hearing
start alone does not establish a linear TV slot. The [26 December audit](https://github.com/dlq/parliament-streams/actions/runs/51979603624)
recognized an empty window. Malformed records still produce an error.

## Swiss, Indonesian and Manx Context Alignment — 29 October 2026

The ten mapped Swiss cantons and national context now share the official 2026
swisstopo source. All 26 source cantons contribute to the national outline; only
the existing ten catalogue regions are displayed. Moutier stays in Jura. All six
mapped Indonesian provinces, including North Kalimantan, now share the pinned
OCHA/HDX geometry used to derive their national background. That source represents
2019: its 34 units are processing inputs, not a claim about today's province
inventory or newly published legislative bodies. Isle of Man uses the same
territorial geometry for its region and national context.

All source units pass coverage checks. Joint simplification groups nearby islands
together and preserves every source component, hole and component interior point;
Indonesia retains 5,103 national components. The offline map audit reports no
invalid outlines, regional overlap leads or mismatches between explicitly shared
regional/national sources. Cross-country source differences and source-vintage
limits remain; these checks do not certify international borders or a cadastral
survey. Initial overview requests remain unchanged. The detailed Indonesian file
is larger (about 0.84 MB gzip), fetched only when its national context is needed
at regional zoom. Geographic regression tests and muted desktop/mobile map checks
pass. [Pinned sources and rebuild method](../site/assets/maps/ATTRIBUTION.md#swiss-indonesian-and-manx-context-reconciliation--29-october-2026).

## Korean Boundary Reconciliation and Data Link Alignment — 29 October 2026

All nine mapped Korean regions and their detailed national context now use one
October 2026 SGIS-derived snapshot maintained by vuski/admdongkor: 3,559 source
units grouped into 16 first-level areas. Explicit codes and native names determine
membership. Gunwi remains in Daegu; the source also reflects the current Incheon
and Jeonnam–Gwangju organization. Joint simplification preserves all components,
holes and original component interior points, including 1,099 national island
components. The offline audit reports no invalid outlines or regional overlap
leads across all 160 mapped area features and 40 country context files.

The other seven Korean areas are used only as unlabelled national context; this
pass does not validate their individual authority or every upstream shared edge.
These are navigation outlines from a maintained snapshot, not a new cadastral
survey. The default country rebuild preserves this licensed source override.
[Source, attribution and rebuild method](../site/assets/maps/ATTRIBUTION.md#korean-source-reconciliation--29-october-2026).

Data and methods labels and download links now share a text baseline. Browser
checks cover all 13 public/supporting rows, mobile stacking, link targets,
accessibility and console health. Catalogue, inventory and schedule membership
are unchanged by these presentation corrections.

## Zoomed Map Presentation — 29 October 2026

Small-area circles now hand over to the actual polygon at the current zoom,
preserving one accessible target and keyboard focus. The desktop Europe check
reduces 57 overview markers to eight active markers at regional zoom. Focus uses
a constant-width boundary stroke instead of a zoom-enlarged SVG outline box.

The initial 1:110m world overview is retained for loading cost. At zoom scale two
and above, the map loads visible relevant 1:10m national context files from the
same Natural Earth release used for most regional polygons, with the Korean
source override described above. Forty context files are available; they are fetched individually and
are not part of the initial map requests. They reduce the large coastline mismatch
in the tested Europe, Japan and Sicily views. Different-source regional edges
and countries outside this context set retain their documented limits.
[Sources and rebuild method](../site/assets/maps/ATTRIBUTION.md#detailed-national-context-at-regional-zoom--29-october-2026).

## Map Geometry Corrections — 29 October 2026

The geometry audit found an unrelated Maltese Victoria component in Australia's
Victoria outline, an incomplete Åland aggregate, mixed-vintage Swiss boundaries
and eight invalid regional MultiPolygons. The corrections remove the wrong
Victoria component, use Statistics Finland's 2026 Åland region, align all ten
mapped Swiss cantons to the same official 2026 source and dissolve/repair invalid
components. Sicily retains all nine provincial components with their shared
internal borders dissolved. Moutier is now inside Jura and outside Bern.

Follow-up coverage checks identified thin rounding overlaps between Córdoba
and its neighbors, and between Santa Catarina and Paraná. Restoring six-decimal
Natural Earth source coordinates resolves both country coverages. Shared-edge
display simplification now reduces the regional file from 4.51 MB to 3.21 MB
(1.57 MB to 1.13 MB gzip). All polygon components, holes and original component
interior points are retained; Åland and French territorial geometry use smaller
tolerances. At that checkpoint Korean geometry and the three institution-location
Points were unchanged; the Korean follow-up above supersedes that geometry.

All 160 area features pass the offline topology check. Geographic regression
tests cover the discovered wrong-place and missing-land cases. This does not
certify every outline against current official geography. The Korean mixed-source
overlaps identified at this checkpoint are resolved in the follow-up above. [Sources, modifications and limits](../site/assets/maps/ATTRIBUTION.md#29-october-2026-correctness-corrections).

## Subnational Authority Recheck — 29 October 2026

The project owner retained the three Basque foral inclusions pending a substantive
challenge. Ordinary Spanish provincial diputaciones remain outside that exception.
All **835 eligible subnational identity records** have authority explanations,
primary references and provenance; their public-inventory statuses agree and the
142 added chamber/organ records resolve to eligible anchors, preserving parent,
sibling-chamber and distinct same-canton direct-democracy relationships.
These are record-consistency checks, not 835 fresh legal confirmations.

Fourteen renewed framework readings concern 307 records, with explicit limits
for ordinance rank, special grants and older consolidations. The remaining
individual legal refresh is still open, including Colombian retrieval and named
special-status cases. No inventory membership or viewing sources changed.
[Evidence, primary sources and follow-up](../reports/discovery/2026-10-29-subnational-authority-recheck.md) ·
[Required authority evidence](catalogue-scope.md#evidence-required-for-a-subnational-decision).

## Hosted Collector Release — 28 October 2026

The [first published structured-collector run](https://github.com/dlq/parliament-streams/actions/runs/40747783733)
passed CI, CodeQL, data-product validation and Pages publication. The deployed
catalogue matched commit `26b6618`; all 26 collectors appeared in the schedule
snapshot. Câmara collected 17 events, California three and Harmony 57, with
Bermuda empty. Four HTTP 403 holds remained: Taiwan, Knesset, US Senate XML and
New York ICS. The exported guide had 241 programmes. These are dated hosted
observations, separate from the earlier local counts below.

## Five Structured Collector Implementations — 28 October 2026

There are now **26 collectors / 42 parser-connected viewing records**, across
31 metadata URLs; 219 catalogue records retain official links without an active
collector. New inputs are Câmara institutional event JSON, California calendar
export parameters, Harmony JSON for the Canadian House/Senate and Bermuda,
US Senate hearings XML and New York session ICS. The two US feeds remain live
access holds; their implemented parsers do not imply fetched programme data.
Harmony's corrected 17-digit watermark resolves the earlier 500 probes.
No new linear/XMLTV mappings, viewing services or rights decisions are inferred.
[Implementation evidence and live results](../reports/epg/2026-10-28-structured-collector-implementation.md).

The earlier shortlist and retention totals below are dated checkpoints.

## Structured Collector Retention — 28 October 2026

The later same-day scope decision removes nine presentation-based collectors and
their tests. There are now **21 collectors / 35 parser-connected records** across
24 metadata URLs, with 226 catalogue records retaining official links only.
All 261 viewing sources, map/search membership and playback/rights policies stay.
Machine-readable HTML fields remain in scope; Bundestag is the sole hybrid
exception. Earlier same-day additions/rankings below are historical checkpoints.

The fresh local run at **17:49:36 UTC** has 16 successful sources, four empty and
one Knesset 403, with 679 events across 16 fresh schedules. The validated bundle
exports **242 programmes across seven populated XMLTV channels**, with 44
channel definitions and unchanged four stable / 38 broader playlist admissions.
A same-input comparison preserves all 246 earlier XMLTV entries after retirement;
website-only listings and possible future guide coverage are reduced.
[Retirement decisions and evidence](../reports/epg/2026-10-28-structured-collector-retirement.md) ·
[Current input discovery register](../reports/epg/2026-10-28-unimplemented-collectors.md).

## Three Prioritized Collectors — 28 October 2026

Rhode Island Cablecast, French public commission broadcasts and Luxembourg's
broadcast-marked agenda now bring coverage to **30 collectors / 46 records** in
the unchanged 261-source viewing catalogue. The new local results have 28 explicit
Rhode Island ranges, 19 French starts and three Luxembourg starts. XMLTV admits
26 Rhode Island ranges, quarantining a three-second source overlap; the European
listings remain start-only event directories. The complete validated snapshot
has 246 programmes across seven XMLTV channels, 45 definitions and unchanged
four stable / 38 broader playlist admissions.

The current local run has 22 successful sources, six empty and two errors:
Knesset 403 and a timed-out UK request with bounded stale recovery. Existing
hosted audit evidence confirms HTTP access to all three new base pages; hosted
execution of the new parser code remains a release check.
[Contracts and measured evidence](../reports/epg/2026-10-28-priority-collectors.md) ·
[All 231 remaining candidate inputs](../reports/epg/2026-10-28-unimplemented-collectors.md).

## Collector Stabilization — 28 October 2026

The catalogue remains at **261 viewing sources** with **27 collectors**. Corrected
Ontario scope leaves **43 parser-connected records** and **218 planned records**;
four rooms previously advertised the House-only parser. JSON error isolation,
Irish partial guides, Italian optional metadata, UK DST handling and provider
fallback precedence now have regression checks. Assumed broadcast dates remain
visible in JSON but are excluded from XMLTV.

The fresh **local** snapshot at 15:42:37 UTC has 20 successful sources, six empty
results and one error (Knesset HTTP 403): 743 events across 21 schedules, with no
stale channels. Taiwan worked locally; this does not resolve its GitHub runner
403 hold. The validated bundle exports 221 programmes across six populated XMLTV
channels. Rhode Island Cablecast is the next recommended collector; France and
Luxembourg are optional, lower-priority start-only discovery sources.
[Corrections, limits, evidence and ranked candidates](../reports/epg/2026-10-28-collector-stabilization.md).

## Nordic EPG Continuation — 26 October 2026

The catalogue remains at 261 usable viewing sources. **45 records** now connect
to **25 implemented collectors** through 31 recorded metadata URLs; 216 records
retain planned extraction. Norway adds identified plenary and public-room
hearing starts; Sweden adds explicit chamber-calendar starts. Written deadlines,
conditional or unknown starts, distant plans and calendar end placeholders do
not become programmes. Official times are normalized to UTC with named source
zones, independently corroborated against public meeting/webcast notices.

These calendars improve schedule discovery without a new linear-feed mapping or
additional XMLTV programme ranges. The 14 reviewed mappings, 44 XMLTV definitions
and four stable / 38 broader playlist admissions stay unchanged. Denmark and
Greece retain freshly reproduced access blocks; Finland's archive timestamps and
future-plan shell remain unresolved.
[Evidence, measured preview and remaining gaps](../reports/epg/2026-10-26-nordic-coverage.md).

## Viewing Catalogue Separation — 26 October 2026

The October catalogue had **261 usable viewing sources** with 38 direct-playback,
three provider embeds and 220 official viewing links. Nine unready feed records
moved to researching candidates with their complete evidence/history retained.
Spain, Estonia and Ontario keep their usable sibling services. Mongolia remains
an eligible inventory entry without a published viewing match.
El Salvador sits outside the maintained 71-country inventory; its institutional
identity and viewing evidence remain in its candidate.
The inventory still has **940 eligible identities** and eight separate legal holds;
221 eligible identities have exact catalogue matches covering 239 source IDs.

That separation checkpoint had **43 parser-connected records** and 218 with planned extraction.
The retired Ontario closed-caption variant no longer duplicates House schedule
coverage. The 23 collectors, four stable / 38 broader playlist admissions and
44 XMLTV channel definitions remain unchanged. Collection counts vary by build.
This is a publication-boundary correction, not a new media, EPG or rights review.
[Decision and retained candidates](../reports/discovery/2026-10-26-catalogue-research-separation.md).

## Earlier EPG Coverage Checkpoint — 26 October 2026

At that earlier checkpoint the catalogue contained **270 sources**. **44 records**
were connected to implemented parsers through **28 recorded metadata URLs and 23 collectors**;
226 records retain planned extraction. Metadata URLs include human recovery
links, while collectors separately record their actual dated requests.

The [continuation report](../reports/epg/2026-10-26-coverage-pass.md) and
[measured data](../reports/epg/2026-10-26-coverage-pass.json) describe a verified
**local publication preview at 05:52:28 UTC before publication**:
787 events, 600 with ends, and **396 XMLTV programmes across seven channels**.
Ireland and Germany contribute 149 and three complete ranges respectively, with
exact linear-channel mappings. Ireland's 11 terminal daily ends stay unknown.
Mauritius adds one dated start-only event, without a linear guide mapping.
Source/date/markup checks reject unrelated feeds, conflicting duplicates and
truncated replies. Both new linear guides retain link-out viewing policies.

New Zealand's House-only public calendar API now returns a healthy current empty
window, independently supported by its official sitting-status response. A
historical replay confirms explicit source dates, IDs and time ranges; calendar
intervals remain outside XMLTV until broadcast continuity and breaks are resolved.
Portugal now retains official IDs, locations and safe links, skips missing clocks
and all-day rows, and leaves ambiguous Lisbon DST clocks unresolved. Its repeated
23:59 calendar ends do not establish broadcast end times.

There are 14 reviewed mappings and 44 XMLTV definitions, distinct from seven
populated guides. The playlists stay at four stable / 38 broader entries. All
18 populated schedules are fresh: 17 collectors return events and six return
healthy empty results, with no errors or retained stale channels. Media playback
and reuse admission are unchanged.
These are dated preview measurements; Pages regenerates live schedules and
exports from current source responses during deployment.

The [first](../reports/epg/2026-10-25-coverage-pass.md) and
[second](../reports/epg/2026-10-25-second-pass-coverage.md) 25 October passes remain
historical checkpoints. EBS/Italian end times, TV Câmara's collection-date starts,
Greece/Sansad access, Thailand's recurring PDF and other access/mapping/time holds
remain explicit. NATV currently returns HTTP 400; Australia's checked current
route returns HTTP 403. This pass does not freshly check every planned URL.

That checkpoint linked 247 catalogue IDs to 222 exact eligible identities;
the eligible inventory remains 940. The quality report classifies every catalogue
ID by parser, collection, mapping and programme state. Missing parsers and named
access/time/mapping holds remain explicit. Measured collection and verification
results are documented with each pass.

## Earlier Held-Source Review — 25 October 2026

The preceding thirteen-source viewing review brought the catalogue to
**269 sources**: Iceland, Moldova, Catamarca Deputies, San Luis Deputies, Salta
Senate, Zug, the French Community, Liberec, Zlín, Madeira, Kepulauan Riau, Chakma
and Lai. Iceland's confirmed sample is a historical committee archive; other
date, live-service and browser limitations remain explicit in each record.
Six existing Argentine chamber crosswalks are resolved without duplicate sources.
Finland already had a catalogue record; its evidence is updated rather than
adding another entry.
[Publication decisions](../reports/discovery/2026-10-25-held-source-publication-decisions.json).

That viewing-review checkpoint had **222 exact eligible identity matches**,
linking 246 distinct catalogue IDs. The subsequent EPG pass adds Quebec's
separate TV service to the [current baseline](../reports/discovery/2026-10-25-institution-service-baseline.md).
The [25 individual follow-ups](../reports/discovery/2026-10-25-service-review-continued-held-sources.json)
bring renewed partial checks to **308**, with **632 earlier-only service checks**.
This continuation does not freshly replay every eligible institution. Retained
older playback, new substantive frames, programme-data gaps and seven separate
rights questions remain distinguishable. No IPTV admission or implemented XMLTV
parser is added.

Basel-Stadt, Valais and Budapest retain specific source/content holds.
Entre Ríos's inspected clip was an interview and Santa Fe's was a history/room
tour; neither establishes ordinary recorded legislative business. France Senate,
Chile Sala IV and Rivera remain the three researching formal candidates.

Six new regional outlines and three explicitly labelled institution-location
markers cover the new jurisdictions on the map. The French Community, Chakma
and Lai markers do not claim linguistic or autonomous territorial boundaries.
Seven new flag assets and the French Community's documented reuse of its adopted
flag bring flag coverage to **256 records**, with **13 neutral marks** retaining
their design/adoption gaps.
[Flag evidence](../reports/discovery/2026-10-25-continued-catalogue-flags.json).

The monthly discovery plan now has **1,464 unique check targets**, including all
270 catalogue records. Of 940 eligible identities, 938 have ordinary page routes;
Ngäbe–Buglé's General Congress and Sri Lanka's North Central province retain
document-only route gaps. Inventory monitoring validates **1,744 deduplicated
evidence sources**. These are offline input checks; they do not confirm current
URL access, programme coverage or reuse rights. Strict schema validation also
encoded two space-containing evidence links and removed one malformed historical
VOD seed while retaining its official viewing-page leads and original report.

Local desktop, 390px and 320px checks cover all new catalogue links, exact public
crosswalks, country searches, flags, map locations and planned programme links.
Nearby council locators are separated with leader lines to their source
coordinates. These checks load no external source or media and do not certify
broadcaster availability or programme accuracy.
[Integration evidence](../reports/health/2026-10-25-held-source-integration-ui.json).

All research playback was stopped following the audio request. Future browser
media checks must suppress audio before navigation, using process-level muting
and pre-playback guards; muting only after a player loads is insufficient.

## Resumed Metadata, Media, EPG And Rights Review — 24 October 2026

The service phase now starts from **all 940 eligible identity records** in the
reconciled inventory. The default public list's other eight entries are specific
legal holds. Umbrellas, chambers and organs remain separate record grains.

The [24 October service baseline](../reports/discovery/2026-10-24-institution-service-baseline.md)
and [per-record queue](../reports/discovery/2026-10-24-institution-service-baseline.json)
document **203 exact catalogue matches and 737 without a documented match**.
The renewed pass now has **302 individual partial source follow-ups**, including
all **103 main national chamber identities** across the 71 country groups. It
also covers Canadian treaty legislatures, Basque foral assemblies, ten Indian
autonomous councils, Budapest/Zagreb, six special formations/organs, all 20 Croatian
counties, all 104 newly separated US regional/territorial chamber identities,
the 36 remaining Argentine/Australian/Indian/Bermuda/Manx organs and all 14 Czech
regional assemblies. Exact
institutional/provider names, programme surfaces and seven distinct rights claims
have dated confirmations and unresolved dimensions in the linked reports.

Of the historical 652-body cohort, 14 records have renewed follow-ups and 638
retain earlier evidence. All **288 identities outside that cohort now have an
individual renewed follow-up**. Together, the two stages account for every one
of the 940 eligible records; no expanded identity remains without an individual
service disposition. The 638 earlier-only cases were not all freshly replayed or
page-inspected in this renewed batch. None of these partial checks closes every
dimension, so zero unreviewed expanded identities does not mean zero remaining
validation work.

Selected fresh recordings decode for the Belgian House, Czech Senate,
Moravia-Silesia and the three Basque assemblies. Finland's initial sample decodes
but its seek stalls; Álava's initial WebKit playback succeeds but later seeking
does not advance. These are scoped, muted samples rather than source-wide current
live, audio, languages, captions or room-inventory certification. Bizkaia's clock
difference is resolved as viewer-timezone formatting; Gipuzkoa's committee camera
clock mismatch remains separate. [Basque technical follow-up](../reports/discovery/2026-10-24-service-review-basque-playback-followup.json).

EPG gates remain explicit: Gipuzkoa's linked RSS has February 2016 entries;
Bulgaria's documented API returns empty sampled upcoming lists; California's
proposed television programmes lack end times and can change; Taiwan includes secret-session agenda
items. Current notices beside old agenda indexes, upload versus sitting dates,
contradictory date text and Cree Nation's calendar/terms integrity issues are not
silently converted into programme entries. No implemented XMLTV parser is added.

The rights pass corrects France's Assembly multimedia classification, records
the Dutch meeting-material licence separately from occasional events and replaces
overbroad Canadian House/Senate no-reuse labels with their conditional proceedings
grants. Canada retains official link-outs; the later publication pass replaces
France’s extracted research feed with a supported official viewing-page link.
The current Appenzell leaflet's official-signal restrictions are now fully read.
[Rights findings and conditions](source-rights-and-permissions.md).

New evidence separates linking, embedding, direct playback, rebroadcast,
copying/recording, audiovisual reuse and programme-data rights. No record is
marked complete across every requested dimension. The subsequent publication pass
adds 13 scoped official viewing links, bringing the catalogue to 256. Authority
clearance, source checks and catalogue matches are distinct progress measures.
The baseline builder performs offline reconciliation, not fresh media or rights
validation.

## Scoped Publication And Integration — 24 October 2026

[Publication decisions](../reports/discovery/2026-10-24-institution-publication-decisions.json)
cover all 302 renewed identity reviews and 22 additional historical leads:
**13 publish, 47 retain exact existing catalogue coverage, and 264 retain specific
publication holds**. The 638 earlier-only service checks remain dated evidence;
this pass does not claim fresh playback for all 940 eligible identities.

New official viewing links cover the Belgian House, Czech Senate, Álava, Bizkaia,
Gipuzkoa, Moravian-Silesian Region, Geneva, St Gallen, Mecklenburg-Vorpommern,
South Tyrol, Campania, Eastern Cape and Kinmen. Every addition has an exact
inventory crosswalk, candidate, parent-country search mapping, map representation
and planned programme-navigation link. Recorded-only, historical, selected-clip
and browser limitations remain in source notes. No additional native player,
IPTV stream or XMLTV parser is inferred.

France's Assembly, Luxembourg Chamber TV, Nunavut TV and the Swiss National
Council now link to independently supported official viewing pages. Their old
extracted endpoints are removed from published records. Nine specific-feed
research entries then retained their unresolved reasons under **Viewing not
enabled**, distinct from legislative-authority eligibility. The 26 October
catalogue separation subsequently moved those full records into candidates. The public
Legislatures evidence disclosure now exposes current source follow-ups and their
separate unresolved findings.

Four former flag holds and ten new regional flags are resolved with sourced
assets; Belgium reuses its bundled flag. Catalogue and schedule share the same
registry. Ten remaining neutral marks have exact design/adoption dispositions;
Eastern Cape's available Commons drawing is explicitly unofficial.
[Flag follow-up](../reports/discovery/2026-10-24-catalogue-flags-followup.json).

Monthly discovery now derives targets from the current catalogue, eligible
inventory, historical routes and maintained service reviews: **1,449 unique
targets**, **256/256 catalogue sources** and **938/940 eligible identities with
ordinary page routes**. Ngäbe–Buglé's General Congress and Sri Lanka's North
Central province retain document-only source gaps. The inventory monitor has
1,730 deduplicated sources. Time budgets, monthly rotation and per-identity
attempt/access/skip counts prevent omissions being mistaken for completed checks.
These actions report findings for review; they do not promote records or add
programme parsers automatically. CI now checks baseline/snapshot/input consistency.
The updated scheduled jobs have not yet been dispatched on these local changes.

## Legal Hold Follow-up — 24 October 2026

All 11 starting legal holds received a further source review. **Three French cases
are now current default-scope exclusions; eight precise holds remain**: seven
Panamanian bodies and FNTA. Customary recognition/binding justice and FNTA Bill
passage are confirmed separately from the missing operative powers/instruments.
[Case findings and exact missing documents](../reports/discovery/2026-10-24-legal-holds-review.md)
· [Prepared document requests](../reports/discovery/2026-10-24-legal-document-requests.md).
No requests have been sent. These eight held bodies remain outside the eligible
service queue; the authority-cleared inventory's next phase is now active above.

## Inventory Completeness

The known institutional identities and scope decisions are now applied in the
[operational register](../data/discovery/institutions.json), with framework/directory
reconciliation for **all 71 baseline country groups**. All **19 original scope
questions are decided: 14 eligible, five outside scope**. The corrected Athos
legislative organ and additional regional treaty/foral bodies have separate
source-backed records. Exclusions and exact legal-instrument holds remain visible.
[Findings and current hold list](../reports/discovery/2026-10-24-inventory-reconciliation.md).

The register reconciles **103 main national chambers**, **144 named regional
chamber crosswalk entries** and **two Landsgemeinde organs** with the historical
1,122-entry regional ledger. Four unicameral chamber labels resolve to existing
US institution identities. A shared-membership formation, chamber, jurisdiction
and broadcaster are not interchangeable counts. The 99-entry consistency review
changes 22 older exclusions: Croatia's 20 counties and Zagreb, plus Budapest.
[Authority consistency](../reports/discovery/2026-10-24-regional-scope-consistency.md).

The confirmed boundary is first-level territorial and autonomous special-status
legislatures; no census of every below-tier Indigenous/tribal/village government
is implied. This completes this recorded reconciliation pass, **not a guarantee
of an exhaustive census or complete current legal consolidation**. Named holds
remain separate from authority-cleared institutions. Preferred institutional names,
current activity and exact service crosswalks belong to the next validation phase.
[National directory provenance](../reports/discovery/2026-10-24-national-chamber-inventory.md)
· [EIU edition and scope](catalogue-scope.md#research-priorities-and-democracy-tiers).

The agreed sequence is inventory reconciliation first, then institution-specific
metadata, official media, programme guides and rights. Linking, embedding,
independent direct playback, rebroadcasting, recording/copying, other audiovisual
reuse and programme-data licensing are distinct claims with dated sources and
conditions. Public stream visibility is not permission for those uses.

The [monthly inventory review](catalogue-maintenance.md#monthly-legislature-inventory-review)
now revisits maintained official evidence and the IPU national directory, retaining
proposed additions, possible removals, other changes and source-access gaps for
human review. These observations do not clear legal holds or certify that the
inventory is exhaustive. The public list changes only after a reviewed inventory
update and regeneration.

## Current Local State — 2026-10-25

These counts describe the working tree. They do not assert that local changes
are committed or deployed. `data/channels.json` is the canonical catalogue.

- **270 sources**: 78 national, 186 regional/territorial and six supranational.
- **163 mapped regional jurisdictions**: 160 outlines and three explicitly
  labelled institution-location markers.
- 257 catalogue records have sourced jurisdiction flags; 13 remain neutral with
  documented design/adoption gaps. This continuation adds seven assets and
  documents the French Community's reuse of its adopted flag.
  [Flag coverage and source reports](../reports/discovery/2026-10-24-catalogue-flag-coverage.json).
- 38 native-player sources, three provider embeds, 220 official link-outs and
  nine research-only records. Strict IPTV exports retain their separate gates.
- 44 records have implemented schedule metadata across 28 recorded metadata URLs
  and 23 collectors; 226 retain planned extraction and official source links.
  The latest local preview has 396 XMLTV programmes across seven channels, with
  New Zealand's current empty calendar confirmed through its public API.
- 194 records remain permission-pending. Selected muted playback does not certify
  audible tracks or source-wide media accessibility.
- 175 formal candidates: 171 promoted, three researching and one rejected.
  The three holds are France Senate, Chile Sala IV and Rivera;
  Skåne remains excluded by the legislative-authority review.
- **157 of the earlier 652-body cohort have exact catalogue matches; 495 do not.** This
  cohort does not include the newly reconciled institutions/chambers. National
  catalogue coverage reaches 58 of the 71 target countries; 13 national gaps remain.

The [dated per-body and candidate register](../reports/discovery/2026-10-24-current-validation-register.json)
reconciles the earlier 652-body cohort and its then-current 150 formal candidates. It preserves historical
checks, source-specific confirmations and unresolved gates. It is not a fresh
website/player inspection of every row or complete service certification.
[Readable findings](../reports/discovery/2026-10-24-current-validation-register.md).

## Continued Individual Follow-up — 23–24 October

Forty-five viewing links have been added since the 198-source local baseline:
New Brunswick committees, Åland plenaries, Montenegro; seventeen further
regional archives; six Colombian assemblies; Castile and León, the Canary
Islands and the U.S. Virgin Islands; Serbia; Glarus and Jura; and now Thurgau,
Zurich and Vaud; Thuringia, Fukui, Fukushima, Iwate, Hsinchu City, Central Kalimantan, Central Java, Yogyakarta province, Free State and Lienchiang. Every addition retains its exact institution, provider
designation, recorded-business scope and source conditions. Historical footage,
same-day separate meetings, session codes without confirmed dates and browser
limitations are not silently promoted to full-current-service validation.

Thurgau has two dated initiative/motion samples in both engines, with its
incomplete opening warning retained. Zurich has two dated chair/proceedings
samples; the initial October crossfade and later WebKit stall remain explicit.
Vaud has morning and afternoon recordings of one date, not two dates.
[Latest publication evidence](../reports/discovery/2026-10-24-three-further-swiss-publication-reviews.json).

Geneva has substantive January/October recordings in Chromium; January also
plays in WebKit, while October samples remain unresolved there. Zug has two
source-player recordings in both engines but apparent duplicate institution
items. St Gallen has one actual speaker clip confirmed in Chromium; its default
zero-length document markers are not failed video. Basel-Stadt and Valais
retain specific session/content gates.
[Individual holding findings](../reports/discovery/2026-10-24-swiss-held-service-dispositions.json).

The nineteen additions since the 224-source UI pass are reconciled across catalogue,
parent-country search, map and planned schedule links at 1280px and 320px in
Chromium/WebKit. The last ten publications reuse individually reviewed 23 October
recordings with 24 October identity reconciliation; no fresh replay of all samples
is asserted. Lienchiang has a separate attributed ODbL island layer rather than
an incorrect mainland outline. No native player, IPTV addition or implemented
XMLTV parser is inferred. [UI evidence](../reports/health/2026-10-24-final-research-ui.json)
· [Nine recording services](../reports/discovery/2026-10-24-nine-reconciled-recording-publication-reviews.json)
· [Lienchiang](../reports/discovery/2026-10-24-lienchiang-publication-review.json).

The 47 previously positive leads now have 30 published services and 17 individual
holds. French Community map extent, insufficient ordinary-business samples,
historical-only footage, exact identity and unclear dates are separate issues.
Kinmen's older title with a newer upload can be a historical re-upload; it is not
an inherent date contradiction. All 16 target-country national gaps also have
current dispositions. Bulgaria's selected archive tabs expose three visible
compatibility errors and one unready player across the two sampled dates/engines;
this does not establish absence of all official broadcasts.
[Positive-lead holds](../reports/discovery/2026-10-24-remaining-positive-current-dispositions.json)
· [National gaps](../reports/discovery/2026-10-24-national-gap-current-dispositions.json).

## Institutional References And Exact Identities

The earlier nineteen scoped references reduced the missing-reference metric to
26. Three further specific government references now leave **23**: Philippines
21, Panama one and Sri Lanka one. The 629 retained references
include government/shared portals, dated documents and news references; they are
not 629 legislature-owned websites or viewing services.

The earlier pass recorded individual dispositions for all 26 starting gaps. Useful official
addresses, statutes, organizational structures and member mentions are recorded
as supporting references, with ownership and currentness still unresolved. The
Davao del Norte government report contains conflicting future dates; the earlier
static Laguna fetch returned a shell, superseded by the rendered checks below;
blocked hosts, DNS/TLS failures and
large-document limits remain explicit. None is a no-broadcast finding.
[Metadata gap findings](../reports/discovery/2026-10-24-remaining-metadata-gap-dispositions.json).

The further route pass confirms government-hosted legislative references for
Capiz, Laguna and Misamis Occidental. Laguna's directory needs rendering and its
selected secretariat panel has no populated contacts. Web-reader success and
Chromium 403 responses for Capiz/Misamis Occidental remain separately recorded.
Siquijor's video site is tourism; external document systems for the two Zamboanga
bodies still need government designation. Zamboanga del Norte's large ordinance
attachment is now text-extracted, with noisy OCR retained; that resolves a document
inspection limit, not the owned-site gap. **No viewing source is added.**
[All 26 new outcomes](../reports/discovery/2026-10-24-institutional-route-resolution-followup.md).

Wikidata requests use the persistent cache and shared increasing cooldown in
`tools/wikidata_research.py`. All 490 first searches and 123 alternate-name
searches completed; no request remains unattempted in those batches. All 395
nonempty first-result name lists were screened. A further 358 named candidates
have type/country and retained primary-route evidence screenings; full primary
ownership/currentness follow-up remains open where the source is sparse,
generic, outdated or inaccessible. All three initial generic Anguilla results identify other countries’ bodies and
are rejected; the later full institution name returns the specific House of Assembly
item Q4763974. Berlin similarly resolves to Abgeordnetenhaus Q640859. Identity
recovery alone does not establish a validated media service. Seventeen Uruguayan
full-name searches retain two known matching items and fifteen empty responses;
empty responses do not prove item or service absence. Detailed ambiguous cases distinguish
territories, elections, historic predecessors, libraries and municipalities
from standing legislatures. Of the 42 nonempty alias result sets, 39 have
compatible claim leads, two have duplicate/scope questions and one identifies
Yogyakarta's city body instead of the province.
[First-result dispositions](../reports/discovery/2026-10-24-first-search-result-dispositions.json)
· [Named claim/primary evidence](../reports/discovery/2026-10-24-named-institution-primary-claim-crosscheck.json)
· [Alias claim dispositions](../reports/discovery/2026-10-24-alias-claim-dispositions.json).

There are 907 retained entity snapshots after the specific-name and sitelink
follow-ups. Retrieval is not exact-identity verification. The 243-source catalogue
at that stage had named-institution and claim-relationship reviews, with
sparse properties and organization/chamber distinctions retained. Japan's
upper-house name follows the primary institution's House of Councillors wording.
The later 13 additions retain their own exact-identity evidence; the three Basque
sitelink matches explicitly retain a fresh Wikidata-claims API limitation.
[Published institution reviews](../reports/discovery/2026-10-24-published-institution-claim-review.json)
· [Cache/backoff workflow](catalogue-maintenance.md#cached-wikidata-research).

Twenty-four Swiss canton-name rows were corrected to specific parliamentary
names using current primary references. Exact parliament items now replace
territory-only search leads in the follow-up evidence; Zug's apparent duplicate
remains unresolved. Access/TLS failures are retained rather than bypassed.
[Primary name corrections](../reports/discovery/2026-10-24-swiss-institution-name-corrections.json).

Full validation remains in progress. Complete current-live, room inventory,
audible tracks, source-wide accessibility and applicable reuse conditions stay
open wherever the per-body record says so. The dated sections below preserve
the earlier passes and their historical counts.

## Remaining Recorded-Media Pass — 2026-10-23

Finished the independent follow-up for47 previously positive leads across12 countries:47 institutional routes,91 distinct recordings decoded in both engines (182 checks), and all91 Chromium captures visually reviewed. Eight existing institutional references corrected to their secure current routes; these do not fill additional missing-URL gaps. [Per-body results](../reports/discovery/2026-10-23-remaining-positive-dispositions.md) · [Structured evidence](../reports/discovery/2026-10-23-remaining-positive-dispositions.json).

Findings retain their actual scope. Brandenburg's institutional introduction, Mecklenburg-Vorpommern's youth debate and Lower Saxony's introduction/anniversary event are not ordinary legislative business. Several Japanese/Taiwanese recordings and Thuringia are separate segments/parts of one meeting, rather than independently dated sittings. American Samoa's selected evidence is one historical Senate hearing, with House/current coverage open. Kinmen's title year conflicts with recent upload timing; Florida's extraordinary upload is605.981seconds, so a requested2400second later sample cannot establish further business. Bolzano's later sample shows a listener rather than a separately identified speech. None is silently promoted to full-service validation.

Fourteen linked legal/copyright pages reviewed, with two further specific German video policies followed. Hesse's two historical uploads displayCCAttribution and link to YouTube's current help; that does not establish a licence for every recording or retroactively settle the2022 licence version. Brandenburg grants conditional reporting/political/educational/noncommercial uses; Lower Saxony's specific PlenarTV policy describes speakers' own-contribution rights. Kinmen generally permits clearly labelled ordinary links while sampled recording descriptions reserve audiovisual reproduction/transmission. Mississippi's terms page is a template; Bolzano's legal page remains aLoading shell; LaRioja's legal notice inspection timed out. These are scoped permission/review gaps, not assumed grants. [Source-condition evidence](../reports/health/2026-10-23-remaining-source-conditions.json).

**What remains:** the47 exact-item reviews were deferred without requests after Wikidata429;13 Colombian services have individual identity/content/currentness gates; seven Korean councils have named access/playback gaps; Tocantins needs a second substantive recording. BanskáBystrica and the separately documented notification/consent-held leads remain held. The652-body register still has45 missing institutional references, and current-live/full-room/audio/accessibility/reuse claims remain explicit where unconfirmed. The recorded-media pass is finished; the full research/validation task is **not finished**. No identity or flag endpoint was used to bypass the Wikidata/Commons rate limits.

## Colombian Departmental Assemblies — 2026-10-23

Reviewed fourteen own institutional/provider routes and twenty-two selected recordings in both engines (44 technical checks); all22 Chromium captures visually reviewed. Decoded video is not automatically legislative business: Boyacá's committee sample remains standby, and San Andrés' second archive remains recess. Quindío's selected archives are historical; La Guajira's sole sample is a2020 closing address. Nariño's later ordinary-business sample is confirmed, while another replay's title conflicts with its on-screen date/session type. [Fourteen precise dispositions](../reports/discovery/2026-10-23-colombia-current-dispositions.json).

Caldas is added as an official institutional viewing link after exact assembly/country identity and selected archives:21October2026 chamber speech, and20October fiscal management/investment presentation slides at a later sample. Its separate upload titled22October shows21October on-screen; that date remains unresolved, rather than a third independently dated sitting. The earlier20October sample shows an institutional video within the sitting, not direct member speech. Its sparse Wikidata item lacks jurisdiction/site claims; the primary assembly identity/provider supplies the scoped crosscheck without inventing claims. [Caldas confirmation and limits](../reports/discovery/2026-10-23-caldas-publication-review.json).

Thirteen other Colombian assemblies remain unpublished with explicit identity/content/currentness gates. Wikidata's public search API returned429 during the San Andrés lookup; identity requests stopped immediately, with no alternate endpoint fetches afterward. Search labels obtained before the limit are candidates, not fully reviewed item claims. Casanare has two candidate items and remains ambiguous. Video reuse, full rooms/live, audible tracks and source-wide accessibility remain unconfirmed. Optional flag assets remain paused after the earlier Commons429. Caldas catalogue/search, map and planned schedule navigation pass at1280px/320px in Chromium/WebKit; `make verify` passes (109 Python tests, one skip, HTML and accessibility).

## Brazilian State Assemblies — 2026-10-23

Nine official recording links added: Mato Grosso do Sul, Paraíba, Goiás, Mato Grosso, Pernambuco, Rondônia, Ceará, Paraná and Rio de Janeiro. Each exact assembly item has Brazil and matching state jurisdiction claims, primary provider designation and two substantive recorded proceedings decoded in Chromium/WebKit. Each distinct recording's Chromium capture was visually reviewed; the new Ceará/Paraíba WebKit captures were also reviewed. Scope is explicit: Rio de Janeiro evidence is public hearings; Ceará's committee date conflicts with upload timing; Paraíba's 2021 committee remains historical while August/October 2026 plenaries are confirmed. [Per-service confirmation and unresolved claims](../reports/discovery/2026-10-23-brazil-nine-publication-review.json).

Paraná's old HTTPS host has a certificate failure. Its current secure institutional domain is independently corroborated by a Casa Civil government directory and the assembly's own FAQ; it designates the same provider and exact selected plenary. Existing HTTP institutional references are corrected to confirmed secure routes, rather than counted as new missing-URL fills. Tocantins remains unpublished: exact identity, provider designation and one ordinary recording are confirmed, but three more titles resolved to short uploads, leaving the second substantive recording unresolved. This is not proof of no service.

All nine use neutral legislature marks while optional flag asset downloads remain paused after Commons429. Video rights remain pending; Alepe's reviewed use/privacy terms supply no blanket audiovisual reuse grant. Current live, complete rooms, audible quality and source-wide accessibility remain open. No strict IPTV or XMLTV parser is added. Catalogue/search, maps and planned schedule links pass at 1280px/320px in Chromium/WebKit; `make verify` passes (109 Python tests, one skip, HTML and accessibility).

## Argentine Provincial/City Recording Follow-up — 2026-10-23

Added eleven exact institutional/chamber services: Buenos Aires Province Deputies, Catamarca Senate, Buenos Aires City Legislature committees, La Rioja, Mendoza Deputies, Río Negro, Salta Deputies, San Juan Deputies, Santa Cruz Deputies/committees, Tierra del Fuego proceedings/hearing and Tucumán. All eleven own sites designate their providers; exact IDs retain Argentina/jurisdiction/chamber distinctions. Twenty-two selected recordings decoded in both engines (44 checks), with every captured frame visually reviewed. Catamarca’s second ordinary-business sample is after its earlier presentation; Santa Cruz’s ordinary sitting is separate from its recess card. Tucumán’s commission report is delivered during a plenary, not a separately validated committee feed. Tierra del Fuego’s ombudsman hearing is separate from its ordinary sitting. [Per-source confirmation and remaining gates](../reports/discovery/2026-10-23-argentina-eleven-publication-review.json).

The eleven entries pass catalogue/search, maps and planned index links at1280px/320px in Chromium/WebKit, including checks that selected polygons are visible after the map transition; the initially observed offscreen snapshot was mid-animation. Four reviewed regional flag assets were downloaded and attributed under their source licences. Downloads stopped immediately on Commons HTTP429 at the fifth asset; seven entries use neutral legislature marks. Their source/licence research is retained independently from the unresolved asset download. [Flag evidence and hold](../reports/discovery/2026-10-23-argentina-flag-source-review.json).

All eleven remain permission-pending official links. No native playback, strict IPTV or XMLTV parser is added. Current live, complete rooms/other chambers, audible quality, source-wide captions/sign variants and audiovisual reuse remain unresolved. Muted video tests cannot resolve La Rioja session12 chat complaints of inaudibility at unspecified points; those comments are not treated as confirmed audio failure. Repository `make verify` passes (109 Python tests, one skip, HTML and accessibility).

## Korean Service Dispositions — 2026-10-23

All sixteen current regional councils have exact institution-item links located and individual follow-up outcomes recorded; the integrated successor’s sparse item is explicitly distinguished from richer identity claims. Nine now have published official viewing services. Seven remain unresolved: Chungcheongbuk (502/timeout), Daejeon (native media fails to decode; direct MP4 HEAD403), Gangwon (full-broadcast access and sitting confirmation), Gyeonggi (dated native viewers load without decoded video), Jeju (firewall block despiteHTTP200), Seoul (one Chromium ordinance-committee recording confirmed; other samples/WebKit unresolved), and Ulsan (root access/provider validation). None is a no-stream finding or full service certification. [Per-council confirmed scope and remaining gates](../reports/discovery/2026-10-23-korean-current-dispositions.json).

Sejong’s Education/Safety and Operations committees and Gyeongsangnam’s two plenaries are now added after later business samples in both engines. Their earlier standby/recess observations remain non-confirmations. Their catalogue, map, regional flags, South Korea search and planned indexes pass at1280px and320px. No new native player, IPTV stream or XMLTV parser is added. [Committee/plenary publication review](../reports/discovery/2026-10-23-sejong-gyeongsangnam-publication-review.json).

## Jeonnam–Gwangju Successor Council — 2026-10-23

The current integrated council is added after its own provider designation and selected plenary review-report and Administration/Fire Committee recordings passed decoded playback and visual review in Chromium/WebKit. Exact Korean-label item Q140198355 is identified; it has no type/country/jurisdiction/website claims, so current institutional identity and the 2026 succession are corroborated independently by the council website and enacted special-city framework. Gwangju and Jeollanam retain predecessor status, with no duplicate current entries. The map dissolves their former Natural Earth outlines into one navigation feature. A current successor flag is not verified; use the neutral legislature mark. Full rooms/live/accessibility and reuse remain open. [Confirmation and limits](../reports/discovery/2026-10-23-korean-merged-publication-review.json).

## Korean Recorded Proceedings Follow-up — 2026-10-23

Added Daegu, Gyeongsangbuk-do, Incheon, Busan, Chungcheongnam-do and Jeonbuk State council viewing links after exact institution IDs, provider designation from each council website and two distinct plenary recordings per council confirmed in Chromium and WebKit. Selected frames show the presiding chair or a member speaking and an interpreter. This supports recorded proceedings only; current live, every committee, complete captions and audio tracks remain unresolved. Individual KOGL work conditions do not establish a blanket session-video licence; separate current session copyright policies for Incheon, Chungcheongnam-do and Jeonbuk were not located. All six remain permission-pending official link-outs.

Busan’s second sitting was confirmed at a later point after a long standby section. Chungcheongnam-do’s first WebKit seek stalled and its normal retry passed; both outcomes remain in reports. Jeonbuk’s own council-status page explicitly describes its legislative and ordinance-enactment role. No source is added to the IPTV playlist or native player.

Daegu and Gyeongsangbuk use attributed county aggregation with Gunwi transferred to Daegu under Act 19155 (effective 1 July 2023). The former generalized province outlines put Gunwi in the wrong region. County membership is checked against council district lists: Daegu nine, Gyeongsangbuk 22. Source-year and feature-count limitations remain explicit; these are navigation outlines rather than cadastral surveys. Incheon uses the existing Natural Earth source. Catalogue, flags, South Korea search, map and planned event navigation are reconciled.

- [Three-council confirmation and limits](../reports/discovery/2026-10-23-korean-three-publication-review.json)
- [Busan, Chungcheongnam-do and Jeonbuk confirmation](../reports/discovery/2026-10-23-korean-second-three-publication-review.json)
- [Gunwi boundary reconstruction and source attribution](../reports/discovery/2026-10-23-gunwi-boundary-reconstruction.json)

## Continued Checks And Scoped Validation — 2026-10-23

Added Łódź and Silesian regional assembly recording archives as official link-outs. Polish-pass total was **168 sources / 70 mapped regional jurisdictions**. Łódź has three distinct ordinary sittings confirmed in Chromium/WebKit. Silesia has two dated chamber recordings confirmed in WebKit; its native HLS player did not decode in Chromium. Initial introduction/recess/buffering observations are retained separately from successful later samples.

Both additions are reconciled across catalogue, Poland search, flags, regional boundaries and planned recording-index links. Their browser UI flows pass at 1280px and 320px in Chromium/WebKit. Polish caption-language validation is supported; observed captions/interpreters are marked source-dependent rather than complete coverage. Neither service adds stable live HLS, IPTV eligibility or an XMLTV parser.

Five more scoped metadata references were identified (Southeast Sulawesi, Lanao del Sur, Samar, Leyte and Misamis Oriental): **45 institutional URL gaps remain**, with **607 scoped references** in the 652-body register. A government office directory, data collection or dated charter retains that scope; Leyte’s indexed charter currently returns403. The provincial-root pass attempted32 discovery URLs across30 bodies; neither executive roots nor government-looking demo sites were automatically accepted as legislatures.

Current matched coverage is **100 eligible bodies; 552 without a published service**. The full task remains unfinished: positive leads, room/live checks and unresolved metadata are still research work. Banská Bystrica/TV ESO has a newly identified external publication hold: its terms section2.4 require consent for links to parts of the portal. No request was sent and no alternative video URL was substituted to evade it.

- [Łódź confirmation and limits](../reports/discovery/2026-10-23-lodz-publication-review.json)
- [Silesia confirmation and browser limitation](../reports/discovery/2026-10-23-silesia-publication-review.json)
- [Banská Bystrica publication hold](../reports/discovery/2026-10-23-bbsk-publication-hold.json)
- [Current per-body evidence and remaining gates](../reports/discovery/2026-10-23-comprehensive-followup.json)

### What each result means

A **check** is an observation, such as a successful page load or advancing decoded frames. **Scoped validation** combines primary identity/provenance and relevant checks to support a named claim, such as recorded proceedings on a particular date. Current live, every room, language/audio tracks, source-wide accessibility and media reuse require their own evidence. An attempted check with no confirmation stays unresolved; it is not a pass or proof of no service. A publication hold identifies a specific condition preventing publication, rather than merely unfinished research.

The evidence register does not label all652 bodies fully validated. Already-confirmed publication identity/recordings are retained, so future work can address the remaining claims without repeatedly restarting them.

## Earlier Comprehensive Follow-up — 2026-10-23

The [652-body evidence register](../reports/discovery/2026-10-23-comprehensive-followup.json) reconciles every eligible record. This completes a further screening and selected-recording review pass; **it does not complete all metadata, current-live, room, rights or accessibility certification**. Remaining archive navigation is recorded as research work, not as an external outage or proof of no streams.

- Identified 28 additional scoped institutional routes: **50 URL gaps remain** (Philippines 33, Suriname 10, Panama 4, Indonesia 2, Sri Lanka 1). A government directory, legal portal or charter profile retains that scope.
- Corrected 26 existing routes to exact legislatures or legislative sections, including 15 Korean executive-portal substitutions and 11 Polish/Slovak/Sikkim shared-portal routes.
- Rechecked 574 accepted starting institutional routes; reviewed 215 provider indexes, 250 initial recording samples, 205 selected native pages and 154 archive follow-ups. All 240 captured initial provider samples were visually reviewed; 40 later checks followed opening/recess material. Further Korean and Polish checks are retained separately.
- Added **Chubut** after an independent current provincial-government designation, exact legislature identity, two ordinary sittings and a committee sample checked in Chromium/WebKit. Its earlier institutional host remains held; the independently designated provider is the viewing destination.
- Current catalogue coverage: **68 eligible bodies covered; 584 without a matched published service**. That 584 includes positive leads still awaiting identity, source-condition or publication work; it is not 584 bodies without broadcasts.
- False positives include executive briefings, news/tutorial clips, youth events, opening/recess loops, a sports archive and a Formosa constituent convention. Full-session archive leads include Łódź, designated Banska Bystrica/TV ESO and Lower Silesia WMV; their remaining gates stay explicit.

Chubut’s flag, Argentina search, regional map and planned recording-index links pass at 1280 px and 320 px in Chromium/WebKit. `make verify` passes, including 109 Python tests (one skip), HTML and accessibility. These results describe local work; no deployment is asserted.

## Earlier Provincial Follow-up — 2026-10-23

Added Arauca, Caquetá, Risaralda and North Kalimantan as official viewing links after exact institutional/provider checks and distinct proceedings tests in Chromium and WebKit. Catalogue, regional flags, parent-country search, map boundaries and planned recording indexes are reconciled.

Resolved 40 further institutional route gaps: **78 remain**, down from the original 175 after both metadata follow-ups. Contact directories, sparse profiles and access-limited routes retain their explicit scope. Grouped searches are not complete individual reviews. Current eligible queue: **67 bodies covered; 585 without a matched service**.

[Decisions, source conditions, remaining records and verification](../reports/discovery/2026-10-23-completion-review.md).

## Earlier Metadata Follow-up And Corrientes — 2026-10-23

Earlier-pass snapshot: resolved 57 of the 175 missing institutional URLs; 118 remained. Routes retain
explicit scope for one chamber, council secretariat, legal archive or designated
legislative news collection. Corroborated ten Philippine board identifiers against
primary pages; 75 discovered items are not automatically treated as verified.

Added separate Corrientes Deputies webcasts and historical Senate recordings as
official link-outs, with exact chamber IDs, four visually reviewed recordings,
decoded playback in Chromium/WebKit, regional flag, map and Argentina search.
Senate publication dates do not imply newly reconciled event dates. Live,
committee, audio, full language and accessibility checks remain open.
Chubut’s directory-listed host shows unrelated content and remains held.

That pass ended with **63 bodies covered; 589 without a matched service**.
[Decisions, evidence, remaining targets and checks](../reports/discovery/2026-10-23-metadata-followup.md).

## Eligible Metadata And Stream Evidence Pass — 2026-10-23

Earlier-pass snapshot, superseded by the follow-up above where counts differ.

All **652 eligible regional/territorial bodies** received a per-body metadata,
route and gap record: 2,185 recorded URLs checked by HTTP and one selected public
Chromium route attempted per body, including bounded retries for two stalled pages.
This is a complete initial screening pass, not full metadata/playback certification.

- Filled 22 institutional URL gaps after individual primary-page review; 175 remain.
- Flagged four municipal/regency false matches. A national visitor hearing is
  not the regional legislature’s own service.
- Verified two officially designated Corrientes lower-house recordings in
  Chromium and WebKit; identity/publication metadata, Senate/committees and
  current-live checks remain. Jambi’s linked short inauguration news clip is
  not a full proceedings service.
- Existing coverage remains 62 bodies / 81 source records; 590 bodies still lack
  matched catalogue coverage. No new catalogue entry was promoted by this pass.
- Every body retains explicit tasks for unresolved identity, languages, provider
  provenance, proceedings, rooms, schedules, publication conditions and accessibility.

[All body records and evidence](../reports/discovery/2026-10-23-eligible-metadata-stream-audit.md).

## Remaining Validation Queue — 2026-10-23

The discovery sweep is not exhausted-source coverage. All 71 national audit
countries received an initial search, but 53 currently have a national
catalogue entry; 18 do not (two Tier 1, 16 Tier 2). Cook Islands and El Salvador are
additional national catalogue jurisdictions outside that 71-country comparison.
These are catalogue gaps, not claims that every country has a usable broadcast.

- Prioritize the two Tier 1 gaps: Iceland (formal candidate; player access
  challenge) and Uruguay (official House/Senate provider provenance and playback).
- National gaps still include Malta, Latvia, Belgium, Poland, Cyprus, South Africa,
  Trinidad and Tobago, Montenegro, Philippines, Hungary, Bulgaria, Serbia,
  Albania, Singapore, Lesotho and Moldova. Specific access/provenance/media
  gates are retained in the full-queue report.
- Additional chambers and committees remain in already-covered countries;
  coverage of one service is not complete national broadcast coverage.
- All 392 former generic authority reviews now have sourced dispositions:
  200 eligible, 180 excluded, ten specific evidence holds and two superseded
  institutions. The Korean merger adds one eligible successor record.
- The complete regional inventory now contains **652 eligible legislatures**
  (100 with matched catalogue coverage, 552 awaiting a service), **458 exclusions**,
  **ten specific authority holds** and **two historical predecessors**.
  The ten holds still need their named legal instruments or operative grants;
  they are not authority-cleared publication candidates.
- Aruba and Curaçao have resolved authority but blocked Royalcast playback;
  nine Dutch services, Bangsamoro and Vojvodina retain specific publication holds.
- The access pass checked 931 lead families; regional player screening finished
  318 routes. These are screening counts, not usable-stream totals.

See the [full-queue decisions](../reports/discovery/2026-10-23-full-queue-decisions.md)
and [legislative priorities and exclusions](../reports/discovery/2026-10-23-legislative-priority.md).

The four formal researching candidates are only a reviewed subset of this
larger discovery queue. The 1,122 regional/territorial rows include historical
predecessors, existing coverage, eligible institutions, specific evidence holds
and out-of-scope bodies. They are neither unpublished-stream nor approved-legislature
counts. Córdoba in Colombia no longer inherits Argentina Córdoba's viewing link;
coverage requires institutional and country context.
The validated additions remain local until committed and deployed.

## Wider Country And Territory Audit

The national ledger records an initial official-source discovery pass for all
71 maintained Tier 1/Tier 2 countries. The separate regional ledger contains
1,121 original discovery rows in 58 country audit groups, plus the newly identified
Jeonnam–Gwangju successor council. The two former councils remain historical records.
There are also 13 country scope dispositions where reviewed evidence did not
establish a core regional legislature. Every inventoried body now has an authority
disposition, but ten specific legal questions, service validation and wider
special-status inventory completeness remain open.

The agreed scope is substantive legislative authority. Ordinary councils and
planning/service bodies are outside default catalogue scope; borderline
regional assemblies need institution-specific authority evidence. Country audit
groupings are navigation associations, not sovereignty assertions.

The first eight official-link additions were Japan's two chamber services,
Austria, Mauritius, Italy's lower house, Nagasaki committees, Córdoba's
provincial Legislature and Santa Catarina TV Alesc. Five more clear
parliamentary services followed: Jersey States Assembly, Tynwald (audio and
committee video), French Polynesia Assembly, New Caledonia Congress and
Sint Maarten Parliament. These thirteen additions did not add direct HLS,
provider embeds or implemented XMLTV parsers.

| Evidence | Purpose |
| --- | --- |
| [Full authority-classification pass](../reports/discovery/2026-10-23-authority-completion.md) | All 392 generic cases assessed; ten named evidence holds remain; Korean succession and Córdoba identity corrected |
| [Second authority pass](../reports/discovery/2026-10-23-authority-second-pass.md) | Remaining 85 core cases resolved; 16 additional exclusions |
| [Second viewing-service pass](../reports/discovery/2026-10-23-validation-second-pass.md) | Neuquén, Sicily and West Virginia; Rivera identity and Lombardy media holds |
| [Full-queue decisions](../reports/discovery/2026-10-23-full-queue-decisions.md) | 27 additional official viewing links, access/player passes and retained holds |
| [Legislative priorities and exclusions](../reports/discovery/2026-10-23-legislative-priority.md) | 652 eligible bodies; 458 exclusions; ten specific holds; two historical predecessors |
| [Expansion summary](../reports/discovery/2026-10-22-expansion-summary.md) | Additions, validation and remaining work |
| [National ledger](../reports/discovery/2026-10-22-country-research.md) | Country-by-country initial searches |
| [Regional/territorial ledger](../reports/discovery/2026-10-22-subnational-research.md) | Inventories, eligibility and unresolved leads |
| [First promotion decisions](../reports/discovery/2026-10-22-expansion-decisions.json) | Eight official-link decisions and held candidates |
| [Territorial decisions](../reports/discovery/2026-10-22-territorial-decisions.json) | Five additions and seven further service leads |
| [Territorial page checks](../reports/health/2026-10-22-territorial-webcasts.json) | Official-page and authority evidence; not active-media validation |
| [Nagasaki committee mapping](../reports/discovery/2026-10-22-nagasaki-committee-map.json) | Current and historical committee channels |
| [Held candidates and authority follow-up](../reports/discovery/2026-10-22-authority-followup.md) | Four candidate rechecks; Skåne excluded, Bern eligible, Nagasaki and Dutch provincial authority questions retained |
| [Bern and regional authority resolution](../reports/discovery/2026-10-22-bern-and-regional-authority.md) | Bern archive playback verified; Nagasaki and twelve Dutch provincial councils confirmed eligible |
| [23 October territorial validation](../reports/discovery/2026-10-23-territorial-validation.md) | Cook Islands historical national archive and Guernsey recordings added; Bangsamoro terms and geography narrowed; Vojvodina connection failure checked in both engines |
| [Further territorial validation](../reports/discovery/2026-10-22-territorial-continuation.md) | Cayman and Turks and Caicos added; four held leads investigated further, Cook Islands authority resolved |
| [Territorial follow-up](../reports/discovery/2026-10-22-territorial-followup-decisions.md) | Seven retained leads revisited; Guam, Puerto Rico Senate and Gibraltar archive added; four remain held |
| [Dutch province decisions](../reports/discovery/2026-10-22-dutch-province-decisions.md) | All twelve checked; three official viewing additions, nine held with explicit blockers |
| [Bern promotion](../reports/discovery/2026-10-22-bern-promotion.json) | Cantonal-parliament identity Q664547; official archive, Switzerland search, flag and current swisstopo boundary |

The follow-up closes Skåne's current publication investigation on scope grounds.
The later resolution validates a dated Bern Online-Tagblatt recording through
advancing playback and decoded frames, with a visible transcript. Its on-air
live route remains unvalidated; the next ordinary session starts 23 November.
Nagasaki and the twelve Dutch provincial councils now pass the authority gate:
their autonomous binding ordinances, budget and scrutiny powers meet the scope
rule. Nagasaki's existing links remain published. A twelve-province broadcast pass adds Drenthe, Limburg and Noord-Brabant after
dated recording playback checks. Nine other services remain held because their
public players could not be validated from this environment; accessible document
portals did not establish working alternative video. See the [province decisions](../reports/discovery/2026-10-22-dutch-province-decisions.md).
Bern's identity and publication surfaces are now reconciled: its official archive
is a catalogue link-out, with Switzerland search association, localized names,
cantonal flag and the 2026 canton boundary. Its official session calendar appears
among planned calendar sources; it has no implemented XMLTV parser or IPTV feed.
The later territorial pass rechecks all seven retained leads. Guam, Puerto Rico
Senate and Gibraltar archive are now published locally. Cayman Islands and
Turks and Caicos viewing services were added next, with
plenary/committee recording checks and a provider-live/DVR sample. Cook Islands
authority is now resolved. Its officially linked September 2020 YouTube archive
is now published with an explicit historical label; current live playback remains
unverified. It is national coverage for a self-governing state in free association,
with New Zealand as a search association. Guernsey’s official meeting index is also
added after two 21 October recordings played. Its map outline excludes the
separate Sark and Alderney legislative jurisdictions.
Bermuda’s initially failing Chromium samples were retested in WebKit: House and
Senate audio both advance. Its audio archive is now published locally with a
Chromium CORS limitation and restrictions on reproduction beyond personal use.
Bangsamoro’s signed election law clarifies holdover and 30 October assumption,
but current geometry remains unresolved. Its detailed terms require notification
for a homepage link and prior permission for internal links; no outreach has been
authorized or sent, and the generic public-domain footer is not treated as an
unrestricted media licence. Vojvodina has
legislative authority and an identified sitting broadcaster (RTV1), but no
validated proceedings playback; RTV live and archive pages failed to connect
in Chromium and WebKit. Their specific next actions
are retained in the follow-up report and regional ledger.

Use [PLANS.md](../PLANS.md) for next actions, [NOTES.md](../NOTES.md) for the
dated working log, and [CHANGELOG.md](../CHANGELOG.md) for project changes.
The log and reports retain historical counts and failures; they are not live
availability or permission guarantees.

## Earlier Retained Research

The following material records earlier review stages. Current totals and the
wider follow-up above supersede intermediate coverage counts.

Earlier repository-wide research summaries include:

- `reports/channel-information-audit-2026-08-24.md`
- `reports/epg-discovery-2026-08-24.md`
- `reports/us-federal-state-candidates-2026-08-24.md`

The initial October stream and official-source review is the
[October 22 in-depth audit](../reports/discovery/2026-10-22-in-depth-audit.md).

The earlier targeted scheduled-audit follow-up is recorded in
[October candidate triage](../reports/discovery/2026-10-01-candidate-triage.md)
and the [CodeQL review](../reports/codeql-review-2026-10-01.md).

Earlier retained health and discovery evidence includes:

- `reports/health/2026-08-16-subnational-promotion-static.json`
- `reports/health/2026-08-16-subnational-promotion-deep-browser.json`
- `reports/health/2026-08-16-subnational-promotion-seed.json`
- `reports/health/2026-08-15-catalogue-health.json`
- `reports/health/2026-08-15-review-health.json`
- `reports/health/2026-08-14-catalogue-health.json`
- `reports/health/2026-08-14-tier1-democracy-hls.json`
- `reports/health/2026-08-14-tier2-democracy-hls.json`
- `reports/health/2026-08-14-tier1-tier2-deep-browser-validation.json`
- `reports/health/2026-08-14-supranational-static.json`
- `reports/health/2026-08-14-supranational-deep-browser-validation.json`
- `reports/health/2026-08-14-non-us-subnational-static.json`
- `reports/health/2026-08-14-non-us-subnational-deep-browser-validation.json`
- `reports/health/2026-07-29-tier1-democracy-hls.json`
- `reports/health/2026-07-29-tier2-democracy-hls.json`
- `reports/health/2026-07-29-tier3-democracy-hls.json`
- `reports/health/2026-07-29-tier1-tier2-deep-browser-validation.json`

The August 14 national refresh added Germany's Bundestag channel 1 as a validated but
permission-pending national HLS source, reconfirmed several existing national
sources, and downgraded endpoints that did not validate cleanly.

The supranational pass added official-page entries for European Parliament
Multimedia Centre, Council of the European Union Live, EU Audiovisual Service /
EBS, United Nations Web TV, Council of Europe / PACE Live, and OSCE Live. These
are link-out/schedule targets; no stable raw HLS/DASH manifest was validated
for them in the static or browser pass.

The non-US sub-national work records Nunavut and Jalisco as validated,
permission-pending direct HLS sources. Scottish Parliament TV, Senedd TV, and
Northern Ireland Assembly TV are documented as official-page and schedule
entries with source-specific rights guidance. The 2026-08-16 promotion pass
added 18 more official-player and schedule records covering Canadian
provinces and territories, Australian states, German Landtage, and Spanish
autonomous parliaments. These remain link-out sources unless a stable direct
feed and suitable playback posture are both documented. Colima remains
excluded because the validated regional broadcaster has not been established
as a parliamentary channel.
