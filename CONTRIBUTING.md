# Contributing

Thanks for helping make parliamentary proceedings easier to find and use.
Contributions of any size are welcome: an official link, local knowledge, a
translation correction, a usability observation, a documentation improvement
or code. A plain-language issue is a useful contribution on its own.

## Find A Way To Help

- Browse [good first issues](https://github.com/dlq/parliament-streams/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22).
  If you speak a language under review, suggest a clearer phrase and tell us where you saw it.
- Browse [help wanted issues](https://github.com/dlq/parliament-streams/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22).
  Share a broadcaster’s reuse terms, point to a captioned sitting or describe
  how the site worked with your screen reader.

You can comment on an existing issue with just one finding. No installation
or pull request is needed.

| Contribution | Useful details to share |
| --- | --- |
| Find an official source | Legislature name, country/region and its official viewing page. Committee feeds and archives are useful too. |
| Check an existing source | Which source you tried, what worked or failed, and the date, country and browser/device if known. A failed check outside sitting hours may simply mean off-air. |
| Review translations | Language, page, current wording and your suggested wording. See the [translation guide](docs/translating.md). |
| Try an IPTV app | Which playlist/guide URL and app you used, what played or failed, and any channel/guide mismatch. VLC setup feedback is welcome. |
| Review accessibility | Keyboard, screen-reader, zoom, contrast, captions, sign-language or audio-description observations; include the page/source and device if useful. |
| Check schedules | Official calendar/event link, programme title, date/time/timezone, chamber or committee, cancellation or other correction. |
| Bring local or institutional knowledge | Official names, legislative powers, territorial relationships, renamed services and authoritative links. |
| Improve documentation | A typo, unclear explanation, broken link, missing example or setup step that did not work. GitHub's file editor works for small edits. |
| Improve the interface | A search/filter problem, mobile layout issue, confusing wording or a concrete suggestion that keeps the catalogue simple and compact. |
| Improve the code or data tooling | Reproducible bugs, parser fixes, validation, performance, tests, dependency maintenance or developer experience. |
| Improve source evidence | Official terms, attribution requirements, caption/language information, stable identifiers or supported playback routes. |
| Help people discover the project | Suggest a relevant civic, research, accessibility or open-data community, or link to the catalogue from a useful resource. |
| Offer another idea | Describe what would help and who would benefit. Early questions and observations are welcome. |

If your idea isn’t covered by an [open issue](https://github.com/dlq/parliament-streams/issues),
use the [issue chooser](https://github.com/dlq/parliament-streams/issues/new/choose)
or the [translation form](https://github.com/dlq/parliament-streams/issues/new?template=translation_review.yml).
Describe observations as specifically as you can; technical diagnostics are
optional when reporting a problem. Please keep feedback considerate and focused
on the work.

## Making A Pull Request

Fork the repository, make a focused change and explain what it improves.
Small documentation and translation edits can use GitHub's web editor. The
development setup below is for changes that need local validation.

For a larger feature, a new language or a change to catalogue scope, an issue
is a useful place to discuss the approach. Follow the evidence requirements
below for published source records; a suggestion can start with just an
official link. Describe how you checked a change and any uncertainty that
remains. UI changes benefit from a screenshot and desktop/mobile checks.

[PLANS.md](PLANS.md) explains project priorities and deferred ideas. Use issues
for a specific bug, contribution or research question: include the affected page,
source or record IDs, evidence and a clear result that would resolve it. Link to
an existing queue when relevant; keep detailed findings in the data or a dated
report, and reference them from the issue.

Use the GitHub issue templates for source corrections, endpoint validation
problems, and schedule metadata issues. If the report is sensitive, follow
[SECURITY.md](SECURITY.md) instead of opening a public issue.

If you are new to the repository, start with [README.md](README.md) and
[docs/architecture.md](docs/architecture.md). The short version is: the
catalogue is data, the Python package validates and maintains that data, and the
site is a static reader for it.

Treat these as separate review questions:

- Does the institution meet the [legislative-authority scope rule](docs/catalogue-scope.md)?
- Is this the official legislature, broadcaster, player, or platform?
- Is the source technically stable and reproducible?
- Is there schedule, accessibility, and identity evidence?
- Do the source terms allow native playback, embedding, reuse, or only link-out?

## Source Or Stream Corrections

For channel/source changes, include:

- official legislature or broadcaster page URL;
- stream URL, official embed URL, official YouTube URL, or official player URL;
- coarse source type: `direct_hls`, `direct_dash`, `youtube`, or
  `official_page`;
- precise `source_kind`, such as `first_party_hls`, `official_vendor_hls`,
  `official_youtube_embed`, or `official_page`;
- `stability_risk`: `low`, `medium`, `high`, or `unknown`;
- validation date and region;
- status code, content type, and observed player behavior if tested;
- whether the URL came from a static HTTP response, official API, browser
  network trace, DOM/player configuration, or a third-party playlist seed;
- terms, permission, or attribution notes;
- schedule/EPG endpoint, if one exists;
- caption availability and languages, sign-language interpretation, and audio
  description evidence, using `unknown` when the evidence is incomplete;
- known caveats such as geofencing, login prompts, off-air behavior, or
  event-only availability.

Avoid adding community playlist URLs unless they can be traced back to an
official page, official API, official embed, or official streaming vendor path.

## Data And Scraper Changes

Use the typed catalogue manager for normal maintenance. New sources should be
created under `candidates/` and promoted only after their technical, identity,
accessibility, schedule, rights and institutional-authority evidence supports
the proposed presentation. Unknown accessibility or unresolved media-reuse
permission can remain explicitly recorded on an official-page link-out;
promotion does not make those uncertainties disappear:

```sh
uv run parliament-streams candidate-new example-assembly \
  --name "Example Assembly Live" \
  --level subnational \
  --country-or-region "Example Region" \
  --legislature "Example Assembly" \
  --language English \
  --official-url https://example.gov/watch \
  --output candidates/example-assembly.json
```

After reviewing and editing the candidate, validate it, mark it ready with a
decision note, and promote it:

```sh
uv run parliament-streams candidate-validate candidates/example-assembly.json
uv run parliament-streams candidate-status \
  candidates/example-assembly.json ready \
  --note "Identity, source, accessibility, and rights evidence reviewed."
uv run parliament-streams candidate-promote candidates/example-assembly.json
```

For an existing source, export or prepare one standalone channel object and use
`parliament-streams update <id> <record.json> --dry-run` before applying it.
Catalogue mutations update `data/channels.json` directly; there is no JavaScript copy.
See [docs/catalogue-maintenance.md](docs/catalogue-maintenance.md) for direct
feeds, YouTube candidates, removals, reports, audits, and exports.

## Development Tooling

Python 3.11 and `uv` own catalogue management, schema and business-rule checks,
inventory JSON generation, scrapers, health checks, tests and coverage, Ruff, and
mypy. Node.js 24 and npm assemble the locked browser libraries and own HTML
validation, Playwright browser behavior, Axe accessibility checks, and the
optional live deep-browser research tool. `make`
provides the shared command entry points. Neither development runtime is
required by the deployed static site.

Before opening a pull request, install the locked Python and JavaScript tooling
and the Playwright browser once, then run:

```sh
uv sync --locked --extra dev
npm ci
npx playwright install chromium
make verify
```

The Makefile uses `uv run --locked --extra dev`, so install `uv` first if it is
not already available. `make verify` validates the JSON catalogue and generated
inventory JSON projection, checks schema and cross-record contracts, checks Ruff formatting
and linting, runs strict mypy, compiles Python modules, enforces at least 90%
coverage with branch measurement enabled, validates the HTML, and checks
desktop/mobile accessibility with Axe and Playwright. After an exceptional manual change to
`data/channels.json`, run `make institution-site-data` to refresh inventory matches.

`npm ci` also generates the ignored local HLS.js/D3 browser assets and their
license notices from the lockfile. See
[the vendor asset guide](site/assets/vendor/README.md) before updating those
dependencies.

Every channel requires an `accessibility` record. Record only what supporting
evidence establishes; `unknown` is preferable to inferring that captions,
sign-language interpretation, or audio description are absent.

Python scrapers should parse supplied HTML/JSON strings. Do not hide network
fetches inside parser functions; the shared schedule collector owns HTTP,
timeouts, retries, timestamps, and normalized static output.

For `epg_sources`, use `scraper_status: implemented` only when the named Python
parser exists, is registered, and has fixture coverage. Use
`scraper: planned` and `scraper_status: planned` for documented schedule
sources that still need parser work. This is maintainer metadata and is not
presented as live schedule status on the public catalogue page.

To test a parser manually, save the official response to disk and run:

```sh
uv run --extra dev python -m parliament_streams.scrapers <scraper-id> <response-file>
```

Run `make schedules` for an end-to-end live check. The resulting ignored
`data/schedules.json` uses the same schema and path consumed by local HTTP
previews and the generated Pages artifact. Never commit transient schedule
output to the catalogue history.

## Validation Reports

Live validation reports belong under `reports/health/` and should use dated
filenames. Static endpoint checks and browser/player checks answer different
questions, so keep them separate:

- static health checks confirm current URL reachability and manifest shape;
- tier refresh reports document country-level stream-discovery coverage;
- browser validation reports document manifests discovered only after an
  official page loads scripts or player configuration.
- automated daily reports cover primary source health, schedule endpoints and
  parsers, identity coherence, and supporting-link reachability; weekly reports
  add full official-page browser discovery.
- the monthly democracy-tier workflow uses `data/discovery/tier1.json` and
  `tier2.json`; the U.S. federal/state inventory is a separate manually
  researched watchlist validated by `tools/validate_us_candidates.py`.

To rerun the browser validator locally:

```sh
npm ci
npx playwright install chromium
node tools/deep_validate_browser.mjs \
  --input reports/health/YYYY-MM-DD-seed-or-report.json \
  --output reports/health/YYYY-MM-DD-browser-validation.json
```

Do not represent a browser-discovered stream as licensed or otherwise permitted
just because it plays. Add or update the permission evidence in
`docs/source-rights-and-permissions.md`, including any terms that expressly
prohibit third-party playback.

## Research Notes

`NOTES.md` is a working log. Prefer moving polished, reusable source guidance
into `docs/` once a finding is stable.
