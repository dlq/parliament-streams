# Map data

Country boundaries in `countries-110m.geojson` are derived from Natural Earth's
1:110m Admin 0 Countries dataset and remain the initial world overview. At
regional zoom, the map loads the relevant detailed national context from
`countries/`, derived from Natural Earth Admin 0 Countries v5.1.1 at 1:10m,
except for the Korean, Swiss, Indonesian and Manx source overrides documented below.
The documented subdivision boundaries in
`documented-admin1.geojson` are extracted from Natural Earth's 1:10m Admin 1
States and Provinces dataset. Natural Earth data is in the public domain.
Current exceptions include official Swiss cantonal geometry, official Finnish geometry for Åland, the OCHA/HDX source for mapped Indonesian provinces, and the SGIS-derived source for all nine mapped Korean regions and their national context. The dated notes below retain earlier provenance; the 29 October correction and Korean reconciliation sections supersede their geometry choices where named.

- Source: https://www.naturalearthdata.com/downloads/110m-cultural-vectors/
- Admin 1 source: https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-1-states-provinces/
- Terms: https://www.naturalearthdata.com/about/terms-of-use/

The map is a catalogue-navigation aid, not an authoritative statement about
political boundaries or territorial status.

The 22 October 2026 additions use the same public-domain Admin 1 source:
Nagasaki (JP-42), Córdoba **Argentina** (AR-X), Santa Catarina **Brazil**
(BR-SC), Jersey, Isle of Man, Sint Maarten, New Caledonia and French Polynesia.
The latter two retain their constituent Admin 1 polygon parts in a combined
feature. Small Jersey, Isle of Man and Sint Maarten outlines also
supplement the overview geometry, whose coarser source omits them. Map grouping
does not turn Crown Dependencies into UK subdivisions or Sint Maarten into a
province of the Netherlands.

Mauritius also supplements the overview with its Admin 1 outline components,
because the 1:110m overview omits that documented national jurisdiction. This
uses the source's Mauritius components without importing separately attributed
Chagos/BIOT geometry or deciding the territorial-status question.

## Bern canton — ©swisstopo

Bern (CH-BE) uses the Federal Office of Topography swisstopo's
[swissBOUNDARIES3D cantonal boundaries](https://www.swisstopo.admin.ch/en/landscape-model-swissboundaries3d),
data status 1 January 2026. This accounts for Moutier's transfer to Jura and
avoids using the older Natural Earth canton outline. The layer is
`ch.swisstopo.swissboundaries3d-kanton-flaeche.fill`, feature 2, retrieved via
the public geo.admin.ch Find API in EPSG:4326, with coordinates rounded to six
decimals. The boundary is bundled locally, without a runtime API dependency.

Source: **©swisstopo**. The [OGD terms](https://www.swisstopo.admin.ch/en/terms-of-use-free-geodata-and-geoservices)
permit use, processing and redistribution with source attribution, also shown
in the map footer. Retrieval metadata is retained in
`reports/discovery/2026-10-22-bern-promotion.json`.

The Dutch provincial additions are Drenthe (NL-DR), Limburg (NL-LI, Netherlands,
not Belgium), and Noord-Brabant (NL-NB), from the same public-domain Natural
Earth Admin 1 dataset. Coordinates are rounded to six decimals.

Guam, Puerto Rico and Gibraltar also use public-domain Natural Earth Admin 1
outlines (GUM, PRI and GIB source groups), rounded to six decimals. Guam and
Gibraltar supplement the coarser overview, which omits them. Their separate
GU/PR/GI map parents and US/GB search associations are navigation choices, not
changes to territorial or constitutional status.

Cayman Islands and Turks and Caicos Islands use the Natural Earth Admin 1 CYM
and TCA groups, respectively. All TCA island components are combined into one
territorial outline. They also supplement the coarse overview where absent.
Separate KY/TC map parents and UK search associations preserve their territorial
identity; coordinates are rounded to six decimals.

Bermuda combines all eleven Natural Earth Admin 1 BMU components, with its
separate BM map parent and UK search association. It supplements the overview
where absent; coordinates are rounded to six decimals.

Cook Islands (COK) and Guernsey (GGY) overview geometry uses public-domain
Natural Earth Admin 1, rounded to six decimals. Cook Islands combines all 11
source features as national CK coverage, reflecting its self-governing status in
free association with New Zealand; NZ is only a search association. The coarse
GGY aggregate is misleadingly labelled Sark in the source: its three polygon
components are Guernsey, Sark and Alderney. GG retains that territorial overview;
the documented Guernsey regional outline selects only the western main-island
component (longitude west of -2.5), excluding Sark and Alderney. Small outlying
islets are below this generalised geometry's resolution. This viewing record
does not claim their separate legislatures, broadcasts or territorial authority.

Full-queue additions (23 October 2026) use public-domain Natural Earth Admin 1
outlines, rounded to six decimals: Tyrol AT-7, Appenzell Ausserrhoden CH-AR,
Brussels BE-BRU and the five Belgian provinces whose source region is Walloon.
The Wallonia aggregate includes the German-speaking area as part of the regional
territory; it is not a map of the French Community. VGB and MSR component groups
provide British Virgin Islands and Montserrat regional/overview outlines. Their
VG/MS map parents and separate GB search associations preserve territorial status.
CPV components supplement the coarse overview for Cabo Verde's national source.
These additions do not change the previously corrected current Bern boundary.

The later 23 October follow-up adds public-domain Natural Earth Admin1 geometry
for Neuquén (AR-Q) and West Virginia (US-WV). Sicily aggregates all nine Italian
province features carrying region code IT-82 into one regional MultiPolygon;
provincial components are not presented as separate catalogue legislatures.
Coordinates are rounded to six decimal places.

The Corrientes follow-up adds the public-domain Natural Earth Admin1 province
feature AR-W, checked by its Corrientes name. This is the Argentine provincial
legislature’s jurisdiction, not a municipality. Coordinates rounded to six decimals.

The October 23 completion follow-up adds Natural Earth public-domain Admin1 features
CO-ARA (Arauca), CO-CAQ (Caquetá), and CO-RIS (Risaralda). Polygon features are
normalized to MultiPolygon and coordinates rounded to six decimals.

North Kalimantan uses the 2019-represented Kalimantan Utara feature
`30024224B24146714486683` from [geoBoundaries gbHumanitarian IDN ADM1](https://www.geoboundaries.org/api/current/gbHumanitarian/IDN/ADM1/),
[OCHA ROAP / HDX administrative boundaries](https://data.humdata.org/dataset/cod-ab-idn),
under [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/).
The source simplified geometry is rounded to six decimals; its historical data
vintage is retained here rather than claiming a newly surveyed 2026 boundary.
Natural Earth’s older combined East Kalimantan feature was not used for this province.

Chubut (AR-U), added 23 October 2026, uses the public-domain Natural Earth Admin1 feature. Polygon normalized to MultiPolygon and coordinates rounded to six decimals.

Łódź Voivodeship, added 23 October 2026, uses the public-domain Natural Earth Admin1 feature labelled PL-LD (current ISO PL-10). Polygon normalized to MultiPolygon and coordinates rounded to six decimals.

Silesian Voivodeship, added 23 October 2026, uses public-domain Natural Earth Admin1 feature PL-SL (current ISO PL-24). Geometry normalized to MultiPolygon and coordinates rounded to six decimals.

## Daegu and Gyeongsangbuk — geoBoundaries, CC BY 3.0

The 23 October 2026 additions aggregate [geoBoundaries KOR ADM2](https://github.com/wmgeolab/geoBoundaries/blob/9469f09/releaseData/gbOpen/KOR/ADM2/geoBoundaries-KOR-ADM2.geojson), ID KOR-ADM2-91817680, source year 2020, attributed to geoBoundaries and citypopulation.de under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). County membership is checked against the councils' district lists. Whole Gunwi county is assigned to Daegu under [Act 19155](https://www.law.go.kr/LSW/lsRvsDocListP.do?chrClsCd=010202&lsId=014378&lsRvsGubun=all), effective 1 July 2023: Daegu has nine districts/counties, Gyeongsangbuk 22. Changes: aggregate polygons, update Gunwi membership, normalize winding and round coordinates to six decimals. This reconstruction is a navigation outline, not a new cadastral survey. Source count discrepancy (228 downloaded features versus 229 advertised) and generalized-boundary limitations are retained in the reconstruction report. Incheon uses public-domain Natural Earth KR-28, normalized and rounded without a legislative-boundary reconstruction claim.

Busan, Chungcheongnam-do and Jeonbuk State, added 23 October 2026, use public-domain Natural Earth Admin1 KR-26, KR-44 and KR-45 respectively. Normalize to MultiPolygon and round coordinates to six decimals. Current province naming does not imply a new cadastral survey.

Jeonnam–Gwangju Integrated Special City, added 23 October 2026, dissolves public-domain Natural Earth KR-29 and KR-46 into a single successor navigation feature under the enacted 2026 special-city framework. Coordinates rounded to six decimals and spherical winding checked. Older geometry is not represented as a new cadastral survey. No predecessor regional flag is substituted for the successor: it uses the standard legislature mark pending a verified current flag.

Gyeongsangnam-do and Sejong, added 23 October 2026, use public-domain Natural Earth Admin1 KR-48 and KR-50. Normalize to MultiPolygon and round coordinates to six decimals. Generalized navigation outlines do not claim current cadastral survey accuracy.

The eleven Argentine additions of23October2026 use public-domain Natural Earth Admin1 AR-B, AR-K, AR-C, AR-F, AR-M, AR-R, AR-A, AR-J, AR-Z, AR-V, AR-T. Buenos Aires Province and Buenos Aires City retain separate outlines and legislature/chamber identities. Normalize to MultiPolygon, round to six decimals and check spherical winding/representative points. Tierra del Fuego retains the source administered island outline without importing additional claimed-area geometry.

The nine Brazilian state assembly additions of 23 October 2026 use public-domain Natural Earth Admin1 BR-MS, BR-PB, BR-GO, BR-MT, BR-PE, BR-RO, BR-CE, BR-PR, BR-RJ. Normalize to MultiPolygon, round to six decimals, and verify spherical winding and representative-point containment.

Caldas department (CO-CAL), added23October2026, uses public-domain Natural Earth Admin1 geometry, normalized to MultiPolygon and rounded to six decimals. This is a navigation outline.

New Brunswick (CA-NB) and Åland (the Aland municipal feature collection), added 23 October 2026, use public-domain Natural Earth Admin1 geometry, normalized to MultiPolygon and rounded to six decimals. These are navigation outlines; Åland retains its autonomous Finnish relationship.

Seventeen regional recording services added 23 October 2026 use public-domain Natural Earth Admin1 outlines (DE-HE, DE-SN, ID-AC, JP-28, JP-36, ZA-NC, ZA-WC, ES-S, ES-LO, TW-PEN, TW-TNN, US-DC, US-KS, US-MS, US-WY, UY-CA, UY-MO). These are navigation outlines, not cadastral boundaries. Coordinates rounded to six decimals; spherical winding checked. La Rioja, Spain is distinct from La Rioja, Argentina.

Six Colombian departmental recording services added 23 October 2026 use public-domain Natural Earth Admin1 outlines (CO-BOL, CO-CES, CO-GUV, CO-MAG, CO-QUI, CO-TOL). These are navigation outlines, not cadastral boundaries. Coordinates rounded to six decimals; spherical winding checked. The Magdalena Bicentennial commission subject is not the separate Bolívar assembly.

Three regional recording services added 23 October 2026 use public-domain Natural Earth Admin1 outlines (ES-AV, ES-BU, ES-LE, ES-P, ES-SA, ES-SG, ES-SO, ES-VA, ES-ZA, ES-GC, ES-TF, VI-X01~, VI-X03~, VI-X02~). These are navigation outlines, not cadastral boundaries. Coordinates rounded to six decimals; spherical winding checked. Castile and León combines nine provincial outlines; Canary Islands combines its two provinces; US Virgin Islands combines three island districts.

Glarus and Jura parliamentary recording services added 23 October 2026 use public-domain Natural Earth Admin1 outlines (CH-GL, CH-JU). These are navigation outlines, not cadastral boundaries. Coordinates rounded to six decimals; spherical winding checked.

The union of Natural Earth US Virgin Islands district outlines is also used as the VI world-map context feature. The US relationship is a separate catalogue-search association, following the existing treatment of territories. This does not assert independent sovereignty or cadastral precision.

Thurgau, Zurich and Vaud recording services added24October2026 use public-domain Natural Earth Admin1 outlines CH-TG, CH-ZH and CH-VD, respectively. These are navigation outlines, not cadastral surveys; spherical winding checked separately.

Nine scoped recording services reconciled24October2026 use public-domain Natural Earth Admin1 navigation outlines: DE-TH, JP-18, JP-07, JP-03, TW-HSZ, ID-KT, ID-JT, ID-YO, ZA-FS. The Yogyakarta feature is the province, not the city; Hsinchu City is distinct from Hsinchu County. These generalized outlines are not cadastral surveys; spherical winding checked separately.

## Lienchiang / Matsu — separate ODbL dataset

The [Lienchiang navigation outline](lienchiang-odbl.geojson) is a derivative of
[geoBoundaries TWN ADM1](https://www.geoboundaries.org/api/current/gbOpen/TWN/ADM1/),
boundary ID TWN-ADM1-90331920, source year2017, attributed to geoBoundaries,
Wambacher and ©OpenStreetMap contributors. Source
[feature TW-LIE / Matsu Islands](https://github.com/wmgeolab/geoBoundaries/blob/9469f09/releaseData/gbOpen/TWN/ADM1/geoBoundaries-TWN-ADM1_simplified.geojson),
shape ID90331920B68512430020187, contains six island polygons.

The extracted dataset remains available under
[Open Database License1.0](https://opendatacommons.org/licenses/odbl/1-0/).
Changes: extract the Matsu feature, retain original source identifiers, label it
Lienchiang for catalogue navigation and normalize spherical ring winding. The
complete derivative is provided as machine-readable GeoJSON; visible map credits
link the source and licence. It is loaded separately from documented-admin1.geojson
and does not change the licences of the other datasets or application code.
The2017generalization is a navigation outline, not a current cadastral survey
or a position on territorial status.

Thirteen scoped viewing-service publications reconciled 24 October 2026 add eleven public-domain Natural Earth Admin1 navigation outlines: ES-VI (Álava), ES-BI (Bizkaia), ES-SS (Gipuzkoa), CZ-MO (Moravian-Silesian Region), CH-GE (Geneva), CH-SG (St Gallen), DE-MV (Mecklenburg-Vorpommern), IT-BZ (South Tyrol), ZA-EC (Eastern Cape), TW-KIN (Kinmen), and the union of IT-SA/IT-NA/IT-CE/IT-BN/IT-AV (Campania). Basque foral territories retain their own outlines within the Basque Country; Campania is assembled from its five provincial components. Coordinates rounded to six decimals, MultiPolygon normalized and spherical winding checked. These generalized navigation outlines are not cadastral surveys or positions on territorial status.

## 25 October 2026 continuation

Six additional generalized navigation outlines use public-domain Natural Earth
Admin 1 version 5.1.1: CH-ZG (Zug), CZ-LI (Liberec), CZ-ZL (Zlín), PT-30 (Madeira),
AR-D (San Luis) and ID-KR (Kepulauan Riau). Coordinates rounded to six decimals,
MultiPolygon normalized and spherical winding/centroids checked.

Three separately labelled Point features locate institutions without inventing
territorial outlines: French Community Parliament in Brussels, Chakma council's
Kamalanagar headquarters town and Lai council's Lawngtlai headquarters town.
They are hollow diamond locators, not administrative or linguistic boundaries.
Each feature retains its primary institutional source, coordinate source/method
and explicit English research scope note. The Indian council locations do not
shade all Mizoram or all Lawngtlai as their jurisdiction. PFWB's official Brussels
Lambert 72 building-group coordinate is transformed to WGS84; the conflicting
Commons coordinate is not used. See the dated publication and individual reports.


## 29 October 2026 correctness corrections

The bundled map previously contained substantive selection errors as well as
invalid polygon collections. The following corrections supersede the earlier
source choices for the named features:

- **Victoria:** extract Natural Earth Admin 1 v5.1.1 by both `iso_3166_2=AU-VIC`
  and `adm0_a3=AUS`. The previous name-based collection also included the small
  Maltese municipality of Victoria (`MT-45`); that unrelated polygon is removed.
- **Åland:** replace the incomplete eleven-feature Natural Earth aggregate with
  [Statistics Finland's 2026 municipality-based regional geometry](https://stat.fi/fi/palvelut/tilastodatapalvelut/paikkatietoaineistot/tilastointialueet/kuntapohjaiset-tilastointialueet),
  layer `tilastointialueet:maakunta1000k_2026`, region `maakunta=21`, requested
  through its [WFS interface](https://geo.stat.fi/geoserver/tilastointialueet/wfs)
  as GeoJSON in EPSG:4326. This restores the missing northern main-island land
  around Finström, Geta, Hammarland, Saltvik and Sund, and retains 685 generalized
  island components. Source: Statistics Finland, 2026, under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source layer scale is
  1:1,000,000; this is still a generalized navigation outline. The exact retrieval
  URL, layer year and region code are retained on the feature.
- **All ten mapped Swiss cantons:** Bern, Jura, Vaud, Zurich, Thurgau, Glarus,
  Appenzell Ausserrhoden, Geneva, St Gallen and Zug now use the same official
  swissBOUNDARIES3D cantonal layer and 1 January 2026 data status, **©swisstopo**,
  under the OGD terms linked above. Retrieved 29 October 2026 via the Find API
  in EPSG:4326; exact query URLs and canton feature IDs are retained on each
  feature. This repairs the Moutier gap left by combining updated Bern with
  old Jura, and the inconsistent shared edges with the other older outlines.
  Shared canton edges were simplified **together** with Shapely 2.2.0
  `coverage_simplify(tolerance=0.0005)` in longitude/latitude degrees, retaining
  valid coverage. This angular tolerance is a cartographic choice, not a claim
  of uniform metre accuracy. Coordinates are snapped to six decimal places.
- **New Caledonia, Bermuda, Wallonia, Montserrat, Sicily, Goiás and Campania:**
  repair invalid rings and dissolve touching polygon components into valid
  territorial areas. Sicily retains all nine Natural Earth provincial components,
  including Enna; their internal provincial boundaries are not regional borders.
  Polygon repair is applied to components **before** union: applying a generic
  validity repair to a whole invalid MultiPolygon can discard intended interiors.
  Coordinate snapping uses a 0.000001-degree grid and winding is normalized for
  D3's spherical polygons. These repairs retain the original source selection
  and public-domain terms; they do not make that source newly surveyed.

All 160 regional area features now pass a Shapely validity/emptiness check.
That is a topology check, not certification of every real-world boundary. Compare
against source identifiers, jurisdiction tier, source date and a current official
reference before treating a new outline as ready. The three institution-location
Points remain locators rather than territorial areas.

Reproduce the offline topology audit with `uv run tools/check_map_geometry.py`;
its pinned script dependency is separate from the application runtime. Overlap
leads are reported, not automatically subtracted: mixed-source generalizations
still create small overlaps between Gyeongsangbuk-do and the Natural Earth
Jeonbuk/Gyeongsangnam outlines. Those Korean edges require a consistent-source
follow-up; the 2020 county reconstruction is not certified by the topology pass.
The pinned Natural Earth comparison checks fidelity to that source, not whether
the upstream geography is itself complete/current, as the Åland example shows.

## Display simplification — 29 October 2026

The published regional file is now a generalized display derivative. The earlier
0.0005-degree Swiss operation above describes source preparation; the final
layer-level settings are in the GeoJSON `display_generalization` metadata.

Before this transformation, Córdoba (AR-X) and Santa Catarina (BR-SC) were
re-extracted from Natural Earth Admin 1 v5.1.1 using country and region codes,
retaining its six-decimal coordinates. Their earlier five-decimal rounding had
created thin overlaps with six-decimal neighbors. This resolves the Argentine
and Brazilian coverage failures without choosing one jurisdiction over another.
The greatest corresponding coordinate displacement was about 0.0000071 degrees;
this is a precision correction, not evidence of a legal boundary change.

Shapely 2.2.0 `coverage_simplify` processes each valid parent-country coverage as
one group so shared edges remain matched. The requested tolerance is 0.005
longitude/latitude degrees. It is reduced to 0.00125 for FI/Åland and 0.0025 for
FR/French territories because the initial result did not retain every original
component's interior representative point. These are angular cartographic
parameters, not uniform metre tolerances or maximum-displacement guarantees.

For every processed group, the transformation checks valid coverage before and
after, individual validity, polygon-component count, interior-hole count and
containment of an original interior representative point from every component.
Coordinates are not rounded again after the shared-edge operation. Winding is
normalized for D3. All original feature properties and institutional locator
Points are preserved. The separate Lienchiang ODbL file is unchanged.

The Korean group fails the initial coverage check and is copied unchanged for
source reconciliation; topology-preserving simplification cannot establish
which conflicting source edge is geographically correct. No attempt is made
to subtract overlaps or assign disputed strips automatically.

The file is reduced from 4,511,792 to 3,211,654 bytes; a reproducible gzip estimate
is reduced from 1,566,449 to 1,131,859 bytes (about 28%). These gzip figures are
local compression measurements, not a claim about the server's transfer encoding.

The pinned, optional transform is:

```sh
uv run tools/simplify_map_geometry.py INPUT.geojson OUTPUT.geojson
```

Use a separate unsimplified source input. The command refuses an already marked
display derivative and records the input SHA-256, per-country applied tolerances
and unchanged groups in the output. This makes the file-to-file transformation
repeatable; it does not provide an automatic upstream boundary refresh pipeline.
No new browser dependency or runtime API is introduced.

## Detailed national context at regional zoom — 29 October 2026

Using only the 1:110m overview behind 1:10m regional polygons produced conspicuous
coastline mismatches, slivers and apparent gaps. Forty national-context files in
`countries/` now provide finer background outlines for the documented regional
and institutional-location parent codes. The browser loads only visible relevant
countries at zoom scale two or above, and retains them for that map page's
lifetime. Country identity, grouping and selection are unchanged.

Source: [Natural Earth Admin 0 Countries v5.1.1 GeoJSON](https://github.com/nvkelso/natural-earth-vector/blob/v5.1.1/geojson/ne_10m_admin_0_countries.geojson),
public domain by default. Korea, Switzerland, Indonesia and Isle of Man use
the explicit source overrides below (including a different public-domain source
for Isle of Man).
[Index and source SHA-256](country-detail-index.json) lists all
files and their byte sizes. Each feature retains its source Admin 0 identifier
and applied display tolerance. No geoBoundaries/ODbL geometry is copied into
the Natural Earth country files. The default rebuild preserves explicitly
marked source overrides rather than replacing their geometry or license.

Processing selects a single country by its primary ISO identity, or an explicit
name match when a fallback ISO code is shared by dependencies. The selected
mainland identity is checked for Australia, Brazil and France. It preserves the existing
navigation identity, applies Shapely 2.2.0 topology-preserving simplification
starting at 0.005 degrees and reduces the tolerance until all source polygon
components and their interior representative points are retained. Winding is
normalized for D3. The optional offline rebuild command is:

```sh
uv run tools/build_country_context.py ne_10m_admin_0_countries.geojson
```

The forty detailed files are not fetched together or added to the initial map load. Countries outside
this regional-parent set retain the coarse world overview. These context layers
reduce visible scale mismatch; they do not claim a single exact shared topology
with the separately sourced Swiss, Finnish or island outlines, nor a
current cadastral survey or resolution of disputed territorial status.

Small-area circles are presentation aids, separate from the outline data. Their
screen-space need is now recalculated during zoom. A circle disappears once the
outline is at least four screen pixels across; tiny remaining areas keep a
constant-size circle. Institution-location diamonds retain their distinct scope.


## Korean source reconciliation — 29 October 2026

This section supersedes the earlier mixed-source Korean geometry and overlap
follow-up notes. All nine published Korean regions and the detailed `KR` national
context now derive from [vuski/admdongkor's 1 October 2026 snapshot](https://github.com/vuski/admdongkor/tree/3bc00489b76696db864bdbea4b19985cdfa8b403/ver20261001).
The [data license](https://github.com/vuski/admdongkor/blob/d5d5a821c8de6cc337d47eeca604d7af76271c9b/LICENSE-DATA)
is CC BY 4.0, retaining upstream SGIS attribution under KOGL Type 1.
See the [official SGIS copyright policy](https://sgis.mods.go.kr/jsp/member/copyright.jsp).
The repository's MIT code license is separate from its boundary-data license.

Attribution: SGIS administrative-dong boundaries (KOGL Type 1), adapted by
vuski/admdongkor (CC BY 4.0), further processed by Parliament Streams.
[Machine-readable provenance](korea-source.json) records the exact source URL,
commit, SHA-256, identities, transformation and limits. The upstream SHA-256 is
`843ece3a0b3429742cd4a1b699cc13987a88b5e5401f382e7fdaaa194ea5e605`.

The rebuild dissolves 3,559 administrative-dong units by 16 explicit first-level
codes. Published mappings are Daegu 27, Gyeongsangbuk-do 47, Incheon 28, Busan 26,
Chungcheongnam-do 44, Jeonbuk State 52, Jeonnam–Gwangju Integrated Special City 12,
Gyeongsangnam-do 48 and Sejong 36. Exact native names are checked too. Gunwi's
source membership is Daegu; Incheon reflects its 2026 district reorganization.

Nine mapped regions and one unlabelled national remainder are simplified
jointly at 0.000625 degrees. Exterior edges are snapped to seven decimal places;
interior hole rings retain their simplified coordinates. All component counts,
hole counts and original component interior points are preserved. The national
outline is the union of this same partition, preserving its 1,099 island
components. D3 winding is normalized. Rebuild offline from the pinned local input:

```sh
uv run tools/build_korean_map_geometry.py HangJeongDong_ver20261001.geojson
```

The nine published regions form valid coverage and resolve the two earlier
Gyeongsangbuk-do overlap leads. Three tiny upstream edge mismatches among
Seoul/Gyeonggi/Incheon disappear within the unlabelled national-context union;
individual topology of the seven unpublished areas is not certified. The
remainder is processing geometry, not an added legislature record. This is a
maintained SGIS-derived snapshot, not a newly surveyed 2026 cadastre. No change
to legislative eligibility or catalogue, schedule or inventory membership follows
from this boundary correction. The national rebuild tool preserves this explicit
source override and its license instead of restoring the older Natural Earth KR.


## Swiss, Indonesian and Manx context reconciliation — 29 October 2026

This section supersedes earlier national-context choices for `CH`, `ID` and `IM`,
and the mixed-source Indonesian regional outlines. The [source manifest](consistent-context-sources.json)
records exact URLs, SHA-256 hashes, source dates, licenses, unit counts, explicit
regional identity mappings and transformation limits. Rebuild from the listed
files downloaded into one local directory:

```sh
uv run tools/build_consistent_map_context.py SOURCE_DIRECTORY
```

- **Switzerland:** all 26 official swissBOUNDARIES3D canton geometries from the
  geo.admin.ch feature API, data status 1 January 2026, ©swisstopo under the
  [OGD terms](https://www.swisstopo.admin.ch/en/terms-of-use-free-geodata-and-geoservices).
  Ten mapped cantons and their national background use these same source units.
  The national outline is their full union, including source water areas. Moutier
  remains in Jura. Only the ten existing catalogue regions are published.
- **Indonesia:** [geoBoundaries gbHumanitarian IDN ADM1](https://www.geoboundaries.org/api/current/gbHumanitarian/IDN/ADM1/),
  pinned repository revision `9469f09`, boundary ID `IDN-ADM1-30024224`, derived
  from [OCHA ROAP / HDX](https://data.humdata.org/dataset/cod-ab-idn), under
  [CC BY 3.0 IGO](https://creativecommons.org/licenses/by/3.0/igo/). All six mapped
  provinces use explicit shape IDs and native source names from the same 34-unit
  dataset as the national background. The source represents **2019**, despite its
  later package publication date. The 34 units are not today's province inventory;
  later Papua divisions are not inferred or published. International borders are
  not adjudicated. All 5,103 source national polygon components are retained.
- **Isle of Man:** public-domain Natural Earth Admin 1 v5.1.1, selected by both
  `adm0_a3=IMN` and `iso_3166_2=IM-X01~`. The regional feature and national context
  share identical territorial geometry, including both source components. Its
  Crown Dependency identity and navigation grouping are unchanged.

The optional builder verifies all input hashes before processing. Source units
must be individually valid and form valid coverage. Disconnected landmasses and
nearby islands are grouped before joint shared-edge simplification; this avoids
independently simplified islands merging or creating artificial water holes.
Maximum tolerance is 0.0005 degrees in Switzerland and 0.005 degrees for Indonesia
and Isle of Man, lowered per group where needed. These angular tolerances are
cartographic choices, not uniform metre-accuracy claims. Exterior edges are
snapped to seven decimals while interior hole rings retain their simplified
coordinates. All components, holes and original component interior points must
survive both regional and national reassembly; D3 winding is normalized.

National context is the union of these same simplified source units, with no
clipping against an older background. Source overrides and licenses survive the
default country-context rebuild. The optional topology audit now also checks that
regions sharing an explicit source manifest fit their corresponding national
context. Adjacent countries retain separate source vintages, and unrepresented
areas are not added to the legislature inventory through this geometry work.
Detailed context is fetched only at regional zoom; the initial overview is
unchanged. The Indonesian context costs about 0.84 MB gzip versus 0.08 MB before,
reflecting the additional source islands and coastline detail.

Singapore and Malta supplement the world overview because the 1:110m source
omits them. The SGP polygon and MLT multipolygon (Malta and Gozo) come from
the public-domain 1:10m Admin 0 Countries v5.1.1 file whose checksum is
recorded in `country-detail-index.json`. They retain the original coordinates
with exterior rings oriented for D3.
