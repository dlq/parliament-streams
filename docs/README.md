# Documentation

Start with the [project README](../README.md). Commands in these guides run
from the repository root unless stated otherwise.

## Current Guides

| Guide | Read it for |
| --- | --- |
| [Catalogue scope](catalogue-scope.md) | Legislative authority, exclusions and borderline institutions |
| [Architecture](architecture.md) | Canonical data, generated files and runtime responsibilities |
| [Data role guide](../data/README.md) | Canonical catalogue/inventory data, review ledgers and generated snapshots |
| [Report role guide](../reports/README.md) | Retained evidence, registered build inputs and transient Actions reports |
| [Catalogue maintenance](catalogue-maintenance.md) | Candidate intake, edits, promotions and audit commands |
| [GitHub Actions and review queues](github-actions.md) | Inventory versus catalogue checks, schedules, deployment gates and human review handoffs |
| [Operational logs and retention](logging.md) | Shared event records, artifact locations, expiry and independent-monitor setup status |
| [Development and validation](development.md) | Setup, verification and live discovery tools |
| [Naming and compatibility](naming-conventions.md) | Domain vocabulary, operation names and stable data/command interfaces |
| [Data validation and coverage](data-validation.md) | Product schemas, cross-format checks, static-type scope and coverage measurements |
| [Public site and languages](public-site.md) | Page roles, keyboard controls, schedule states, playback, deployment, localization and local previews |
| [Public Data and methods page](https://dlq.ca/parliament-streams/data.html) | Public files, supporting research data, methods, detailed guides, credits and contribution paths |
| [Public Legislatures page](https://dlq.ca/parliament-streams/institutions.html) | Working institution inventory, authority decisions, research gaps and ways to contribute evidence |
| [Help with translation](translating.md) | Phrase-level suggestions, supported locales and translation files |
| [Schedules, IPTV and XMLTV](schedules-and-iptv.md) | Structured-source priorities, collection, exports, guide eligibility and quality limits |
| [Research status and evidence](research-status.md) | Current working-tree totals, discovery coverage and report links |
| [Operational institution register](../data/discovery/README.md) | Current identities, authority decisions, exclusions and country crosswalks |
| [Rights summary](rights-summary.md) | Playback policy and unresolved permission work |
| [Source rights and permissions](source-rights-and-permissions.md) | Source-specific terms and evidence |
| [Sources and provenance](sources-and-provenance.md) | Ownership, identity and validation boundaries |
| [Permission-request drafts](permission-requests.md) | Deferred outreach preparation and historical review buckets |
| [Open-stream principles](open-stream-principles.md) | Openness and accessibility goals |
| [Search visibility](search-visibility.md) | Metadata, indexing and advocacy follow-up |

## Latest Research Handoffs

[Five structured collectors: implementation and access holds](../reports/epg/2026-10-28-structured-collector-implementation.md).

These dated reports support the current [research status](research-status.md).
Canonical records and later reviewed evidence take precedence when a report ages.

| Report | Scope |
| --- | --- |
| [29 October subnational authority recheck](../reports/discovery/2026-10-29-subnational-authority-recheck.md) | Accepted Basque exceptions, all-record evidence checks, renewed borderline frameworks and remaining legal-refresh limits |
| [28 October collector retention](../reports/epg/2026-10-28-structured-collector-retirement.md) | 21 retained collectors, nine retirements, cache/export boundaries and structured replacement discovery |
| [25 October service baseline](../reports/discovery/2026-10-25-institution-service-baseline.md) | 940 eligible identities, 222 exact matches and separate per-use metadata/media/EPG/rights questions |
| [25 October publication decisions](../reports/discovery/2026-10-25-held-source-publication-decisions.json) | 13 further official links, six chamber crosswalks and Finland evidence without duplication |
| [24 October legal follow-up](../reports/discovery/2026-10-24-legal-holds-review.md) | Three French exclusions and eight specific legal holds, retained separately from the eligible service queue |

## Historical Evidence

These are snapshots of earlier stages. Their counts, gap lists and completed
tasks are not current work queues; preserve the observations and follow the
current register and research status for next work.

| Snapshot | What it records |
| --- | --- |
| [Preserved roadmap](roadmap-history.md) | Former progress narratives and detailed backlog; the [active roadmap](../PLANS.md) governs priorities |
| [Research log](../NOTES.md) | Chronological source observations, failures and research context |
| [24 October inventory reconciliation](../reports/discovery/2026-10-24-inventory-reconciliation.md) | 71-country crosswalk and the scope/legal questions at that stage |
| [24 October publication decisions](../reports/discovery/2026-10-24-institution-publication-decisions.json) | 324 dated decisions, 13 official links, exact crosswalks and retained holds |
| [24 October service validation cohort](../reports/discovery/2026-10-24-current-validation-register.md) | Earlier 652-body cohort, then 243 catalogue sources and 23 institutional URL gaps |
| [23 October legislative priorities](../reports/discovery/2026-10-23-legislative-priority.md) | Earlier eligible-body queue and source-backed exclusions |
| [23 October provincial follow-up](../reports/discovery/2026-10-23-completion-review.md) | Four viewing services and 40 institutional routes; 78 URL gaps remained at that stage |
| [23 October Corrientes/metadata follow-up](../reports/discovery/2026-10-23-metadata-followup.md) | Two chamber links and 57 institutional routes; 118 URL gaps remained at that stage |
| [23 October metadata/stream audit](../reports/discovery/2026-10-23-eligible-metadata-stream-audit.md) | Initial per-body screening for the earlier 652 eligible bodies |
| [23 October authority-classification pass](../reports/discovery/2026-10-23-authority-completion.md) | 392 generic cases assessed and ten specific legal holds at that stage |

[Contributing](../CONTRIBUTING.md) · [Privacy](../PRIVACY.md) ·
[Security](../SECURITY.md) · [Roadmap](../PLANS.md) · [Changelog](../CHANGELOG.md)

The historical files retain their original evidence paths. Do not rewrite an
old observation as a current availability claim or delete it simply because a
later review reached a different conclusion.

## Keeping documentation current

The README is the entry point for using the project, running a checkout and
contributing. Data and methods is the public guide to outputs, research methods,
limitations and credits. Detailed commands and evidence rules belong in the
linked guides; overlap between the entry points is intentional.

Current canonical JSON and workflow code govern present behavior. Dated reports,
NOTES.md, older changelog entries and roadmap history preserve the observations
and decisions of their own time; do not silently rewrite their historical totals
or imply that every old source observation was freshly revalidated.
