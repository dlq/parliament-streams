# Discovery registers

`institutions.json` is the current institution/authority crosswalk for the fixed
71-country research baseline. Start the next institution-level work from this
file, rather than assuming the older 652-body service cohort is the complete list.

This is the **Legislature inventory**. The **Stream catalogue** is maintained
separately in [channels.json](../channels.json). An eligible inventory identity
may have no viewing source, and one institution may have several catalogue
records. The [data guide](../README.md) explains the supporting files and ledgers.

The [service baseline and queue](../../reports/discovery/2026-10-25-institution-service-baseline.md)
now reconcile all 940 eligible identity records with exact catalogue matches,
the earlier service evidence and new individual source follow-ups. Keep a new
review keyed to the exact inventory ID, with dated source observations and
separate per-use rights. Parent or jurisdiction coverage must not be copied into
a chamber. A partial source review is not complete media/EPG/rights validation.

The register contains eligible institutions, exclusions, specific legal holds and
historical predecessors. Its rows have different grains: umbrella legislatures,
chambers, constitutional formations and retained research entries. **The row total
is not a count of jurisdictions, parliaments or usable broadcasts.**

- `country_reconciliations` accounts for every target country and its known holds.
- `original_scope_decision_crosswalk` resolves the original 19 named questions.
- `identity_alias_crosswalk` prevents duplicate unicameral institutions.
- `authority_classification_overrides` applies current decisions while preserving
  the earlier regional ledger's dated conclusions.
- `territorial_dispositions` accounts for reviewed territories without inventing
  an institution when their framework provides no separate eligible legislature.
- Each institution retains primary sources, report provenance, scope reasoning
  and relationships. Authority clearance does not promote a viewing service.

Keep a source-backed decision when changing an identity or authority status;
preserve aliases and predecessor relationships. Reconcile country and summary
counts after an edit. Run `make institution-inventory-validate`; `make verify`
also runs this check. The validator checks identities, country coverage, chamber
crosswalks, authority overrides and counts; it does not revalidate legal texts or
network services.

The public page is a generated projection of the full inventory, enriched with
exact catalogue matches, retained national-chamber/service crosswalks and
registered service reviews:

`institutions.json` + reviewed supporting inputs → `make institution-site-data`
→ [data/institutions.json](../institutions.json)
→ [Legislatures page](../../site/institutions.html).

The generated file preserves all authority statuses; the page's default filter
shows a subset. Keep aliases, relationships, exclusions and historical entries
in the maintained inventory. `make institution-site-data-check` checks the
projection for drift. Do not edit the generated script independently.

[service-review-inputs.json](service-review-inputs.json) explicitly enrolls
individual dated service reports as maintenance inputs. Its
`{"registry_version": 1, "reports": [...]}` structure uses sorted, unique
repository-relative paths under `reports/discovery/`. Add a reviewed report to
the registry when its observations should feed planning, the service baseline
and the public projection. Filename patterns do not enroll reports; missing,
unsafe or malformed registered inputs fail validation. The
[reports guide](../../reports/README.md) identifies the other retained inputs.

For an obsolete historical service-register reference, add the verified
replacement to the exact record's `primary_urls` and put the superseded
reference in `superseded_service_urls`. The monitor checks it matches that
body's dated register entry. This only retires that input to monitoring.
Keep the original report and record the reason in a
[dated review](../../reports/discovery/2026-12-26-inventory-triage.md).

The monthly `Legislature Inventory Review` GitHub Action checks the current IPU
directory and retained institutional/country evidence for proposed additions,
possible removals, other changes and access gaps. It produces review reports and
maintains one `inventory-review` issue; it does not alter this register. Successful
source observations survive a later fetch or parser failure, and a missing
previous snapshot is identified as a baseline gap. See the
[maintenance process](../../docs/catalogue-maintenance.md#monthly-legislature-inventory-review)
for evidence, retention, limitations and `make inventory-review`.
`make inventory-review-validate` checks review inputs, source planning and the
decision journal offline, and is included in CI and `make verify`.

`inventory-review-decisions.json` records human dispositions of automated findings:
each entry names its `finding_id`, `accepted` or `dismissed` decision, ISO
`reviewed_on` date and an evidence `note`. Additions, removals and authority changes
still require a source-backed edit to `institutions.json`; an accepted finding
does not apply that edit automatically. Undecided proposals remain in later
comparison snapshots, while resolved access failures clear after recovery.

`tier1.json` and `tier2.json` maintain the agreed EIU 2024 baseline, published in
2025. `us-legislatures.json` retains the earlier US discovery targets.
`reviewed-manifests.json` records source-specific manifest decisions.
`reviewed-page-leads.json` separately records human dispositions of observed
viewing, archive, channel, recording and programme-page leads. Both use
`decision_version: 1` and a `decisions` list, with `country`, exactly one of
`url`/`url_prefix`, `disposition`, `reviewed_on`, `reason` and evidence URLs per
decision. Page decisions can additionally identify `not_legislative_content` or
`not_a_viewing_or_programme_source`. A page observation does not certify official
ownership, legislative content, playback, EPG or rights; media is not played to
certify leads. Reviewed decisions suppress repeat intake, not the evidence.
No ledger entry automatically publishes a source or changes inventory membership.
These files have different roles and should not be summed as institution inventories.
See [GitHub Actions and review queues](../../docs/github-actions.md) for cadence,
caps, artifacts and the manual handoff between inventory and catalogue work.

[Readable reconciliation](../../reports/discovery/2026-10-24-inventory-reconciliation.md)
· [Public scope rule](../../docs/catalogue-scope.md)
· [Research status](../../docs/research-status.md).

The [eleven-case legal follow-up](../../reports/discovery/2026-10-24-legal-holds-review.md) records three current French exclusions and eight remaining holds. The register preserves previous authority findings and exact missing instruments; finishing a research pass does not clear unresolved legal authority.
