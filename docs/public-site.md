# Public Site And Languages

[Documentation index](README.md) · [Development setup](development.md)

The repository includes a GitHub Pages interface in `site/`. It provides
search and filters over the canonical catalogue, source/EPG/provenance details,
external institutional identity links, playback mode, and an official outbound
link for every entry. Country-name searches include documented regional sources as well as national
ones. The coverage map includes all published subnational jurisdictions, with
location dots for tiny outlines. Shared search associations preserve territorial
relationships without presenting Crown Dependencies as UK subdivisions.

Tiny-area dots give way to the actual outline as it becomes readable on zoom;
keyboard focus follows that change. The initial map uses a small world overview.
At regional zoom, detailed national context is fetched only for visible relevant
parent countries, reducing the mismatched coastlines caused by the coarse
overview. The [map attribution](../site/assets/maps/ATTRIBUTION.md) records
sources, display transformations and remaining source-alignment limits.

The [Data and methods page](https://dlq.ca/parliament-streams/data.html) explains
four separate stages: the legislature research inventory, viewing-source
catalogue, checks and review, and generated products. Its public directory links catalogue and inventory JSON, schedules, guide quality,
the two HLS playlists (each in M3U and M3U8 form), XMLTV, fallback sources and
supranational map context. Supporting sections link the country baseline, map
geometry, review ledgers and research registers. Methods link to detailed Markdown
guides; the colophon covers the build, privacy, code licence and asset credits. Inventory inclusion, technical access, feed mapping and reuse rights
remain separate findings. Automation proposes changes for human review; it
does not automatically approve or promote a source.

Native in-page section links and their Back/Forward history keep the page
controllers and viewer mounted.

Its Scope and method section explains the legislature inventory, viewing catalogue
and schedule inclusion rules in that order, including authority evidence, usable
official viewing routes, structured programme data and the separate XMLTV gate.
The inventory scope and contribution disclosures now live there; per-entry
correction links remain available in Legislatures.

All five pages share a localized **Data and methods** navigation tab. Project
explanations, contribution paths and the code repository link live on that page,
without repeating a project card above the lists or a utility-link row below them.
Every footer has the same repository badge at the right: the GitHub mark and
`dlq/parliament-streams`. Map attribution and direct schedule-data links remain.
At widths up to 420px, the five primary page links use a balanced two-row layout
so long translations can wrap at word boundaries.

The four secondary pages share responsive title sizes, introductory spacing and
top padding. The catalogue retains its image hero and compact section heading.
A pale green wash identifies the Data page contribution area; lists retain white
backgrounds and their existing row spacing. These shared rules and colour/spacing tokens live in `site/styles.css`.

The [26 December accessibility review](../reports/ui/2026-12-26-accessibility.md)
records keyboard, touch emulation, enlarged text and forced-colour checks, with
outstanding physical-device and screen-reader journeys.

## Shared viewer and navigation

Source details use one shared viewer across Catalogue, Coverage map, Schedule,
Legislatures and Data and methods. Desktop opens it at the bottom right without
changing list width. Keyboard activation focuses the viewer title. Drag its title bar to move it and its upper-left corner to
resize it. The same controls support arrow keys, with Shift for larger steps;
Home resets position and size. Minimise keeps the media attached; Close stops
playback and releases the HLS instance. The window is kept within the viewport.

At widths up to 1100px the existing bottom sheet remains, including its height
grabber, snap sizes and Escape-to-close behaviour. Switching between desktop and
mobile preserves the player. Closing returns focus to the originating control
when it is still available, otherwise to the current page heading.

Map, schedule and inventory source-detail links open that same viewer in place.
Their HTML links still provide direct catalogue URLs for opening in another tab
or ordinary navigation without the enhancement. Official viewing links retain
their source-specific playback/link-out policy.

`site/navigation.js` enhances links between the five site pages: it retrieves
ordinary HTML, updates the URL, title, metadata and page content, and keeps the
viewer outside that replacement. Back/Forward, language changes, filtering and
sorting do not recreate an active video, provider iframe or HLS instance.
Navigation loads the destination's stylesheets before replacing the current
page, then activates only that page's styles in their original order. A missing
stylesheet keeps the current page and player available for a retry.
`site/catalogue.js` owns catalogue filters, sorting and rows. `site/viewer.js`
is a small shared entry point; it loads `site/viewer-player.js` and
`site/viewer-controls.js` only when a source is opened. The player then requests
fallback and schedule JSON through the shared cache. Catalogue and Legislatures each load their own JSON and
share the optional [grouping data](catalogue-grouping.md) for jurisdiction
labels. Both lists display matching rows immediately, with flags or emblems where
available. Legislatures loads [country-scoped symbols and place labels](../site/assets/flags/inventory.json)
alongside the inventory. Reviewed catalogue labels take precedence. Match a
symbol by country code and displayed place before translation, then fall back
to the shared registry in `site/flags.js`. Images load lazily from the site.
See the [sources](../site/assets/flags/SOURCES.md) and
[unresolved matches](../reports/discovery/2026-12-27-jurisdiction-symbols.md). The grouping file is cached across page changes. Shared source display helpers live in
`site/source-ui.js`. Each page remains directly addressable with ordinary HTML.
The map bundles only its eight required D3 exports, retaining upstream notices.
No framework, server, viewing-history storage or browser popup is introduced.

Page controllers clean up their global listeners/observers when leaving a page.
A failed enhanced navigation leaves the viewer available and displays a retry
message. Full browser reloads, leaving the site, and opening another browser tab
are separate documents; uninterrupted playback applies to enhanced navigation
inside the current tab. Local `file:` previews retain ordinary page navigation.

The [Legislatures page](https://dlq.ca/parliament-streams/institutions.html)
opens the working institution inventory, including authority decisions and
remaining research gaps. It is broader than the video catalogue: an eligible
legislature does not automatically have a verified stream, programme guide or
reuse permission. An entry can identify a legislative body or one of its
chambers; **Within research scope** describes that research decision rather
than approval of a viewing source. Its interface supports all 26 locales; institution names and
English research notes retain their recorded language. Use the page's
contribution links to suggest a missing body or provide official evidence for
a correction, including unresolved legislative-authority questions.

Its dedicated programme guide presents the latest
twelve-hourly schedule snapshot as compact Now/Next channel listings, with
jurisdiction and listing-status filters, viewer-local times, explicit
freshness warnings, and playback handoff for eligible channels. Entries that
link out also offer the recorded official viewing page directly.

Previously, the Schedule and viewer showed collection-time summaries until
the next page load. With normalized events they now recalculate at starts,
ends, local midnight, the 24-hour freshness boundary and tab restoration.
Leaving Schedule cancels its timer. The viewer updates independently while
open. These changes use cached data and never restart playback or poll a source.

Now prefers a collected live event. Otherwise it can show a scheduled interval
from its inclusive start to its exclusive end, without the live badge. The
badge reflects collected status, not a real-time playback check. A start alone
expires from Next without establishing a duration. Future dated events take
precedence over undated ones. Cancelled and completed events are excluded.
Retained or overdue records cannot establish Now. Times with explicit offsets
are compared as instants and displayed in the viewer's timezone. Older data
without normalized events retains its collection-time summaries.

The number of catalogue entries with an `epg_sources` link is deliberately
larger than the number shown in the programme guide. A linked sitting calendar,
agenda, or programme page is useful provenance, but the guide includes a
channel only when an implemented parser returns at least one real dated event
inside the current collection window. It does not publish generic placeholders
as programmes. A separate collapsed calendar/agenda list exposes useful
official event and calendar pages whose automated guide collection is still
pending; machine-only API/download inputs stay in the catalogue metadata.
Per-selection explanations distinguish a pending parser, a collection error,
an empty checked window and unavailable programme data. A failed collection is
not evidence that the institution has no events. Retained listings show the
last successful collection time. Optional quality labels are used only when
the quality report and schedule snapshot have exactly matching generation
timestamps; event listings without a reviewed channel mapping remain distinct
from listings held back from XMLTV on quality grounds.

The catalogue's always-visible **Automated schedules** metric counts catalogue
entries connected to an implemented parser. It does not count populated
programme guides or promise that a collector returned events in this window.
The IPTV playlists are global; catalogue and schedule filters do not change
their contents.

On the map, a search query keeps the native HTML jurisdiction index visible.
Enter moves focus to its first result without selecting it. The SVG map has
one Tab stop among its jurisdiction controls; arrow keys, Home and End move
within those controls. Selecting a jurisdiction reveals its detail heading and
moves focus there. Selection has an announced pressed state and a border as
well as color.

The page enables in-page playback where `data/channels.json` records
`playback_policy` as `native_playback` for a direct feed or `provider_embed`
for an official provider iframe. For direct feeds, that policy is only used
when the entry has a direct playback URL, its technical status is `validated`,
and its recorded terms do not expressly prohibit third-party reuse.

This is an opt-out research posture: the absence of recorded affirmative
permission is not represented as a licence or other grant of rights. Direct
endpoints with `no_third_party_reuse` remain `link_out`, and direct endpoints
kept for unresolved DASH or technical research remain `research_only` in
`candidates/`, outside the published viewing catalogue. HLS playback uses the
browser's native support where available and lazily loads the local `hls.js`
asset for compatible non-Safari browsers. `npm ci` prepares HLS.js and D3 from
the locked npm dependencies, including D3's installed submodules. Dependabot
updates therefore reach the published assets without manual file copies or CDN
pins. This is client-side code only, not a backend or proxy. See
[the vendor asset workflow](../site/assets/vendor/README.md) for regeneration and
license details.

For the current proof of concept, technically public HLS is treated as
sufficient for native client-side playback unless recorded rights evidence
requires link-out. The catalogue should expose that uncertainty clearly rather
than silently demoting all pending direct streams.

YouTube catalogue entries use YouTube's official privacy-enhanced iframe and a
permanent official uploads playlist. The playlist starts with the latest
published item and may show an active broadcast when YouTube places it first;
it is not represented as a guaranteed live-only feed. The official outbound
link points to the channel's stable live page, which may redirect to an active
or upcoming event. A conservative schedule resolver records a current YouTube
  watch video ID only when the official live page exposes explicit watch
  metadata; otherwise the site keeps the playlist embed. The catalogue does not
extract YouTube manifests.

Every native player includes the recorded source attribution and direct links
to relevant supporting sources. Its detail view also presents the latest
retained validation evidence and the catalogue's recorded media-accessibility
status. **Viewing and checks** groups viewing method and technical evidence;
**Reuse and permissions** groups the recorded permission status and supporting
terms. Repeated Source type/Source kind values are shown once when their
translated labels are identical. `explicit_reuse_with_conditions` means the project has recorded
affirmative official terms. `personal_use_pending_review` and
`noncommercial_pending_review` mean that the player is offered under this
opt-out policy, not that permission has been granted. `no_third_party_reuse`
means the source terms expressly rule out a third-party player without separate
permission. Source owners can request prompt removal through the repository
owner on GitHub.

Official fallback records from `data/fallbacks.json` appear as related links in
the selected channel's source details. These records cover event platforms,
official player pages, broadcaster pages, and
provider-managed embeds that are useful for users without claiming a stable
direct channel stream. When a fallback is related to a channel with collected
schedule data, the site can show the current and next event titles beside
the fallback link. Entries with `schedule_role: "none"` omit those titles.
For example, a shared recording archive may cover several chambers or only
some events. The link opens the provider's listing.

The deploy workflow in `.github/workflows/pages.yml` publishes the site files,
the canonical catalogue/fallback/organization JSON and a freshly collected
schedule snapshot. After assembly, `tools/version_site_assets.mjs` fingerprints
HTML references to JavaScript and CSS by file content to avoid stale-script
failures such as the Safari catalogue-loading issue. Map geometry URLs also
carry explicit versions.
It runs after relevant pushes, on demand, and every twelve hours at 17 minutes
past the hour. Publication requires successful CI and CodeQL for the exact
current `main` SHA, checked before assembly and again immediately before
deployment. Both jobs pin their checkout to that SHA; a failed or missing check,
an unavailable verification API or an advanced `main` blocks publication.
Scheduled builds use the same gate without falling back to an older commit.
Normal pushes remain allowed. See [GitHub Actions and review queues](github-actions.md).
To enable Pages once
on GitHub, set **Settings → Pages → Build and deployment → Source** to
**GitHub Actions**. Thereafter pushes affecting `site/` or `data/channels.json`
trigger a checked publication of the updated page. The scheduled collection is a batch build; the
deployed site remains static and has no request-time backend.

The separate `.github/workflows/catalogue-audit.yml` runs a complete catalogue
audit every day at 06:41 UTC. It validates the schema and identity contract,
checks all primary playback or official URLs, audits every unique schedule
endpoint, exercises implemented schedule parsers, and checks deduplicated
official, rights, Wikidata/IPU and embed links, plus fallback pages and evidence.
Reports are retained as GitHub Actions artifacts for 30 days. On Sundays
the workflow also uses Chromium to
load every recorded official page, discover dynamically exposed HLS/DASH
manifests, and retain that report for 90 days. Independent probes continue after
another probe or issue API fails, while command failures remain visible.
Newly degraded `always_on` streams explicitly fail the audit; event-based source
results remain recorded without triggering that regression rule. Stable-stream
and schedule-source alerts close only on `ok` results, not empty data, warnings
or reset counters.

For a quick local preview, run `npm ci` once to prepare the browser libraries,
then open `site/index.html` directly. Direct-file pages fetch the published JSON
from GitHub Pages over HTTPS and require an internet connection. They show
published data, including schedules, rather than unpublished local edits.

All pages share `data-loader.js`: catalogue, map and schedule requests reuse the
same JSON response across page changes. The Data and methods page loads no
catalogue data until a viewer is requested. Legislatures loads the derived
`data/institutions.json` projection generated with `make institution-site-data`.
`make institution-site-data-check` checks for drift, and
`make institution-inventory-validate` checks the underlying register.
The monthly [legislature inventory review](catalogue-maintenance.md#monthly-legislature-inventory-review)
reports proposed institutional changes and source-access gaps for human review.
It does not automatically add or remove bodies on the public page; reviewed
inventory changes still require regeneration, commit and deployment.
YouTube does not permit iframe playback from a `file://` page because it has no
HTTP origin/referrer; the direct-file preview therefore shows a link to the
public catalogue instead of a broken player.

To preview unpublished local data changes, serve the repository root:

```sh
make site
```

Then visit `http://localhost:8000/site/`. This HTTP preview also enables the
official YouTube embeds. The served page requests the same
canonical `data/channels.json` file used by the deployment workflow. There is no
JavaScript data snapshot fallback.

## Languages

The static interface supports English, French, Spanish, Brazilian Portuguese,
Danish, German, Estonian, Greek, Hindi, Irish, Italian, Luxembourgish, Dutch,
Norwegian Bokmal, Slovak, Thai, Simplified Chinese, Inuktitut syllabics,
te reo Maori, Czech, Finnish, Swedish, Traditional Chinese, Korean, Japanese,
and Indonesian (26 locales).
Select a
language in the site header or use `?lang=fr` (substituting a supported locale
code) in a shared URL; the selection is also stored locally in the browser.
Chinese browser locales for Taiwan, Hong Kong, and Macao select Traditional
Chinese unless an explicit Simplified Chinese script is requested.

Language copy lives in `site/locales/<locale>.json`, including the shared header,
Data and methods, viewer, IPTV and VLC instructions. `site/i18n.js` fetches English
and the selected locale, sharing cached requests when languages or pages change.
Czech source counts retain locale-specific plural categories. Dates, numbers and
sorting use `Intl`. Language changes wait for the new pack, preserve filters and
playback, and use one header/picker owner in `site/page-locale.js`.

Publication fingerprints both lazy viewer scripts and language packs, so a new
release invalidates changed code or copy. Direct-file previews fetch published
locale JSON from GitHub Pages alongside published data products.

IPTV setup, copy feedback, and VLC desktop instructions follow the selected
language on both the catalogue and schedule pages. The external VideoLAN
documentation link is labelled as English. Exact VLC menu wording can vary
with the installed VLC version and interface language.

The locale setting translates interface chrome and project-authored explanatory
copy. Official source names, programme records, attribution text, permission
summaries, and evidence links remain as recorded in the canonical catalogue.
This avoids presenting unreviewed translations as authoritative source or legal
material. The page marks those English-language catalogue fields separately so
assistive technology does not pronounce them as translated interface text.

The Inuktitut syllabics interface is a best-effort machine-generated draft,
using terminology sources from Nunavut and awaiting review by an Inuktitut
speaker. It must not be treated as an authoritative translation.
The Czech, Finnish, Swedish, and Traditional Chinese additions also need native
speaker review. Automated coverage and accessibility checks verify interface
behavior, not linguistic accuracy or the completeness of source-language video.

Keyboard, responsive-layout and automated accessibility checks support this
implementation, but do not establish WCAG conformance. Manual testing with
real assistive technology, browser zoom and text resizing, forced colors, and
physical mobile devices remains pending. Third-party player accessibility
also depends on the provider and the particular recording or live event.
