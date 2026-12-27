window.ParliamentStreamsPageReady = window.ParliamentStreamsI18n.startPage((pageSignal) => {

const { localizedLabel, message } = window.ParliamentStreamsI18n;
const { jurisdictionName: localizedJurisdictionName, message: mapMessage, sourceCount, subnationalParents, countrySearchTerms, normalizeSearchText } = window.ParliamentStreamsMapI18n;


const appScriptUrl = document.currentScript?.src ?? window.location.href;
const mapAssetVersions = {}; // Populated from the assembled GeoJSON during publication.
function mapAssetUrl(file) {
  const url = new URL(`./assets/maps/${file}`, appScriptUrl);
  if (mapAssetVersions[file]) url.searchParams.set("v", mapAssetVersions[file]);
  return url;
}
const geometryUrl = mapAssetUrl("countries-110m.geojson");
const subnationalGeometryUrl = mapAssetUrl("documented-admin1.geojson");
const lienchiangGeometryUrl = mapAssetUrl("lienchiang-odbl.geojson");



const fallbackCountryNames = {
  MT: "Malta",
  HU: "Hungary",
  UY: "Uruguay",
  BG: "Bulgaria",
  CY: "Cyprus", SG: "Singapore", LV: "Latvia", TT: "Trinidad and Tobago", ZA: "South Africa",
  RS: "Serbia",
  AR: "Argentina", AT: "Austria", AU: "Australia", BR: "Brazil", CA: "Canada", CL: "Chile", CR: "Costa Rica", DE: "Germany",
  CZ: "Czech Republic", FI: "Finland", SE: "Sweden", DK: "Denmark", EE: "Estonia", ES: "Spain", FR: "France", GB: "United Kingdom", GR: "Greece",
  IE: "Ireland", IL: "Israel", IN: "India", IT: "Italy", LU: "Luxembourg", MN: "Mongolia",
  JP: "Japan", MU: "Mauritius", MX: "Mexico", NL: "Netherlands", NO: "Norway", NZ: "New Zealand", PT: "Portugal", SK: "Slovakia",
  SV: "El Salvador", TH: "Thailand", TW: "Taiwan", US: "United States",
};

const query = new URLSearchParams(window.location.search);
const locale = window.ParliamentStreamsPageLocale.current();
const state = { channels: [], supranational: [], geometry: null, subnationalGeometry: null, mode: "all", selectedCode: "CA", selectedRegion: null, selectedOrganizationId: "eu", selectedSupranationalCountry: null, search: "", locale, mapPath: null, mapProjection: null, zoom: null, mapFocusKey: null };
const detailedCountries = new Map();
const countryDetailRequests = new Set();

async function loadVisibleCountryDetails() {
  const transform = d3.zoomTransform(elements.map);
  if (transform.k < 2 || pageSignal?.aborted) return;
  const parents = new Set(state.subnationalGeometry.features.map((feature) => feature.properties.parent_code));
  const { width, height } = mapDimensions();
  await Promise.all(state.geometry.features.map(async (feature) => {
    const code = canonicalFeatureCode(feature);
    if (!parents.has(code) || countryDetailRequests.has(code)) return;
    const [[x0, y0], [x1, y1]] = state.mapPath.bounds(feature);
    if (x1 * transform.k + transform.x < 0 || x0 * transform.k + transform.x > width
      || y1 * transform.k + transform.y < 0 || y0 * transform.k + transform.y > height) return;
    countryDetailRequests.add(code);
    try {
      const url = mapAssetUrl(`countries/${code}.geojson`);
      const detail = await d3.json(url, { signal: pageSignal });
      if (pageSignal?.aborted) return;
      detailedCountries.set(code, detail);
      d3.select(elements.map).selectAll(".map-country")
        .filter((country) => canonicalFeatureCode(country) === code)
        .attr("d", state.mapPath(detail))
        .attr("data-context-resolution", "detail");
    } catch (error) {
      countryDetailRequests.delete(code);
      if (!pageSignal?.aborted) console.warn(`Detailed map context unavailable for ${code}`, error);
    }
  }));
}
const { escapeHtml } = window.ParliamentStreamsSourceUI.create(() => state.locale);

const elements = {
  map: document.querySelector("#world-map"),
  detail: document.querySelector("#map-detail"),
  list: document.querySelector("#jurisdiction-list"),
  visibleCount: document.querySelector("#jurisdiction-visible-count"),
  search: document.querySelector("#map-search"),
  legendDocumented: document.querySelector("#legend-documented-label"),
  legendSelected: document.querySelector("#legend-selected-label"),
  legendUndocumented: document.querySelector("#legend-undocumented-label"),
  workspace: document.querySelector(".map-workspace"),
  modes: document.querySelectorAll("[data-mode]"),
  index: document.querySelector("#jurisdiction-index"),
  layout: document.querySelector(".map-layout"),
};
const indexPosition = document.createComment("jurisdiction index home");
elements.index.before(indexPosition);

function t(key, values) {
  return message(state.locale, key, values);
}

function mt(key, values) {
  return mapMessage(state.locale, key, values);
}

function formatNumber(value) {
  return new Intl.NumberFormat(state.locale).format(value);
}

function formatDate(value) {
  const date = new Date(`${value}T12:00:00`);
  return Number.isNaN(date.valueOf()) ? value : new Intl.DateTimeFormat(state.locale, { dateStyle: "medium" }).format(date);
}

function levelLabel(level) {
  return level === "supranational" ? mt("international") : localizedLabel(state.locale, level);
}

function jurisdictionName(name) {
  return localizedJurisdictionName(state.locale, name);
}

function organizationName(organization) {
  if (organization.id === "eu") return countryName("EU");
  if (organization.id === "coe") return mt("orgCoe");
  if (organization.id === "osce") return mt("orgOsce");
  if (organization.id === "un") return mt("orgUn");
  return organization.name;
}

function relationshipLabel(organization, plural = false) {
  if (organization.id === "osce") return mt(plural ? "participatingStates" : "participatingState");
  return mt(plural ? "memberStates" : "memberState");
}

function applyStaticTranslations() {

  window.ParliamentStreamsSeo.update(`${mt("title")} · Parliament Streams`, mt("lede"), state.locale);
  document.querySelector("#map-skip-link").textContent = mt("skip");
  document.querySelector("#map-section-label").textContent = mt("section");
  document.querySelector("#map-title").textContent = mt("title");
  document.querySelector("#map-lede").textContent = mt("lede");
  document.querySelector("#map-jurisdictions-metric").textContent = mt("jurisdictions");
  document.querySelector("#map-sources-metric").textContent = t("metricSources");
  document.querySelector("#map-playable-metric").textContent = t("metricPlayable");
  document.querySelector(".coverage-modes").setAttribute("aria-label", mt("coverageLevel"));
  const modeLabels = { all: mt("allCoverage"), national: localizedLabel(state.locale, "national"), subnational: localizedLabel(state.locale, "subnational"), supranational: mt("international") };
  elements.modes.forEach((button) => { button.textContent = modeLabels[button.dataset.mode]; });
  document.querySelector("#map-search-label").textContent = mt("find");
  elements.search.placeholder = mt("find");
  document.querySelector("#map-search-help").textContent = mt("searchHelp");
  document.querySelector("#map-keyboard-help").textContent = mt("keyboardHelp");
  document.querySelector("#map-index-link").textContent = `${mt("browseJurisdictions")} ↓`;
  elements.workspace.setAttribute("aria-label", mt("mapLabel"));
  document.querySelector("#world-map-title").textContent = mt("mapLabel");
  document.querySelector("#world-map-description").textContent = mt("mapDescription");
  document.querySelector(".map-zoom").setAttribute("aria-label", mt("zoomControls"));
  document.querySelector("#zoom-in").setAttribute("aria-label", mt("zoomIn"));
  document.querySelector("#zoom-out").setAttribute("aria-label", mt("zoomOut"));
  document.querySelector("#zoom-reset").setAttribute("aria-label", mt("resetMap"));
  document.querySelector("#map-boundary-note").textContent = mt("boundary");
  document.querySelector("#jurisdiction-index-title").textContent = mt("jurisdictions");
  document.querySelector("#map-footer-copy").textContent = t("footer");
  document.querySelector("#map-data-link").textContent = mt("mapData");
}

function canonicalFeatureCode(feature) {
  return feature.properties.iso_a2 === "CN-TW" ? "TW" : feature.properties.iso_a2;
}

function nationalCode(channel) {
  const countryCodeOverride = { Taiwan: "TW", "Cook Islands": "CK", Panama: "PA" }[channel.country_or_region];
  if (countryCodeOverride) return countryCodeOverride;
  return channel.external_ids?.ipu_country_code ?? null;
}

function isPlaybackEnabled(channel) {
  return channel.playback_policy === "native_playback" || channel.playback_policy === "provider_embed";
}

function countryName(code) {
  try {
    return new Intl.DisplayNames([state.locale], { type: "region" }).of(code) ?? fallbackCountryNames[code] ?? code;
  } catch {
    return fallbackCountryNames[code] ?? code;
  }
}

function catalogueLink(channel) {
  const params = new URLSearchParams({ source: channel.id });
  if (state.locale !== "en") params.set("lang", state.locale);
  return `index.html?${params.toString()}#catalogue`;
}

function groupedJurisdictions() {
  const groups = new Map();
  for (const channel of state.channels) {
    const key = `${channel.jurisdiction_level}:${channel.country_or_region}`;
    if (!groups.has(key)) groups.set(key, { name: channel.country_or_region, level: channel.jurisdiction_level, channels: [] });
    groups.get(key).channels.push(channel);
  }
  return [...groups.values()];
}

function coverageCodes(mode = state.mode) {
  const codes = new Set();
  if (mode === "all" || mode === "national") {
    state.channels.filter((channel) => channel.jurisdiction_level === "national").forEach((channel) => {
      const code = nationalCode(channel);
      if (code) codes.add(code);
    });
  }
  if (mode === "all" || mode === "subnational") {
    state.channels.filter((channel) => channel.jurisdiction_level === "subnational").forEach((channel) => {
      const code = subnationalParents[channel.country_or_region];
      if (code) codes.add(code);
    });
  }
  return codes;
}

function selectedOrganization() {
  return state.supranational.find((organization) => organization.id === state.selectedOrganizationId) ?? state.supranational[0];
}

function organizationChannels(organization) {
  return state.channels.filter((channel) => channel.jurisdiction_level === "supranational" && channel.country_or_region === organization.catalogue_jurisdiction);
}

function allCatalogueCoverageCodes() {
  return new Set([...coverageCodes("national"), ...coverageCodes("subnational")]);
}

function renderLegend() {
  elements.workspace.classList.toggle("is-supranational", state.mode === "supranational");
  document.querySelector("#legend-location").hidden = !["all", "subnational"].includes(state.mode)
    || !state.subnationalGeometry?.features.some(isInstitutionLocation);
  document.querySelector("#legend-location-label").textContent = mt("institutionLocation");
  if (state.mode === "supranational") {
    elements.legendDocumented.textContent = mt("memberCovered");
    elements.legendSelected.textContent = mt("selectedMember");
    elements.legendUndocumented.textContent = mt("memberUndocumented");
    return;
  }
  elements.legendDocumented.textContent = mt("documented");
  elements.legendSelected.textContent = mt("selected");
  elements.legendUndocumented.textContent = mt("notDocumented");
}

function channelsForCountry(code, level) {
  return state.channels.filter((channel) => {
    if (level === "national") return channel.jurisdiction_level === "national" && nationalCode(channel) === code;
    return channel.jurisdiction_level === "subnational" && subnationalParents[channel.country_or_region] === code;
  });
}

function channelsForRegion(name) {
  return state.channels.filter((channel) => channel.jurisdiction_level === "subnational" && channel.country_or_region === name);
}

function sourcePosture(channel) {
  if (isPlaybackEnabled(channel)) return [t("sourcePlayable"), "is-playable"];
  if (channel.playback_policy === "link_out") return [t("sourceLinkOut"), ""];
  return [t("sourceResearch"), ""];
}

function renderSourceList(channels) {
  return `<ul class="map-source-list">${channels.map((channel) => {
    const [posture, className] = sourcePosture(channel);
    return `<li><a data-viewer-source="${channel.id}" href="${catalogueLink(channel)}"><span>${escapeHtml(channel.name)}</span><span class="map-source-posture ${className}">${posture} →</span></a></li>`;
  }).join("")}</ul>`;
}

function renderDetail() {
  renderDetailContent();
  const heading = elements.detail.querySelector("h2");
  if (heading) {
    heading.id = "map-detail-title";
    heading.tabIndex = -1;
  }
}

function revealSelectedDetail() {
  elements.detail.querySelector("h2")?.focus({ preventScroll: true });
  elements.detail.scrollIntoView({
    behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
    block: "nearest",
  });
}

function revealMapSelection(event) {
  if (event?.type === "keydown" || window.matchMedia("(max-width: 900px)").matches) revealSelectedDetail();
}

function renderDetailContent() {
  if (state.mode === "supranational") {
    const organization = selectedOrganization();
    const members = new Set(organization.member_country_codes);
    const covered = allCatalogueCoverageCodes();
    const documentedMembers = organization.member_country_codes.filter((code) => covered.has(code));
    const channels = organizationChannels(organization);
    if (state.selectedSupranationalCountry && members.has(state.selectedSupranationalCountry)) {
      const code = state.selectedSupranationalCountry;
      const national = channelsForCountry(code, "national");
      const subnational = channelsForCountry(code, "subnational");
      const countryChannels = [...national, ...subnational];
      elements.detail.innerHTML = `<p class="map-detail-summary">${escapeHtml(organization.short_name)} · ${escapeHtml(relationshipLabel(organization))}</p>
        <h2>${escapeHtml(countryName(code))}</h2>
        <p class="map-detail-summary">${countryChannels.length ? sourceCount(state.locale, countryChannels.length) : mt("noParliamentary")}</p>
        ${countryChannels.length ? `<h3>${escapeHtml(t("catalogueCoverage"))}</h3>${renderSourceList(countryChannels)}` : `<p class="map-detail-empty">${escapeHtml(mt("researchOpportunity"))}</p>`}
        <button class="map-parent-button" type="button" data-organization-back>← ${escapeHtml(mt("backOverview", { name: organization.short_name }))}</button>`;
      elements.detail.querySelector("[data-organization-back]").addEventListener("click", () => {
        state.selectedSupranationalCountry = null;
        renderMap();
        renderDetail();
        revealSelectedDetail();
      });
      return;
    }
    elements.detail.innerHTML = `<div class="supranational-heading"><img src="${organization.flag}" alt=""><div><p class="map-detail-summary">${escapeHtml(mt("internationalCoverage"))}</p><h2>${escapeHtml(organizationName(organization))}</h2></div></div>
      <p class="map-detail-summary">${escapeHtml(mt("membershipContext"))}</p>
      <div class="supranational-metric"><div><strong>${formatNumber(organization.member_country_codes.length)}</strong><span>${escapeHtml(relationshipLabel(organization, true))}</span></div><div><strong>${formatNumber(documentedMembers.length)}</strong><span>${escapeHtml(mt("withCoverage"))}</span></div></div>
      <h3>${escapeHtml(mt("institutionalSources"))}</h3>
      ${channels.length ? renderSourceList(channels) : `<p class="map-detail-summary">${escapeHtml(mt("noInstitutional"))}</p>`}
      <p class="membership-evidence">${escapeHtml(mt("membershipChecked", { date: formatDate(organization.checked_on) }))} · <a href="${organization.source_url}" target="_blank" rel="noreferrer">${escapeHtml(mt("officialMembership"))} ↗</a></p>`;
    return;
  }

  if (state.selectedRegion && (state.mode === "all" || state.mode === "subnational")) {
    const regionalChannels = channelsForRegion(state.selectedRegion);
    const parentCode = subnationalParents[state.selectedRegion];
    const feature = state.subnationalGeometry.features.find((item) => item.properties.name === state.selectedRegion);
    const locationNote = isInstitutionLocation(feature)
      ? `<div class="map-location-note"><p>${escapeHtml(mt("locationOnly"))}</p><p lang="en">${escapeHtml(feature.properties.scope_note)}</p><a href="${escapeHtml(feature.properties.source_url)}" target="_blank" rel="noreferrer">${escapeHtml(t("supportingEvidence"))} ↗</a></div>` : "";
    elements.detail.innerHTML = `<p class="map-detail-summary">${escapeHtml(countryName(parentCode))} · ${escapeHtml(levelLabel("subnational"))}</p>
      <h2>${escapeHtml(jurisdictionName(state.selectedRegion))}</h2>
      <p class="map-detail-summary">${escapeHtml(sourceCount(state.locale, regionalChannels.length))}</p>
      ${locationNote}
      <h3>${escapeHtml(mt("parliamentarySources"))}</h3>
      ${renderSourceList(regionalChannels)}
      <button class="map-parent-button" type="button" data-parent-code="${parentCode}">${escapeHtml(mt("viewAll", { name: countryName(parentCode) }))} →</button>`;
    elements.detail.querySelector("[data-parent-code]").addEventListener("click", () => {
      state.selectedRegion = null;
      render();
      revealSelectedDetail();
    });
    return;
  }

  const national = channelsForCountry(state.selectedCode, "national");
  const subnational = channelsForCountry(state.selectedCode, "subnational");
  if (!national.length && !subnational.length) {
    elements.detail.innerHTML = `<h2>${escapeHtml(mt("coverageDetails"))}</h2><p class="map-detail-empty">${escapeHtml(mt("selectDocumented"))}</p>`;
    return;
  }

  const regions = [...new Map(subnational.map((channel) => [channel.country_or_region, []])).entries()];
  for (const [name, channels] of regions) channels.push(...subnational.filter((channel) => channel.country_or_region === name));
  const totalSources = national.length + subnational.length;
  elements.detail.innerHTML = `<h2>${escapeHtml(countryName(state.selectedCode))}</h2>
    <p class="map-detail-summary">${escapeHtml(sourceCount(state.locale, totalSources))}</p>
    ${national.length ? `<h3>${escapeHtml(mt("nationalSources"))}</h3>${renderSourceList(national)}` : `<h3>${escapeHtml(mt("nationalSources"))}</h3><p class="map-detail-summary">${escapeHtml(mt("noNational"))}</p>`}
    ${regions.length ? `<h3>${escapeHtml(mt("subnationalCoverage"))}</h3><ul class="map-region-list">${regions.sort(([a], [b]) => jurisdictionName(a).localeCompare(jurisdictionName(b), state.locale)).map(([name, channels]) => `<li><a href="${catalogueLink(channels[0])}"><span>${escapeHtml(jurisdictionName(name))}</span><small>${escapeHtml(sourceCount(state.locale, channels.length))} →</small></a></li>`).join("")}</ul>` : ""}
    <a class="text-link" href="index.html#catalogue">${escapeHtml(mt("browseComplete"))} →</a>`;
}

function modeIncludes(group) {
  return state.mode === "all" || group.level === state.mode;
}

function jurisdictionDisplayName(group) {
  const organization = group.level === "supranational" ? state.supranational.find((candidate) => candidate.catalogue_jurisdiction === group.name) : null;
  return organization ? organizationName(organization) : group.level === "national" ? countryName(nationalCode(group.channels[0])) : jurisdictionName(group.name);
}

function visibleJurisdictions() {
  const needle = normalizeSearchText(state.search.trim());
  return groupedJurisdictions()
    .filter(modeIncludes)
    .filter((group) => {
      const displayName = jurisdictionDisplayName(group);
      const countryNames = group.channels.map((channel) => countrySearchTerms(state.locale, channel)).join(" ");
      return !needle || normalizeSearchText(`${displayName} ${countryNames} ${group.name} ${group.channels.map((channel) => `${channel.name} ${channel.legislature}`).join(" ")}`).includes(needle);
    })
    .sort((a, b) => {
      const exactA = needle && [a.name, jurisdictionDisplayName(a)].some((name) => normalizeSearchText(name) === needle);
      const exactB = needle && [b.name, jurisdictionDisplayName(b)].some((name) => normalizeSearchText(name) === needle);
      return Number(Boolean(exactB)) - Number(Boolean(exactA))
        || jurisdictionDisplayName(a).localeCompare(jurisdictionDisplayName(b), state.locale);
    });
}

function selectJurisdiction(group) {
  state.selectedRegion = null;
  if (group.level === "national") state.selectedCode = nationalCode(group.channels[0]);
  if (group.level === "subnational") {
    state.selectedCode = subnationalParents[group.name];
    state.selectedRegion = group.name;
  }
  state.mapFocusKey = group.level === "subnational" ? `region:${group.name}` : `country:${state.selectedCode}`;
  if (group.level === "supranational") {
    state.mode = "supranational";
    const organization = state.supranational.find((candidate) => candidate.catalogue_jurisdiction === group.name);
    if (organization) state.selectedOrganizationId = organization.id;
    state.selectedSupranationalCountry = null;
  }
  render();
  if (group.level === "subnational") focusSelectedFeature();
  else resetMapView();
  revealSelectedDetail();
}

function renderJurisdictionList() {
  const groups = visibleJurisdictions();
  const focusedKey = elements.list.contains(document.activeElement) ? document.activeElement.dataset.jurisdiction : null;
  const searching = Boolean(state.search.trim());
  elements.index.classList.toggle("is-search-results", searching);
  document.querySelector("#map-search-help").hidden = !searching;
  if (searching && elements.index.parentElement !== elements.workspace) elements.layout.before(elements.index);
  else if (!searching && elements.index.parentNode !== indexPosition.parentNode) indexPosition.after(elements.index);
  const count = `${formatNumber(groups.length)} / ${formatNumber(groupedJurisdictions().length)}`;
  if (elements.visibleCount.dataset.count !== count) {
    elements.visibleCount.dataset.count = count;
    elements.visibleCount.innerHTML = `<span class="visually-hidden">${escapeHtml(mt("jurisdictions"))}: </span>${count}`;
  }
  elements.list.innerHTML = groups.map((group) => {
    const selected = groupIsSelected(group);
    const displayName = jurisdictionDisplayName(group);
    return `<li><button type="button" data-jurisdiction="${escapeHtml(group.level)}:${escapeHtml(group.name)}" class="${selected ? "is-selected" : ""}" aria-pressed="${selected}"><strong>${escapeHtml(displayName)}</strong><small>${escapeHtml(levelLabel(group.level))} · ${escapeHtml(sourceCount(state.locale, group.channels.length))}</small></button></li>`;
  }).join("") || `<li class="map-search-empty">${escapeHtml(mt("noMatches"))}</li>`;
  elements.list.querySelectorAll("[data-jurisdiction]").forEach((button) => button.addEventListener("click", () => {
    const group = groups.find((candidate) => `${candidate.level}:${candidate.name}` === button.dataset.jurisdiction);
    if (group) selectJurisdiction(group);
  }));
  if (focusedKey) [...elements.list.querySelectorAll("button")].find((button) => button.dataset.jurisdiction === focusedKey)?.focus({ preventScroll: true });
}

function groupIsSelected(group) {
  if (group.level === "national") {
    return !state.selectedRegion && nationalCode(group.channels[0]) === state.selectedCode;
  }
  if (group.level === "subnational") return group.name === state.selectedRegion;
  const organization = selectedOrganization();
  return state.mode === "supranational" && organization?.catalogue_jurisdiction === group.name;
}

function mapDimensions() {
  const width = Math.max(elements.map.clientWidth, 320);
  return { width, height: width < 680 ? Math.max(210, Math.round(width * .58)) : 520 };
}

function isInstitutionLocation(feature) {
  return feature?.geometry?.type === "Point"
    && feature.properties.geometry_scope === "institution_location";
}

function positionInstitutionLocations(svg, scale) {
  const markers = svg.selectAll(".map-location-marker");
  const placed = [];
  const positions = new Map();
  // Use screen pixels so nearby seats stay separate at every zoom level.
  // Leader lines retain the actual coordinates when a diamond is displaced.
  const spacing = 22;
  const features = markers.data().sort((a, b) => a.properties.name.localeCompare(b.properties.name, "en"));
  for (const feature of features) {
    const [x, y] = state.mapProjection(feature.geometry.coordinates);
    let offset = [0, 0];
    candidates: for (let ring = 0; ring <= features.length; ring += 1) {
      const distance = ring * spacing;
      const candidates = ring === 0 ? [[0, 0]] : [
        [distance, 0], [-distance, 0], [0, distance], [0, -distance],
        [distance, distance], [-distance, distance], [distance, -distance], [-distance, -distance],
      ];
      for (const candidate of candidates) {
        const point = [x * scale + candidate[0], y * scale + candidate[1]];
        if (placed.every(([otherX, otherY]) => Math.hypot(point[0] - otherX, point[1] - otherY) >= spacing)) {
          offset = candidate;
          placed.push(point);
          break candidates;
        }
      }
    }
    positions.set(feature.properties.name, { x, y, markerX: x + offset[0] / scale, markerY: y + offset[1] / scale, displaced: offset.some(Boolean) });
  }
  markers.attr("transform", (feature) => {
    const { markerX, markerY } = positions.get(feature.properties.name);
    return `translate(${markerX},${markerY}) scale(${1 / scale})`;
  });
  svg.selectAll(".map-location-leader")
    .attr("x1", (feature) => positions.get(feature.properties.name).x)
    .attr("y1", (feature) => positions.get(feature.properties.name).y)
    .attr("x2", (feature) => positions.get(feature.properties.name).markerX)
    .attr("y2", (feature) => positions.get(feature.properties.name).markerY)
    .attr("visibility", (feature) => positions.get(feature.properties.name).displaced ? "visible" : "hidden");
}

function mapButtons() {
  return [...elements.map.querySelectorAll('[data-map-key][role="button"]')]
    .sort((left, right) => left.getAttribute("aria-label").localeCompare(right.getAttribute("aria-label"), state.locale));
}

function updateRegionMarkers(svg, scale) {
  const active = document.activeElement;
  const outlines = new Map(svg.selectAll(".map-region").nodes()
    .map((node) => [node.dataset.jurisdiction, node]));
  let changed = false;
  svg.selectAll(".map-region-marker").each(function (feature) {
    const outline = outlines.get(feature.properties.name);
    const showMarker = Number(outline.dataset.outlineSize) * scale < 4;
    const marker = d3.select(this).attr("r", 3.5 / scale);
    if ((this.getAttribute("role") === "button") === showMarker) return;
    changed = true;
    marker.attr("visibility", showMarker ? null : "hidden")
      .attr("aria-hidden", showMarker ? null : "true")
      .attr("role", showMarker ? "button" : null)
      .attr("tabindex", showMarker ? -1 : null)
      .attr("aria-pressed", showMarker ? String(feature.properties.name === state.selectedRegion) : null);
    d3.select(outline).attr("role", showMarker ? null : "button")
      .attr("tabindex", showMarker ? null : -1)
      .attr("aria-hidden", showMarker ? "true" : null)
      .attr("aria-label", showMarker ? null : this.getAttribute("aria-label"))
      .attr("aria-pressed", showMarker ? null : String(feature.properties.name === state.selectedRegion));
  });
  if (!changed) return;
  if (active?.dataset.mapKey) state.mapFocusKey = active.dataset.mapKey;
  updateMapTabStops();
  if (active?.dataset.mapKey && active.getAttribute("role") !== "button") {
    mapButtons().find((button) => button.dataset.mapKey === active.dataset.mapKey)
      ?.focus({ preventScroll: true });
  }
}

function updateMapTabStops() {
  const buttons = mapButtons();
  const current = buttons.find((button) => button.dataset.mapKey === state.mapFocusKey)
    ?? buttons.find((button) => button.getAttribute("aria-pressed") === "true")
    ?? buttons[0];
  state.mapFocusKey = current?.dataset.mapKey ?? null;
  buttons.forEach((button) => { button.tabIndex = button === current ? 0 : -1; });
}

function navigateMap(event) {
  if (!["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Home", "End"].includes(event.key)) return;
  const current = event.target.closest('[data-map-key][role="button"]');
  if (!current) return;
  const buttons = mapButtons();
  if (!buttons.length) return;
  event.preventDefault();
  const index = buttons.indexOf(current);
  const next = event.key === "Home" ? 0 : event.key === "End" ? buttons.length - 1
    : (index + (["ArrowLeft", "ArrowUp"].includes(event.key) ? -1 : 1) + buttons.length) % buttons.length;
  const nextKey = buttons[next].dataset.mapKey;
  // Browsing may cross continents. A zoomed viewport must not hide the next
  // keyboard target; overview navigation leaves selection unchanged.
  if (state.zoom && d3.zoomTransform(elements.map).k !== 1) {
    d3.select(elements.map).interrupt().call(state.zoom.transform, d3.zoomIdentity);
  }
  state.mapFocusKey = nextKey;
  updateMapTabStops();
  mapButtons().find((button) => button.dataset.mapKey === nextKey)?.focus({ preventScroll: true });
}

function renderMap() {
  const mapHadFocus = elements.map.contains(document.activeElement);
  const { width, height } = mapDimensions();
  const projection = d3.geoNaturalEarth1().fitExtent([[10, 14], [width - 10, height - 14]], state.geometry);
  const path = d3.geoPath(projection);
  state.mapPath = path;
  state.mapProjection = projection;
  const covered = coverageCodes();
  const organization = state.mode === "supranational" ? selectedOrganization() : null;
  const members = new Set(organization?.member_country_codes ?? []);
  const allCovered = allCatalogueCoverageCodes();
  const svg = d3.select(elements.map).attr("viewBox", `0 0 ${width} ${height}`);
  let viewport = svg.select("g.map-viewport");
  if (viewport.empty()) viewport = svg.append("g").attr("class", "map-viewport");
  let layer = viewport.select("g.map-countries");
  if (layer.empty()) layer = viewport.append("g").attr("class", "map-countries");
  const countries = layer.selectAll("path").data(state.geometry.features, (feature) => canonicalFeatureCode(feature));
  countries.join("path")
    .attr("class", (feature) => {
      const code = canonicalFeatureCode(feature);
      const subnationalContext = state.mode === "subnational" && covered.has(code);
      const isMember = state.mode === "supranational" && members.has(code);
      const isDocumentedMember = isMember && allCovered.has(code);
      const isSelectedMember = isMember && code === state.selectedSupranationalCountry;
      return ["map-country", state.mode !== "supranational" && covered.has(code) && "is-documented", subnationalContext && "is-context", state.mode !== "supranational" && code === state.selectedCode && covered.has(code) && !state.selectedRegion && "is-selected", state.mode === "supranational" && !isMember && "is-muted", isMember && "is-member", isDocumentedMember && "is-documented", isSelectedMember && "is-selected"].filter(Boolean).join(" ");
    })
    .attr("d", (feature) => path(detailedCountries.get(canonicalFeatureCode(feature)) ?? feature))
    .attr("data-context-resolution", (feature) => detailedCountries.has(canonicalFeatureCode(feature)) ? "detail" : "overview")
    .attr("role", (feature) => (state.mode === "supranational" ? members : covered).has(canonicalFeatureCode(feature)) ? "button" : null)
    .attr("tabindex", (feature) => (state.mode === "supranational" ? members : covered).has(canonicalFeatureCode(feature)) ? -1 : null)
    .attr("data-map-key", (feature) => `country:${canonicalFeatureCode(feature)}`)
    .attr("aria-pressed", (feature) => {
      const code = canonicalFeatureCode(feature);
      if (!(state.mode === "supranational" ? members : covered).has(code)) return null;
      return String(state.mode === "supranational" ? code === state.selectedSupranationalCountry : code === state.selectedCode && !state.selectedRegion);
    })
    .attr("aria-label", (feature) => {
      const code = canonicalFeatureCode(feature);
      if (state.mode === "supranational" && members.has(code)) return `${countryName(code)}, ${relationshipLabel(organization)}`;
      return covered.has(code) ? `${countryName(code)}, ${mt("documented")}` : null;
    })
    .on("click", (event, feature) => selectCountry(feature, state.mode === "supranational" ? members : covered, event))
    .on("keydown", (event, feature) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        selectCountry(feature, state.mode === "supranational" ? members : covered, event);
      }
    });

  let regionLayer = viewport.select("g.map-regions");
  if (regionLayer.empty()) regionLayer = viewport.append("g").attr("class", "map-regions");
  const showRegions = state.mode === "all" || state.mode === "subnational";
  const areaFeatures = showRegions ? state.subnationalGeometry.features.filter((feature) => feature.geometry.type === "MultiPolygon") : [];
  const outlineSizes = new Map(areaFeatures.map((feature) => {
    const [[x0, y0], [x1, y1]] = path.bounds(feature);
    return [feature, Math.max(x1 - x0, y1 - y0)];
  }));
  const needsMarker = (feature) => outlineSizes.get(feature) < 4;
  const regionLabel = (feature) => `${jurisdictionName(feature.properties.name)}, ${mt("documented")}, ${levelLabel("subnational")}`;
  const regions = regionLayer.selectAll("path.map-region").data(areaFeatures, (feature) => feature.properties.name);
  regions.exit().remove();
  regions.enter().append("path").merge(regions)
    .attr("class", (feature) => [
      "map-region",
      state.mode === "all" && !state.selectedRegion && feature.properties.parent_code === state.selectedCode && "is-parent-selected",
      feature.properties.name === state.selectedRegion && "is-selected",
    ].filter(Boolean).join(" "))
    .attr("d", path)
    .attr("data-jurisdiction", (feature) => feature.properties.name)
    .attr("data-outline-size", (feature) => outlineSizes.get(feature))
    .attr("role", (feature) => needsMarker(feature) ? null : "button")
    .attr("tabindex", (feature) => needsMarker(feature) ? null : -1)
    .attr("aria-hidden", (feature) => needsMarker(feature) ? "true" : null)
    .attr("data-map-key", (feature) => `region:${feature.properties.name}`)
    .attr("aria-pressed", (feature) => needsMarker(feature) ? null : String(feature.properties.name === state.selectedRegion))
    .attr("aria-label", (feature) => needsMarker(feature) ? null : regionLabel(feature))
    .on("click", (event, feature) => selectRegion(feature, event))
    .on("keydown", (event, feature) => {
      if (event.key === "Enter" || event.key === " ") { event.preventDefault(); selectRegion(feature, event); }
    });

  // Tiny island outlines need a visible location dot at world scale. Their
  // actual boundaries remain in the geometry; the dot is not a larger border.
  const markerFeatures = areaFeatures.filter(needsMarker);
  const markers = regionLayer.selectAll("circle.map-region-marker").data(markerFeatures, (feature) => feature.properties.name);
  markers.join("circle")
    .attr("class", (feature) => ["map-region-marker",
      feature.properties.name === state.selectedRegion && "is-selected",
      state.mode === "all" && !state.selectedRegion && feature.properties.parent_code === state.selectedCode && "is-parent-selected",
    ].filter(Boolean).join(" "))
    .attr("cx", (feature) => projection(d3.geoCentroid(feature))[0])
    .attr("cy", (feature) => projection(d3.geoCentroid(feature))[1])
    .attr("r", 3.5 / d3.zoomTransform(elements.map).k)
    .attr("visibility", null)
    .attr("aria-hidden", null)
    .attr("role", "button")
    .attr("tabindex", -1)
    .attr("data-map-key", (feature) => `region:${feature.properties.name}`)
    .attr("aria-pressed", (feature) => String(feature.properties.name === state.selectedRegion))
    .attr("aria-label", regionLabel)
    .on("click", (event, feature) => selectRegion(feature, event))
    .on("keydown", (event, feature) => {
      if (event.key === "Enter" || event.key === " ") { event.preventDefault(); selectRegion(feature, event); }
    });

  // Location markers identify an institution's seat, never a territorial extent.
  // Keep them separate from generalized area outlines and tiny-island dots.
  const locations = showRegions ? state.subnationalGeometry.features.filter(isInstitutionLocation) : [];
  regionLayer.selectAll("line.map-location-leader").data(locations, (feature) => feature.properties.name)
    .join("line")
    .attr("class", "map-location-leader")
    .attr("data-jurisdiction", (feature) => feature.properties.name)
    .attr("aria-hidden", "true");
  regionLayer.selectAll("path.map-location-marker").data(locations, (feature) => feature.properties.name)
    .join("path")
    .attr("class", (feature) => ["map-location-marker", feature.properties.name === state.selectedRegion && "is-selected"].filter(Boolean).join(" "))
    .attr("d", "M0,-5 L4,0 L0,5 L-4,0 Z")
    .attr("data-jurisdiction", (feature) => feature.properties.name)
    .attr("data-geometry-scope", "institution_location")
    .attr("role", "button")
    .attr("tabindex", -1)
    .attr("data-map-key", (feature) => `region:${feature.properties.name}`)
    .attr("aria-pressed", (feature) => String(feature.properties.name === state.selectedRegion))
    .attr("aria-label", (feature) => `${jurisdictionName(feature.properties.name)}, ${mt("institutionLocation")}, ${mt("documented")}`)
    .on("click", (event, feature) => selectRegion(feature, event))
    .on("keydown", (event, feature) => {
      if (event.key === "Enter" || event.key === " ") { event.preventDefault(); selectRegion(feature, event); }
    });
  positionInstitutionLocations(svg, d3.zoomTransform(elements.map).k);
  updateRegionMarkers(svg, d3.zoomTransform(elements.map).k);
  loadVisibleCountryDetails();
  updateMapTabStops();
  // Resizing can replace a tiny area's outline with its location dot. Keep
  // keyboard focus on the same jurisdiction when its SVG representation changes.
  if (mapHadFocus && !document.activeElement?.matches('[data-map-key][role="button"]')) {
    elements.map.querySelector('[role="button"][tabindex="0"]')?.focus({ preventScroll: true });
  }
}

function selectCountry(feature, covered, event) {
  const code = canonicalFeatureCode(feature);
  if (!covered.has(code)) return;
  state.mapFocusKey = `country:${code}`;
  if (state.mode === "supranational") {
    state.selectedSupranationalCountry = code;
    renderMap();
    renderDetail();
    renderJurisdictionList();
    revealMapSelection(event);
    return;
  }
  state.selectedCode = code;
  state.selectedRegion = null;
  renderMap();
  renderDetail();
  renderJurisdictionList();
  if (state.mode === "subnational") zoomToFeature(feature, 5);
  revealMapSelection(event);
}

function selectRegion(feature, event) {
  state.selectedCode = feature.properties.parent_code;
  state.selectedRegion = feature.properties.name;
  state.mapFocusKey = `region:${feature.properties.name}`;
  renderMap();
  renderDetail();
  renderJurisdictionList();
  zoomToFeature(feature, 8);
  revealMapSelection(event);
}

function zoomToFeature(feature, maximumScale) {
  if (!state.zoom || !state.mapPath) return;
  const [[x0, y0], [x1, y1]] = state.mapPath.bounds(feature);
  const { width, height } = mapDimensions();
  const scale = Math.min(maximumScale, .82 / Math.max((x1 - x0) / width, (y1 - y0) / height));
  const x = width / 2 - scale * (x0 + x1) / 2;
  const y = height / 2 - scale * (y0 + y1) / 2;
  d3.select(elements.map).transition().duration(260).call(state.zoom.transform, d3.zoomIdentity.translate(x, y).scale(scale));
}

function focusSelectedFeature() {
  if (state.selectedRegion) {
    const region = state.subnationalGeometry.features.find((feature) => feature.properties.name === state.selectedRegion);
    if (region) zoomToFeature(region, 8);
    return;
  }
  if (state.mode === "subnational") {
    const country = state.geometry.features.find((feature) => canonicalFeatureCode(feature) === state.selectedCode);
    if (country) zoomToFeature(country, 5);
  }
}

function resetMapView() {
  if (state.zoom) d3.select(elements.map).transition().duration(220).call(state.zoom.transform, d3.zoomIdentity);
}

function render() {
  elements.modes.forEach((button) => {
    const active = button.dataset.mode === state.mode;
    button.classList.toggle("is-active", active);
    button.setAttribute("aria-pressed", String(active));
  });
  renderLegend();
  const covered = coverageCodes();
  if (covered.size && !covered.has(state.selectedCode)) {
    state.selectedCode = covered.has("CA") ? "CA" : [...covered].sort()[0];
    state.selectedRegion = null;
  }
  renderMap();
  renderDetail();
  renderJurisdictionList();
}

function setupZoom() {
  const svg = d3.select(elements.map);
  const zoom = d3.zoom().scaleExtent([1, 8]).on("zoom", (event) => {
    svg.select("g.map-viewport").attr("transform", event.transform);
    updateRegionMarkers(svg, event.transform.k);
    positionInstitutionLocations(svg, event.transform.k);
  }).on("end", loadVisibleCountryDetails);
  state.zoom = zoom;
  svg.call(zoom);
  document.querySelector("#zoom-in").addEventListener("click", () => svg.transition().call(zoom.scaleBy, 1.5));
  document.querySelector("#zoom-out").addEventListener("click", () => svg.transition().call(zoom.scaleBy, 1 / 1.5));
  document.querySelector("#zoom-reset").addEventListener("click", () => svg.transition().call(zoom.transform, d3.zoomIdentity));
}

async function init() {
  await window.ParliamentStreamsVendor.load("d3");
  if (pageSignal?.aborted) return;
  applyStaticTranslations();
  window.ParliamentStreamsPageLocale.bind((locale) => {
    state.locale = locale;
    applyStaticTranslations();
    render();
  });

  const [catalogue, supranational] = await Promise.all([
    window.ParliamentStreamsData.load("channels"),
    window.ParliamentStreamsData.load("supranational"),
  ]);
  if (!catalogue || !supranational) throw new Error(mt("mapUnavailable"));
  state.channels = catalogue.channels;
  state.supranational = supranational.organizations;
  const [geometry, primarySubnationalGeometry, lienchiangGeometry] = await Promise.all([
    d3.json(geometryUrl), d3.json(subnationalGeometryUrl), d3.json(lienchiangGeometryUrl),
  ]);
  if (pageSignal?.aborted) return;
  state.geometry = geometry;
  state.subnationalGeometry = {
    type: "FeatureCollection",
    features: [...primarySubnationalGeometry.features, ...lienchiangGeometry.features],
  };

  document.querySelector("#jurisdiction-count").textContent = formatNumber(groupedJurisdictions().length);
  document.querySelector("#source-count").textContent = formatNumber(state.channels.length);
  document.querySelector("#playable-count").textContent = formatNumber(state.channels.filter(isPlaybackEnabled).length);

  elements.modes.forEach((button) => button.addEventListener("click", () => {
    state.mode = button.dataset.mode;
    state.selectedRegion = null;
    state.selectedSupranationalCountry = null;
    state.search = "";
    elements.search.value = "";
    render();
    if (state.mode !== "subnational") resetMapView();
  }));
  elements.search.addEventListener("input", () => { state.search = elements.search.value; renderJurisdictionList(); });
  elements.search.addEventListener("keydown", (event) => {
    if (event.key !== "Enter") return;
    event.preventDefault();
    (elements.list.querySelector("button") ?? document.querySelector("#jurisdiction-index-title")).focus();
  });
  document.querySelector("#map-index-link").addEventListener("click", (event) => {
    event.preventDefault();
    document.querySelector("#jurisdiction-index-title").focus();
  });
  elements.map.addEventListener("keydown", navigateMap);
  elements.map.addEventListener("focusin", (event) => {
    const button = event.target.closest('[data-map-key][role="button"]');
    if (!button) return;
    state.mapFocusKey = button.dataset.mapKey;
    updateMapTabStops();
  });
  setupZoom();
  render();
  let resizeTimer;
  window.addEventListener("resize", () => {
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(renderMap, 100);
  }, { signal: pageSignal });
  window.ParliamentStreamsNavigation?.cleanup(() => clearTimeout(resizeTimer));
}

return init().catch((error) => {
  if (pageSignal?.aborted) return;
  elements.detail.innerHTML = `<h2 id="map-detail-title" tabindex="-1">${escapeHtml(mt("mapUnavailable"))}</h2><p class="map-detail-empty">${escapeHtml(error.message)}</p>`;
});
});
