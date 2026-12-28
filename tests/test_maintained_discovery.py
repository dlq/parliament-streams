"""Discovery plans preserve exact bodies, safe routes and explicit unchecked work."""

from __future__ import annotations

import copy
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from parliament_streams.catalogue import load_json_object
from parliament_streams.inventory.reviews import (
    ROOT,
    active_institution_urls,
    load_reviews,
    maintained_page_url,
    review_notes_by_id,
    reviewed_routes,
)
from tools.build_discovery_targets import build_targets
from tools.summarize_discovery_audit import main as summarize_main
from tools.summarize_discovery_audit import network_coverage
from tools.validate_democracy_tier_static import check_country, run


def inputs():
    inventory = {
        "scope": {"countries": ["Canada"]},
        "records": [
            {
                "id": "parent",
                "country": "Canada",
                "authority_status": "eligible_legislature",
                "primary_urls": ["https://parl.ca/"],
                "existing_catalogue_ids": ["service"],
            },
            {
                "id": "child",
                "country": "Canada",
                "authority_status": "eligible_legislature",
                "primary_urls": [],
            },
            {
                "id": "hold",
                "country": "Canada",
                "authority_status": "specific_authority_evidence_hold",
                "primary_urls": ["https://held.ca/"],
            },
        ],
    }
    catalogue = {
        "channels": [
            {
                "id": "service",
                "country_or_region": "Canada",
                "official_url": "https://parl.ca/watch",
            }
        ]
    }
    watchlists = [{"tier": "tier1", "countries": [{"country": "Canada", "results": []}]}]
    review = {
        "reviewed_on": "2026-10-24",
        "records": [
            {
                "id": "child",
                "metadata": {"institutional_url": "https://assembly.ca/"},
                "official_media": {"official_media_urls": ["https://assembly.ca/watch"]},
                "unresolved": ["Programme mapping remains unresolved."],
                "sources": [{"url": "https://unreviewed.ca/media.mp4"}],
            }
        ],
    }
    return (
        inventory,
        catalogue,
        {"eligible_bodies": []},
        watchlists,
        [("reports/discovery/review.json", review)],
    )


class MaintainedDiscoveryTests(unittest.TestCase):
    def test_safe_route_projection_excludes_documents_media_secrets_and_local_hosts(self):
        for value in [
            "https://example.org/watch.m3u8",
            "https://example.org/archive.mp4",
            "https://example.org/law.pdf",
            "https://example.org/api/events",
            "https://example.org/?token=temporary",
            "https://example.org/?key=REDACTED",
            "https://127.0.0.1/a",
            "https://user:pass@example.org/",
            "javascript:alert(1)",
        ]:
            with self.subTest(value=value):
                self.assertIsNone(maintained_page_url(value))
        self.assertEqual(
            maintained_page_url("https://example.org/watch?id=123#top"),
            "https://example.org/watch?id=123",
        )

    def test_explicit_review_routes_and_findings_do_not_spread_to_a_parent(self):
        inventory, _, _, _, reviews = inputs()
        routes = reviewed_routes(inventory, reviews)
        self.assertEqual({row["record_id"] for row in routes}, {"child"})
        self.assertEqual(
            {row["url"] for row in routes}, {"https://assembly.ca/", "https://assembly.ca/watch"}
        )
        self.assertNotIn("https://unreviewed.ca/media.mp4", json.dumps(routes))
        notes = review_notes_by_id(inventory, reviews)
        self.assertEqual(notes["child"][0]["unresolved"], ["Programme mapping remains unresolved."])
        self.assertNotIn("parent", notes)

    def test_exact_review_replacements_preserve_purpose_and_history(self):
        inventory, _, _, _, reviews = inputs()
        original = copy.deepcopy(reviews)
        child = inventory["records"][1]
        child["source_published_institution_urls"] = [
            "https://assembly.ca/",
            "https://assembly.ca/other",
        ]
        overrides = {
            "https://assembly.ca/": "https://assembly.ca/new",
            "https://assembly.ca/watch": None,
        }
        child["review_route_replacements"] = overrides
        self.assertEqual(active_institution_urls(child), ["https://assembly.ca/other"])
        self.assertIn("https://assembly.ca/", child["source_published_institution_urls"])
        routes = reviewed_routes(inventory, reviews)
        self.assertEqual(
            [(r["purpose"], r["url"]) for r in routes], [("institution", "https://assembly.ca/new")]
        )
        self.assertEqual(reviews, original)
        child["primary_urls"] = ["https://assembly.ca/current"]
        overrides["https://assembly.ca/other"] = "https://assembly.ca/current"
        self.assertEqual(reviewed_routes(inventory, reviews), routes)
        self.assertEqual(active_institution_urls(child), child["primary_urls"])
        overrides["https://assembly.ca/other"] = "https://assembly.ca/unlisted"
        with self.assertRaisesRegex(ValueError, "exact reviewed"):
            reviewed_routes(inventory, reviews)
        del overrides["https://assembly.ca/other"]
        overrides["https://assembly.ca/"] = "http://localhost/"
        with self.assertRaisesRegex(ValueError, "unsafe"):
            reviewed_routes(inventory, reviews)
        inventory["records"][1]["review_route_replacements"] = {"https://other.ca/": None}
        with self.assertRaisesRegex(ValueError, "exact reviewed"):
            reviewed_routes(inventory, reviews)

    def test_duplicate_or_held_review_identity_fails_the_offline_plan(self):
        inventory, _, _, _, reviews = inputs()
        for key in ("hold", "unknown"):
            bad = copy.deepcopy(reviews)
            bad[0][1]["records"][0]["id"] = key
            with self.assertRaisesRegex(ValueError, "noneligible"):
                reviewed_routes(inventory, bad)
        bad = copy.deepcopy(reviews)
        bad[0][1]["records"] *= 2
        with self.assertRaisesRegex(ValueError, "duplicate"):
            reviewed_routes(inventory, bad)

    def test_plan_keeps_all_eligible_identities_and_the_current_catalogue(self):
        source = inputs()
        targets, coverage = build_targets(*source, "2026-10")
        self.assertEqual(coverage["counts"]["eligible_identities"], 2)
        self.assertEqual(coverage["counts"]["identities_with_page_routes"], 2)
        self.assertEqual(coverage["counts"]["catalogue_records_with_page_routes"], 1)
        self.assertEqual(coverage["identity_source_gaps"], [])
        urls = [
            row["url"] for country in targets["tier1"]["countries"] for row in country["results"]
        ]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertNotIn("https://held.ca/", urls)
        inventory, catalogue, historical, watchlists, _ = source
        _, gaps = build_targets(inventory, catalogue, historical, watchlists, [], "2026-10")
        self.assertEqual(gaps["identity_source_gaps"], ["child"])

    def test_unknown_catalogue_jurisdiction_is_checked_in_supplemental_bucket(self):
        source = inputs()
        source[1]["channels"].append(
            {
                "id": "supranational",
                "country_or_region": "International body",
                "official_url": "https://international.org/watch",
            }
        )
        targets, coverage = build_targets(*source, "2026-10")
        self.assertIn("catalogue", targets)
        self.assertEqual(coverage["counts"]["catalogue_records_with_page_routes"], 2)

    def test_current_crosswalk_can_clear_a_historical_catalogue_association(self):
        inventory, catalogue, historical, watchlists, _ = inputs()
        inventory["records"][1]["catalogue_crosswalk"] = {"catalogue_ids": []}
        historical["eligible_bodies"] = [{"body_id": "child", "catalogue_ids": ["service"]}]
        _, coverage = build_targets(inventory, catalogue, historical, watchlists, [], "2026-10")
        source = next(
            row
            for row in coverage["sources"]
            if row["url"] == catalogue["channels"][0]["official_url"]
        )
        self.assertNotIn("child", source["record_ids"])
        self.assertIn("child", coverage["identity_source_gaps"])
        self.assertEqual(coverage["counts"]["catalogue_records_with_page_routes"], 1)

    def test_summary_uses_one_snapshot_read_for_each_evidence_file(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            url = "https://assembly.ca/watch"
            documents = {
                "static": {
                    "countries": [
                        {
                            "country": "Canada",
                            "results": [{"kind": "official_page", "url": url, "status": "page_ok"}],
                        }
                    ]
                },
                "browser": {
                    "countries": [],
                    "pages": [{"page_url": url, "page_status": 200, "validations": []}],
                },
                "coverage": {
                    "sources": [{"url": url, "record_ids": ["one"]}],
                    "identity_source_gaps": [],
                },
                "decisions": {"decision_version": 1, "decisions": []},
                "page-decisions": {"decision_version": 1, "decisions": []},
            }
            arguments = ["summarize-discovery"]
            for name, document in documents.items():
                path = root / f"{name}.json"
                path.write_text(json.dumps(document), encoding="utf-8")
                arguments.extend([f"--{name}", str(path)])
            output = root / "findings.json"
            arguments.extend(["--output", str(output)])
            with (
                patch("sys.argv", arguments),
                patch("sys.stdout", io.StringIO()),
                patch(
                    "tools.summarize_discovery_audit.load_json_object", wraps=load_json_object
                ) as load,
            ):
                self.assertEqual(summarize_main(), 0)
            for name in ("static", "browser"):
                reads = [call.args[0] for call in load.call_args_list]
                self.assertEqual(reads.count(root / f"{name}.json"), 1)
            result = load_json_object(output)
            self.assertEqual(result["coverage"]["identity_checks"][0]["static_successful_urls"], 1)

    def test_monthly_rotation_changes_order_without_dropping_targets(self):
        first, _ = build_targets(*inputs(), "2026-10")
        second, _ = build_targets(*inputs(), "2026-11")

        def urls(value):
            return [
                row["url"] for country in value["tier1"]["countries"] for row in country["results"]
            ]

        self.assertEqual(set(urls(first)), set(urls(second)))
        self.assertNotEqual(urls(first), urls(second))

    def test_budget_exhaustion_is_explicit_and_performs_no_request(self):
        country = {
            "country": "Canada",
            "results": [{"kind": "official_page", "url": "https://parl.ca/"}],
        }
        with patch("tools.validate_democracy_tier_static.check_discovery_target") as fetch:
            result = check_country(country, 12, deadline=0)
        fetch.assert_not_called()
        self.assertEqual(result["results"][0]["status"], "unattempted")
        self.assertFalse(result["has_open_hls"])

    def test_static_report_sanitizes_discovered_query_credentials(self):
        with tempfile.TemporaryDirectory() as directory:
            source, output = Path(directory) / "input.json", Path(directory) / "output.json"
            source.write_text(
                json.dumps(
                    {
                        "tier": "tier1",
                        "countries": [
                            {
                                "country": "Canada",
                                "results": [
                                    {"kind": "hls", "url": "https://cdn.example.org/live.m3u8"}
                                ],
                            }
                        ],
                    }
                )
            )
            with patch(
                "tools.validate_democracy_tier_static.check_discovery_target",
                return_value={
                    "kind": "hls",
                    "url": "https://cdn.example.org/live.m3u8?token=private-value",
                    "status": "ok",
                },
            ):
                run(source, output, 2, 1, 5)
            self.assertNotIn("private-value", output.read_text())
            self.assertIn("REDACTED", output.read_text())

    def test_actual_network_coverage_does_not_count_budget_skips_as_checked(self):
        _, coverage = build_targets(*inputs(), "2026-10")
        static = [
            {
                "countries": [
                    {
                        "results": [
                            {"url": "https://parl.ca/", "status": "page_ok"},
                            {"url": "https://assembly.ca/", "status": "unattempted"},
                            {"url": "https://assembly.ca/watch", "status": "error"},
                        ]
                    }
                ]
            }
        ]
        observed = network_coverage(coverage, static, [])
        rows = {row["record_id"]: row for row in observed["identity_checks"]}
        self.assertEqual(rows["parent"]["static_successful_urls"], 1)
        self.assertEqual(rows["child"]["static_attempted_urls"], 1)
        self.assertEqual(rows["child"]["static_successful_urls"], 0)
        self.assertEqual(observed["network_checks"]["static_unattempted"], 1)
        self.assertEqual(observed["network_checks"]["static_access_gaps"], 1)

    def test_current_plan_covers_every_published_source_and_named_eligible_identity(self):
        def load(path):
            return json.loads((ROOT / path).read_text())

        inventory = load("data/discovery/institutions.json")
        _, coverage = build_targets(
            inventory,
            load("data/channels.json"),
            load("reports/discovery/2026-10-24-current-validation-register.json"),
            [load(f"data/discovery/{tier}.json") for tier in ("tier1", "tier2")],
            load_reviews(),
            "2026-10",
        )
        eligible = {
            row["id"]
            for row in inventory["records"]
            if row["authority_status"] == "eligible_legislature"
        }
        routed = {key for row in coverage["sources"] for key in row["record_ids"]}
        self.assertEqual(routed | set(coverage["identity_source_gaps"]), eligible)
        self.assertEqual(coverage["catalogue_source_gaps"], [])
        self.assertEqual(
            coverage["counts"]["catalogue_records_with_page_routes"],
            coverage["counts"]["catalogue_records"],
        )
