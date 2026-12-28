# Catalogue Maintenance

`data/channels.json` is the canonical published catalogue. Use the
`parliament-streams` Python command for routine maintenance so schema rules,
cross-record invariants and dates stay
coherent.

Apply the [catalogue scope rule](catalogue-scope.md) before promoting a new
institution: legislative authority matters; a council's public meetings alone
do not make it eligible.

Research-only sources belong in `candidates/`, with status `researching`, rather
than the published viewing catalogue. Validation rejects `research_only` records
in the catalogue and in ready or promoted candidates. Preserve full evidence and
review history when moving an unready feed back to research. A usable official
link can qualify independently of direct playback or rebroadcast permission.

## Protecting The Default Branch

The active [Protect main history ruleset](https://github.com/dlq/parliament-streams/rules/25801215)
targets `refs/heads/main` and blocks **deletion** and **force pushes**. The
24 October 2026 follow-up API check confirms both effective rules. Ordinary
pushes remain available; there is no bypass list and no pull-request or
status-check requirement for pushes. Pages publication separately requires
successful CI and CodeQL for the exact current `main` commit, as described below.

The scheduled workflows read repository contents and produce deployment/report
artifacts or review issues; they do not commit or push to `main`. These two
history protections do not restrict those operations.

A later stricter mode can require a pull request and the
`Verify catalogue and scrapers` check, with zero required approvals for solo
maintenance. Do not require the Pages deployment as a pre-merge check: it runs
after changes reach `main`. [Dated review and activation follow-up](../reports/health/2026-10-24-branch-protection-review.json).

## Deploy Reviewed Changes

Relevant pushes, manual runs and the twelve-hour schedule trigger Pages. Its
checkout is pinned to the triggering SHA. Before assembly, the workflow requires
the latest trusted CI and CodeQL runs for that exact current `main` revision to
succeed; it repeats the revision/check gate immediately before publication.
Missing or failed checks, an unavailable verification API or an advanced `main`
blocks the deployment. A scheduled build does not select an older passing commit.

After fixing a failed check, rerun the checks for the current revision and then
Pages if needed. Normal pushes remain available. The complete cadence, recovery
rules and review handoffs are in [GitHub Actions and review queues](github-actions.md).

## Which File Should I Edit?

| Task | Start here | Notes |
| --- | --- | --- |
| Add a new source | `parliament-streams candidate-new` | Prefer a candidate record under `candidates/` until evidence is complete. |
| Fix an existing channel | `parliament-streams show <id>` | Export or prepare one full channel object, then use `update --dry-run`. |
| Refresh public inventory and catalogue grouping JSON | `make site-data` | Regenerate `data/institutions.json` and `data/catalogue-grouping.json` after editing maintained inputs. |
| Check for institution-inventory changes | `make inventory-review` | Live research signals and a report for review; no automatic membership changes. |
| Refresh validation-history links | `make validation-history` | Run after adding retained `reports/health/` artifacts. |
| Check validation-history drift | `make validation-history-check` | Included in `make verify`. |
| Add now/next metadata | `epg_sources` plus a scraper | Use `planned` until the parser is implemented, registered, and tested. |
| Record research context | `NOTES.md` | Move stable guidance into `docs/` when it becomes reusable. |
| Check source rights | `docs/source-rights-and-permissions.md` | Technical playback and permission are separate decisions. |
| Change the public site UI | `site/` | Run `npm run check:site` or `make verify`. |

## Setup And Inspection

Install Python 3.11 or newer, `uv`, and the locked development environment:

```sh
uv sync --locked --extra dev
uv run parliament-streams validate
uv run parliament-streams candidates-validate
uv run parliament-streams list
uv run parliament-streams show cpac-ca
```

`list` accepts `--level`, `--source-type`, `--permission`, and `--json` filters.
Run `uv run parliament-streams <command> --help` for the complete option set.

## Add A Candidate

Start a new source as a reviewable candidate:

```sh
uv run parliament-streams candidate-new example-assembly \
  --name "Example Assembly Live" \
  --level subnational \
  --country-or-region "Example Region" \
  --legislature "Example Assembly" \
  --language English \
  --official-url https://example.gov/watch \
  --wikidata-qid Q123456 \
  --output candidates/example-assembly.json
```

For a direct source, also pass `--source-type direct_hls` or
`--source-type direct_dash` and `--playback-url`. For YouTube, pass
`--source-type youtube` and the official uploads playlist ID with
`--youtube-playlist-id`; the manager creates the privacy-enhanced embed record.

The scaffold deliberately records pending attribution, technical, rights, and
accessibility review. Edit the candidate with evidence from official pages,
source terms, Wikidata, applicable IPU Parline records, and observed stream or
player behavior. Candidate states are:

- `researching`: incomplete evidence is allowed, but the channel shape must be
  valid;
- `ready`: all published-catalogue rules apply, including identity evidence;
- `rejected`: retained as a documented decision but cannot be promoted;
- `promoted`: set only by `candidate-promote` after a successful catalogue
  write, preserving the outcome in the tracked research record.

Validate and promote a completed candidate:

```sh
uv run parliament-streams candidate-validate candidates/example-assembly.json
uv run parliament-streams candidate-status \
  candidates/example-assembly.json ready \
  --note "Identity, source, accessibility, and rights evidence reviewed."
uv run parliament-streams candidate-promote candidates/example-assembly.json
```

Promotion validates the candidate and complete catalogue, updates
`generated_on` and writes `data/channels.json` atomically. It then marks the candidate `promoted` and records a
dated decision note. A duplicate ID or playback URL is rejected.

## Change Existing Records

Use standalone channel JSON for direct maintenance. Preview mutations first:

```sh
uv run parliament-streams add record.json --dry-run
uv run parliament-streams update channel-id record.json --dry-run
uv run parliament-streams remove channel-id --dry-run
```

Remove `--dry-run` to apply an add or update. A real removal also requires
`--yes`. Candidate wrappers cannot use `add` or `update`; they must pass the
readiness gate through `candidate-promote`.

Manual edits to `data/channels.json` are still possible for bulk, reviewed
changes, but run `make site-data` immediately afterward. Never edit
a JavaScript snapshot as an independent source.

## Scope Recorded Viewing Evidence

An official archive can be listed with carefully scoped recorded-business
samples when institutional identity and provider ownership are independently
supported. Two member segments or morning/afternoon parts of one sitting are
not two meeting dates: retain that limitation in provenance and the publication
review. Ceremonies, introductory films and youth competitions are not ordinary
legislative business. Selected muted playback does not establish current live,
every room, audible tracks, complete accessibility or permission to redistribute.

Suppress audio before navigating to any source or player. Chromium research
launches must use `--mute-audio`, with an initialization guard that sets media
elements muted and volume to zero before playback. Muting after page load is too
late for autoplay, advertisements or provider volume changes. Do not run media
playback in another engine unless silence is guaranteed before navigation.

When a defensible territorial outline is unavailable, a sourced Point may be
tagged `geometry_scope: institution_location`. Include a source URL and an
explicit scope note: the map renders a hollow diamond and explains that it is
a location, not a territorial boundary. Headquarters-town coordinates must be
labelled approximate rather than represented as surveyed legislative buildings.
Nearby diamonds are separated in screen pixels, with thin leader lines back to
their unchanged source coordinates so each marker remains selectable.

The map combines the main regional collection with the separately licensed
`site/assets/maps/lienchiang-odbl.geojson`. Preserve that dataset's ODbL notice,
source/year, visible attribution and winding; do not silently relabel it as
Natural Earth or change the other map-data licences.

## Validate And Report

Create deterministic inputs for the static or Playwright validators:

```sh
uv run parliament-streams seed \
  --level national \
  --output reports/health/YYYY-MM-DD-national-seed.json
```

Run live HTTP and manifest checks for all or selected entries:

```sh
uv run parliament-streams health-check \
  --output reports/health/YYYY-MM-DD-catalogue-health.json

uv run parliament-streams health-check \
  --id cpac-ca \
  --id new-zealand-parliament
```

For an HLS master, the audit checks up to 16 distinct playlists advertised
by `#EXT-X-STREAM-INF` per source. It checks HTTP responses and the HLS header
without fetching media segments. The `hls_variants` list records resolution,
HTTP status and format checks without storing child URLs. A broken variant,
missing URI or incomplete scan produces a warning. The Actions summary lists
affected sources and failed resolutions. Check `hls_variants_unchecked` for
coverage beyond the cap. The stable-stream outage policy is unchanged.

Use `--fail-on-error` when endpoint failures should produce a nonzero exit.
Compare two health reports and optionally fail on regressions:

```sh
uv run parliament-streams health-diff before.json after.json \
  --output health-diff.json \
  --fail-on-regression
```

Add `--earlier earlier.json` to match the stable-stream workflow. Supply the
report immediately preceding `before.json`. This flags the second consecutive
error and keeps the ordinary two-report changes visible.

The optional channel-level `access_status` describes automated access to the
viewing source. For example, NATV is `intermittent` because hosted checks
alternate between timeouts and successful responses. It remains an always-on
official link. Each schedule source has its own separate access assessment.

Audit Wikidata/IPU field and provenance coherence or export a flattened
inventory:

```sh
uv run parliament-streams identity-audit --output identity-audit.json
uv run parliament-streams export --output parliament-streams.csv
```

The identity audit verifies catalogue coherence; it does not claim that an
external entity match is substantively correct. Live health checks establish
technical reachability, not permission to reuse a source.

The shared HTTP checker encodes international URL paths, queries and hostnames
for transport while retaining the recorded source URL. URL construction or
encoding failures become individual error results, so the report can still
include the other sources. Monthly static discovery uses this same handling
with its own headers, timeout and 300,000-byte response limit. The inventory
monitor reuses URL encoding after its public-host/DNS checks, preserving its
redirect, conditional-request and response-size protections.

Audit unique supporting links across the catalogue and its fallbacks.

```sh
uv run parliament-streams links-audit \
  --output reports/links-validation-YYYY-MM-DD.json
```

The default audit includes `data/fallbacks.json`. For a custom catalogue, pass
`--fallbacks PATH` to include its matching file. The audit deduplicates URLs
across official pages, permission evidence, identity references, embeds and
fallbacks. The report lists all related `channel_ids` and `fallback_ids` and
distinguishes `fallback_page` from `fallback_evidence` in `roles`.

A fallback destination and its supporting evidence can have different results.
Channel profiles corroborate identity, while institutional references document
broadcasts and terms. Keep checking those references even when automation is
blocked. For failures, `failure_reason` records a category such as `timeout`,
`certificate_verification` or `browser_challenge` without including raw error
text. A 403 alone does not establish that a page is unavailable to viewers.

Each host has one request in flight at a time. Wikidata requests run at least
one second apart. A 429 is recorded as `rate_limited` and remaining URLs on
that host are `deferred` with zero attempts until the next run. A directory
API cooldown also defers that host's page requests.

The audit checks Wikidata item IDs in batches of up to 50 and uses a dated
Parline export to check country or chamber codes. Read `identifier_status`
separately from the page result. A confirmed ID exists in the directory.
It does not establish that the web page loads or that a stream works.
`unmatched` means an explicit missing item or a code absent from a complete
export. Inconclusive checks are `unverified`. Other links have a null value.

Pass `--previous PATH` to `links-audit` to compare exact URLs with an earlier
report. A missing file starts a new baseline. The report keeps the HTTP
`status` and `identifier_status` separate from the per-URL `review` and
aggregate `review_counts`.

- Two consecutive 404 or 410 results produce `confirmed_not_found`. Repeated
  access blocks or other errors have separate categories. These observations
  describe the audit client and do not automatically change the catalogue.
- A failure after success is `new_failure`. When the same failure category
  preceded that success, it is `intermittent`. A successful retry in a later
  report is `recovered`. A different failure category is `changed_failure`.
- A deferred request breaks the comparison. A new URL or a URL without a
  preceding observation retains its current status as its review category.

The audit excludes dedicated playback and EPG URLs,
which receive manifest-aware and request-aware checks from `health-check` and
`epg-audit`. Reachable responses include a bounded byte count and SHA-256
fingerprint so a later report can reveal that source evidence changed.

Audit playback presentation against rights and technical evidence:

```sh
uv run parliament-streams playback-policy-audit \
  --output reports/playback-policy-audit-YYYY-MM-DD.json
```

The playback-policy audit is local and does not make network requests. It
reports review tensions such as `native_playback` entries whose permission
status is still pending, `link_out` entries that retain a validated playback
URL as evidence. It also recognizes legacy research-only postures, but
publication validation now confines those records to candidates.

`.github/workflows/catalogue-audit.yml` runs these checks daily and uploads the
reports without committing transient results. Its Sunday job generates a full
catalogue seed and runs Chromium against every official page. The workflow
compares only `always_on` stream health with the preceding run so event-based
feeds do not cause false regression failures outside sitting hours.
Once structure validation passes, the primary, stable, schedule-endpoint,
schedule-collection and supporting-link checks run independently. A probe or
issue API failure does not suppress the other checks; command failures still
remain visible. Schedule-quality checks depend on successful collection, and
stable comparison depends on a successfully produced stable-health report.
The Actions summary explicitly identifies reports that were not produced after
a failed or skipped step. Missing reports do not add a second summary failure;
malformed report JSON and the original audit failure remain visible failures.

## Schedule And EPG Sources

Add and update schedule-page metadata through the normal typed catalogue record
workflow. An implemented source names a registered Python parser:

```json
{
  "scraper": "europarl-webstreaming",
  "scraper_status": "implemented",
  "url": "https://multimedia.europarl.europa.eu/en/webstreaming",
  "method": "GET",
  "kind": "webstreaming_schedule_page"
}
```

An EPG source can carry optional `notes` with dated access findings and a
reference to the investigation report. Use this for publisher challenges,
runner-dependent access and other operational limitations. The
`scraper_status` field tracks whether the parser is implemented. Current
collection outcomes and freshness are recorded in the schedule snapshot.

Use `parliament-streams update` to persist a reviewed endpoint change; it
validates the complete record and updates the catalogue JSON.
Then run `make schedules` to test retrieval, parsing, and normalized output.

Check every unique recorded EPG URL and retain a dated report:

```sh
uv run parliament-streams epg-audit \
  --output reports/epg-validation-YYYY-MM-DD.json
```

The endpoint audit checks reachability independently of parser output and
deduplicates URLs shared by multiple channels. Access-blocked responses are
kept distinct from missing endpoints. Discovery-based collectors may resolve a
current machine-readable download from a stable official index, as the
Portugal open-data adapter does; do not persist opaque download tokens in the
catalogue.

The shared collector writes `data/schedules.json` locally. GitHub Actions writes
the same snapshot directly into the Pages artifact every twelve hours without
committing transient events. The European Parliament's Next.js data URL
contains a deployment-specific build ID and must be updated in its Python
scraper when the official site deploys a new build. A source failure is recorded
and the page retains the official schedule links without presenting stale
Now/Next text.

### Offline Research Parsers

Schedule parsers consume saved official responses so the exact downloaded input
can be retained beside a research run:

```sh
uv run python -m parliament_streams.scrapers cpac cpac-schedule.html
uv run python -m parliament_streams.scrapers \
  quebec-webdiffusion live.json upcoming.json
```

The Node-based browser tools use the official Playwright and Axe integrations.
`tools/check_site.mjs` is part of `make verify` and tests the local
catalogue UI; `tools/deep_validate_browser.mjs` is an explicit live research
tool that observes rendered pages, viewing/programme links and manifest formats.
Neither tool builds or runs the deployed static site. The discovery tool requires explicit input and output
report paths; see [development and validation](development.md) for the full
invocation.

## Monthly Legislature Inventory Review

`.github/workflows/legislature-inventory-review.yml` runs on the fifth day of
each month at **08:23 UTC**, or on demand from Actions. It checks the national
IPU directory against the current canonical institution records and revisits
evidence pages recorded in `data/discovery/institutions.json`. The retained
reviewed chamber directory supplies fallback exact identity crosswalks, rather
than overriding current reviewed names, aliases or institution URLs. Country
reconciliation sources and institution pages provide change signals for regional
and special-status bodies as well as national ones. Watched sources also include
legal texts and directories; a reachable reference does not establish that it is
the institution's own official website or complete metadata coverage. Explicit
institutional and viewing-page routes in the dated individual service reviews
are also monitored, using their exact eligible institution IDs. A reviewed route
with unresolved access remains a monitored lead, not a successfully validated
service. Arbitrary prose, raw media files, API/calendar payloads and credential
URLs are excluded from this added page-route projection.

The monitor requests JSON from IPU and prefers HTML for evidence pages.
It fetches JSON responses afresh and checks their structure before recording
them. This prevents a server's unsupported-format message from becoming
the baseline for a parliamentary homepage. A shared reference is fetched
once and associated with each record that cites it.

The same IPU request collects the dedicated-channel answer
(`is_meetings_broadcast`), media (`media_used_channel`) and meeting types
(`meet_broadcast_chann`). See `broadcast_review` in `report.json` for the
comparison. The issue summary groups the chamber codes for manual review.
Only active eligible chambers with exact IPU country and chamber codes
participate. A national source with a country code alone is a potential
shared service. The monthly comparison counts it for a chamber only when
that record's dated `catalogue_crosswalk` explicitly identifies the source
and the IPU country matches. This does not assign channel-wide schedules
to individual chambers. A source for the other house does not count as a match.

Look for webcasts without an exact catalogue match, and check catalogue
matches where Parline says no dedicated channel or lists only other media.
A negative answer alongside webcasting is flagged independently and may
overlap another group. Missing values remain unknown. Meeting types are
context for follow-up because the catalogue lacks equivalent structured
meeting metadata. An unsuccessful IPU check produces no fresh comparison.
These leads are recalculated separately from the pending institutional
decisions and do not reopen a closed issue or change the catalogue.
See the [first chamber review](../reports/discovery/2026-12-27-parline-webcasts.md).

For [IPU Parline feedback](https://data.ipu.org/for-parliaments/), compare
the exact national chamber code, field and reporting date with a dated
official source. Record the published value, suggested correction and
supporting URL for human review. For example, check the
[dedicated broadcast channel field](https://data.ipu.org/data-dictionary/is_meetings_broadcast/)
against an official channel description. A single webcast does not establish
a dedicated channel. Access failures alone cannot establish an incorrect URL.
Send verified discrepancies through the [Parline contact form](https://data.ipu.org/contact/)
only after review and approval. See the
[December evidence review](../reports/discovery/2026-12-27-inventory-evidence.md)
for the distinction between shared directory and individual evidence.

The result separates proposed additions, possible removals and other changes
from access failures and review gaps. A disappeared directory entry is a proposed
review, not a dissolution decision. A changed page, redirect or broken link does
not establish that an institution has changed its name or ceased to exist.
Generic directory-link changes are research leads; confirming legislative
authority and the agreed territorial scope still requires a person. This is a
maintained-source check, not a new exhaustive search of all possible bodies.
Reviews older than 365 days are flagged independently of HTTP freshness; a page
loading today is not a fresh authority review. The workflow limits responses to 2 MiB
(`--max-bytes`) except for `application/pdf` responses, which may reach 8 MiB
(`--max-pdf-bytes`). The monitor checks the PDF header, end marker and advertised
length when present, then retains a fingerprint for comparison. This checks
availability only. Truncated responses cannot establish removals. See the
[shared legal reference review](../reports/discovery/2026-12-26-shared-legal-references.md)
for examples and remaining gaps.
Use an evidence-backed `institution_reviewed_on` date for an individual institution
review; updating one record must not freshen every other record's review date.
Without that field, the latest recorded legal-hold review or the inventory-wide
review date provides the fallback.
Collection has a 2,400-second budget within the one-hour workflow. Sources left
unchecked when that budget is exhausted remain explicit access gaps in the
partial report; the action does not treat them as unchanged or disappeared.

Each run writes `report.json`, readable `report.md`, a comparison `snapshot.json`
and a bounded `issue.md` in `reports/automated/legislature-inventory/`. A summary
of at most 30 findings appears in the Actions step summary; the complete report
and evidence are retained as an artifact for 90 days. One persistent `inventory-review` issue exposes
findings requiring attention, including inaccessible evidence. The workflow
does not automatically close human review when a later run observes no changes.

The issue shows up to 30 priority items. In the JSON report, `counts.review`
counts priority items, `counts.total_findings` includes all unresolved
observations and `review_groups` breaks them down. Use the full report for
HTML fingerprint changes, routine same-route redirects, likely publication
links and ordinary access failures. IPU gaps, HTTP 404/410, directory collapse,
changed PDFs, known link withdrawals and unfamiliar destinations stay visible.
Existing open issues get the latest summary even when priority reaches zero.
Only priority findings can create or reopen the issue.

A complete set of IPU identifiers can lack translations or websites. In that
case the monitor reports the incomplete comparison, preserves the earlier
complete observation and withholds retirement proposals. See the
[December review](../reports/discovery/2026-12-26-inventory-triage.md),
[follow-up by finding](../reports/discovery/2026-12-26-inventory-followup.md)
and [route review](../reports/discovery/2026-12-26-inventory-route-review.md).
Keep the trailing comma in the IPU field list so the last column is returned.
Check the normalized request as well as the generated URL. HTML decoding a
plain URL interprets the start of `&current_page` as `&curren`, corrupting
both the language and page parameters. Decode entities only in HTML context.
The [hosted run](https://github.com/dlq/parliament-streams/actions/runs/52002580909)
showed missing names. Rechecking the corrected request locally returned
all 102 expected names and websites.

An access gap counts one distinct evidence URL. It can be a shared legal
document, an institution page or a media reference. A host pause counts
each skipped URL separately. To assess impact, join `report.json` checks
by `record_ids`. Count `observed` and `unchanged_cached` as current, then
check `snapshot.json` sources for previous observations on the remaining
records. Exclude the separate IPU comparison from URL-level coverage.
A successful evidence request alone does not establish playable video.

When the number of content links drops by more than half on a large directory,
the monitor checks the full page for anchors. It accepts a navigation change
only at the same destination, with content links remaining, every missing
target accounted for and no known institution link missing from the content.
The full report also keeps South African party filters under publications
and the timestamped Panama Law 188 print summary under page drift. A change
to that summary's text will also appear there.

Jeonnam–Gwangju board posts appear in the full publication list. The filter
covers additions and label changes on individual posts only. Known institution
links and withdrawals still receive priority. Suspended hosting pages and HTML
returned for PDF URLs are priority access gaps.

Keep dated reports intact when correcting a route. In the maintained inventory,
use `superseded_service_urls` for the exact historical register reference and
add the verified replacement to `primary_urls`. For dated service reviews,
`review_route_replacements` maps an exact old URL on one body to its verified
replacement, preserving the institution or media purpose. A null value retires
that route for that body. Document the reason in the review report. Separately
published IPU addresses stay available for comparison even when a reviewed
replacement takes their place on the site and in scheduled checks.

The next run restores a snapshot from the preceding successful default-branch
run's artifact. This avoids depending on an Actions cache that could expire
between monthly checks. Failed, partial or unparseable sources retain their last
successful observations; they cannot produce a false disappearance. Without a
retained baseline, the report explicitly identifies the first-run limitation:
page observations establish a new baseline, while the current national directory
can still be compared with the canonical inventory and retained identity crosswalk.

Run the same live check locally:

```sh
make inventory-review
```

The target uses an existing local `snapshot.json` as its previous baseline when
available. To compare with a downloaded Actions artifact instead:

```sh
uv run --locked python tools/check_legislature_inventory.py \
  --baseline /path/to/downloaded/snapshot.json \
  --output-dir reports/automated/legislature-inventory \
  --timeout 15 --workers 6 --budget-seconds 2400
```

Transient reports are review evidence rather than canonical data. After deciding
a proposal, update the inventory with dated official evidence, preserve historical
identities and exclusions. Record the finding's ID, `accepted` or `dismissed`
decision, review date and evidence note in
`data/discovery/inventory-review-decisions.json`. Pending proposals are retained
in subsequent snapshots until they are resolved by a reviewed canonical update
or an explicit decision; simply observing an unchanged page does not dismiss
them. Current access gaps clear when a source recovers. Then run:

```sh
make institution-inventory-validate site-data
```

Review and commit the resulting change through the normal process. The monthly
workflow has read access to contents and earlier Actions artifacts plus permission
to maintain its review issue. It cannot push inventory or public-page changes.
Its live network check is deliberately separate from `make verify`.
`make inventory-review-validate` checks source planning and the decision journal
offline; it runs in `make verify`, CI and before the monthly collection.

Research pages can contain third-party credentials in embedded URLs, including
map-provider keys. Retained evidence redacts these values while preserving the
public page URL and useful institutional references. `make research-secrets-check`
scans tracked text offline and reports only credential types, file names and line
numbers. It runs in `make verify`, CI and the monthly preflight. The monthly
workflow also scans every generated report before publishing an issue, summary
contents or artifact. A failed or unavailable scan withholds those outputs and
the next comparison baseline, and records an explicit warning in the step summary.

For a newly reviewed national chamber, record the explicit
`external_ids.ipu_chamber_code` and `external_ids.ipu_country_code` so later checks
can match it without rewriting a dated research report. Where verified, current
`ipu_suspended`, `ipu_structure` and `ipu_parliament_name` values record changes
from the retained crosswalk. These fields, names, aliases and
`source_published_institution_urls` require reviewed evidence; a reported IPU
difference does not update them automatically.

## Scheduled Candidate Discovery

The monthly `Candidate Discovery` workflow builds its inputs with
`tools/build_discovery_targets.py`. It combines the fixed Tier 1/Tier 2
watchlists with all eligible inventory identities, exact historical service
references, explicit routes in individual service-review reports and every
current catalogue official page. Shared URLs are fetched once while retaining
all linked institution IDs. Published sources outside the 71 country groups use
a supplemental catalogue bucket; they are not silently omitted or assigned a
new democracy tier.

The plan records every eligible ID as having ordinary page routes or an explicit
source gap. On 24 October, 938 of 940 have such routes; Ngäbe–Buglé's General
Congress and Sri Lanka's North Central Provincial Council retain only document
references, not a maintained institutional viewing page. Planning coverage does
not mean that every route loaded or every player decoded.

Static checks revisit known manifests and inspect official-page HTML; Chromium
checks capture player-loaded HLS/DASH requests and rendered links/media elements.
Both paths can identify unverified viewing pages, video archives, YouTube
channels, recordings and programme sources. Page observations do not certify
target ownership, legislative content, playback, programme mapping,
accessibility or rights; media is not played to certify these leads.
Each of three static batches has
a 360-second network budget; the browser phase has 1,800 seconds. The monthly
run removes the old four-page-per-country cap. Work ordering rotates by month
so budget exhaustion does not continually omit the same tail. Unattempted URLs,
page caps and the ten-manifest-per-page limit remain explicit in the evidence.
The browser retains at most 100 link/media observations per page; classification
retains at most 20 page leads per page. Cap omissions remain visible. The findings
report distinguishes format-checked manifests from unverified page leads and
deduplicates them against the relevant published routes and reviewed decisions.
Neither class is source-wide playback, accessibility, EPG or rights certification.

Generated plans, network results and findings are retained in
`reports/automated/candidate-discovery/`. Network evidence is sanitized before
summarization and scanned before issues, step summaries or artifacts are
published. A failed or unavailable scan withholds those outputs. Run the offline
plan and snapshot preflights with:

```sh
make discovery-plan-validate service-baseline-check site-data-check
```

The baseline check reconciles the saved eligible-ID/service-report snapshot
against the current catalogue and the individual reviews explicitly listed in
`data/discovery/service-review-inputs.json`. To make a reviewed report a maintained
input, add its repository-relative JSON path to the registry's sorted, unique
`reports` list. Missing, malformed or unsafe registered inputs fail the offline
checks. An unlisted report remains evidence without changing discovery planning
or the public snapshot. See the [report role guide](../reports/README.md).
It checks consistency; it never requires or infers that every validation
dimension is complete. After reviewing new evidence or promoting a service,
regenerate both the baseline and public institution snapshot:

```sh
uv run --locked python -m tools.build_institution_service_baseline --reviewed-on YYYY-MM-DD
make site-data
```

The public legislature evidence disclosures include each source follow-up's
date, scope, unresolved findings and report link. Dated `catalogue_crosswalk`
objects take precedence over the historical service register for newly published
exact identities. A parent's catalogue match or source notes do not propagate to
its chambers.

Treat every `review` finding as research intake, not as an approved source.
Confirm the intended legislature, official provenance and stated viewing scope.
For direct feeds, also verify endpoint stability. Record schedule behavior,
accessibility evidence and rights posture, then create a candidate record. Scheduled discovery does not
edit `data/channels.json` or `candidates/`.

Keep deliberately reviewed manifest outcomes in
`data/discovery/reviewed-manifests.json`, and reviewed page-lead outcomes in the
separate `data/discovery/reviewed-page-leads.json`. Both ledgers use the same
decision fields: `country`, exactly one of `url`/`url_prefix`, `disposition`,
`reviewed_on`, `reason` and evidence URLs. The document has
`decision_version: 1` and a `decisions` list. Existing dispositions cover
event-specific, insecure legacy, out-of-scope and third-party sources; page
leads also support `not_legislative_content` and
`not_a_viewing_or_programme_source`. Use these only for evidence-backed decisions.
The monthly report retains matching findings as reviewed rather than repeatedly
opening the same work. A disposition does not publish a new source.

The workflow mirrors the current findings into one persistent
`candidate-discovery` issue so the queue remains visible after artifacts expire.
Reruns update that issue rather than creating duplicates. A zero-finding run
with unchecked or capped work preserves the existing issue; incomplete scanning
must not be described as a clean review. The issue shows the first 50 review
rows and the Actions summary the first 20; the artifact retains the complete
bounded findings and coverage report.

The daily catalogue audit separately opens one `stream-regression` issue for
each newly degraded `always_on` stream and closes it only when the health diff
records `status: ok`. A warning, skipped/error result or missing baseline does
not establish recovery. A `schedule-regression` issue opens after three
consecutive source errors and closes only on that source's `status: ok` parsed
result. An empty result or reset failure counter does not close an existing
alert. Event-based sources, isolated EPG failures, blocked supporting links and
browser-only findings remain documented without being treated as always-on
stream regressions.
CodeQL and Dependabot continue to use their native alerts and pull requests.

The watchlist itself requires maintenance. General web search, new official
sites, renamed institutions, and entirely new player surfaces cannot be
discovered reliably from a closed set of URLs. Update the target files when
manual research identifies a better official page.

### United States Candidate Inventory

`data/discovery/us-legislatures.json` is the canonical research inventory for
U.S. expansion. It contains six federal floor, committee, API, and broadcaster
candidates plus exactly one record for each of the 50 state legislatures. The
inventory is a historical research intake list rather than a set of
catalogue-ready channel records. The reconciled eligible state/chamber records
and their maintained routes in `data/discovery/institutions.json` now feed the
monthly discovery plan; the older intake file is not a second independent census.

Validate it directly or through `make verify`:

```sh
uv run python tools/validate_us_candidates.py
```

The validator enforces unique candidate IDs, complete and unique 50-state
postal-code coverage, schema-valid official URLs, and stronger evidence for
records labelled `verified_official_video_surface`. That label means an
official legislature or authorized provider documents legislative video. It
does not establish a permanent channel identity, an open HLS/DASH endpoint,
embeddability, or permission to redistribute.

When researching a state, update its official, video, schedule, evidence, and
notes fields. Promote work into `candidates/` only after a distinct stable
channel or supportable official-page record has emerged and the normal
identity, technical, accessibility, schedule, and rights review can begin. The
initial priorities and scope boundaries are recorded in
`reports/us-federal-state-candidates-2026-08-24.md`.

## Complete Verification

```sh
make verify
```

The verification target checks JSON syntax, schema and cross-record rules,
generated-data drift, Ruff formatting and linting, strict mypy, Python
compilation, unit and branch coverage, HTML validity, Axe results, responsive
browser behavior, and keyboard/accessibility assertions.

## Cached Wikidata Research

Use `tools/wikidata_research.py` for new research batches rather than issuing
independent requests from each script. For example:

```sh
uv run python tools/wikidata_research.py \
  '{"action":"wbsearchentities","search":"Ålands lagting","language":"sv","uselang":"en","limit":3}'
```

The ignored `.cache/wikidata/` directory retains successful search responses,
including empty results, for 24 hours and entity responses for seven days.
A cache hit makes no network request, even during a service cooldown. Retained
successful search evidence can be imported with `WikidataClient.import_search`;
these entries identify the source report and their narrower retained-field scope.
Do not import failed searches as empty results. An empty result still requires
alias research and is not evidence that the institution has no item.

A shared file lock serializes batches. Normal requests are spaced three seconds
apart. Transient HTTP/service, network and API errors (including HTTP-200 `maxlag`) persist an
increasing cooldown: 60 seconds, 120, 240 and so on, capped at one hour. A longer
`Retry-After`, including an HTTP date, takes precedence. Authentication/access
blocks receive at least a one-day hold; do not work around them. Success resets
the failure streak. Cache files retain their original fetch/expiry dates.

The CLI makes one attempt and exits with status 75 when cooling down. Python
callers catch `Cooldown` and use its `seconds` field to defer the next attempt;
keep long waits outside blocking UI/tool calls. Reuse the same cache directory
across batches so restarting research does not reset the cooldown. `maxlag=5`
and normal TLS remain enabled. Cache evidence is not independent verification
of institutional identity, legislative authority, playback or reuse permission.

Rejected query parameters and other ordinary client errors return CLI status 2, with three-second request spacing but no service-failure increment. Correct those queries before retrying; genuine cooldowns return status75. Error messages go to stderr, keeping successful JSON output parseable.
