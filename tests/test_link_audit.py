import json
import unittest
from typing import cast
from unittest.mock import patch

from parliament_streams.inventory.identifier_checks import check_wikidata
from parliament_streams.link_audit import audit_catalogue_links, catalogue_links
from parliament_streams.models import Catalogue, FallbackCatalogue


def sample_catalogue() -> Catalogue:
    channel = {
        "id": "sample",
        "official_url": "https://example.test/official",
        "permission": {
            "evidence": [
                "https://example.test/official",
                "https://example.test/terms",
            ]
        },
        "identity_sources": [{"source": "wikidata", "url": "https://example.test/identity"}],
        "embed": {
            "url": "https://example.test/embed",
            "live_url": "https://example.test/live",
        },
    }
    return cast(Catalogue, {"channels": [channel]})


class LinkAuditTests(unittest.TestCase):
    def test_catalogue_links_deduplicates_urls_and_preserves_roles(self):
        links = catalogue_links(sample_catalogue())
        self.assertEqual(len(links), 5)
        self.assertEqual(
            links["https://example.test/official"]["roles"],
            {"official_page", "permission_evidence"},
        )
        self.assertEqual(links["https://example.test/identity"]["roles"], {"identity_wikidata"})

    def test_shared_fallbacks_and_evidence_are_checked_once(self):
        page = "https://example.test/alternative"
        shared = "https://example.test/official"
        evidence = "https://example.test/evidence"
        fallbacks = cast(
            FallbackCatalogue,
            {
                "fallbacks": [
                    {
                        "id": "a",
                        "related_channel_ids": ["sample"],
                        "official_url": page,
                        "evidence_urls": [shared, evidence],
                    },
                    {
                        "id": "b",
                        "related_channel_ids": ["other"],
                        "official_url": page,
                        "evidence_urls": [shared],
                    },
                ]
            },
        )
        with patch(
            "parliament_streams.link_audit.fetch_url", return_value=(200, {}, b"", None, 1)
        ) as fetch:
            report = audit_catalogue_links(sample_catalogue(), fallbacks)
        links = {row["url"]: row for row in report["links"]}
        self.assertEqual(fetch.call_count, 7)
        self.assertEqual(report["counts"]["links"], 7)
        self.assertEqual(links[page]["roles"], ["fallback_page"])
        self.assertEqual(
            links[shared]["roles"], ["fallback_evidence", "official_page", "permission_evidence"]
        )
        for url in (page, shared):
            self.assertEqual(links[url]["fallback_ids"], ["a", "b"])
            self.assertEqual(links[url]["channel_ids"], ["other", "sample"])
        self.assertEqual(links[evidence]["fallback_ids"], ["a"])
        self.assertEqual(links[evidence]["roles"], ["fallback_evidence"])

    def test_report_explains_failures_without_copying_response_text(self):
        responses = {
            "official": (None, b"<urlopen error timed out>", "timeout"),
            "terms": (403, b"<title>Just a moment...</title>", "browser_challenge"),
            "identity": (403, b"<title>WAF Block Page</title>", "firewall_block"),
            "embed": (403, b"Access Denied", "forbidden"),
            "live": (None, b"[SSL: CERTIFICATE_VERIFY_FAILED]", "certificate_verification"),
        }

        def fetch(url, timeout, retries):
            code, body, _ = responses[url.rsplit("/", 1)[-1]]
            return code, {}, body + b" private text", url, 1

        with patch("parliament_streams.link_audit.fetch_url", side_effect=fetch):
            report = audit_catalogue_links(sample_catalogue())
        self.assertNotIn("private text", str(report))
        for row in report["links"]:
            code, _, reason = responses[row["url"].rsplit("/", 1)[-1]]
            self.assertEqual(row["failure_reason"], reason)
            self.assertEqual(row["status"], "access_blocked" if code else "error")

    def test_wikidata_throttling_preserves_identifier_results_and_other_hosts(self):
        urls = [f"https://www.wikidata.org/wiki/Q{i}" for i in range(1, 4)]
        data = sample_catalogue()
        data["channels"][0]["identity_sources"] = [{"source": "wikidata", "url": u} for u in urls]
        entities = {"Q1": {"id": "Q1", "type": "item"}, "Q2": {"missing": ""}}

        def page(url, timeout, retries):
            return (429 if url in urls else 200), {}, b"", url, 1

        with (
            patch(
                "parliament_streams.inventory.identifier_checks.fetch_url",
                return_value=(200, {}, json.dumps({"entities": entities}).encode(), None, 1),
            ) as api,
            patch("parliament_streams.link_audit.fetch_url", side_effect=page) as fetch,
            patch("parliament_streams.link_audit.time.sleep") as delay,
        ):
            report = audit_catalogue_links(data)
        api.assert_called_once()
        delay.assert_called_once_with(1)
        self.assertEqual(fetch.call_count, 5)
        self.assertEqual(report["counts"]["reachable"], 4)
        self.assertEqual(report["counts"]["deferred"], 2)
        rows = [r for r in report["links"] if r["url"] in urls]
        self.assertEqual(
            [r["identifier_status"] for r in rows], ["confirmed", "unmatched", "unverified"]
        )
        self.assertEqual(rows[0]["failure_reason"], "rate_limited")
        self.assertEqual(rows[1]["attempts"], 0)
        self.assertIsNone(rows[1]["http_status"])

    def test_wikidata_backoff_stops_batches_on_maxlag(self):
        urls = [f"https://www.wikidata.org/wiki/Q{i}" for i in range(1, 102)]
        with (
            patch(
                "parliament_streams.inventory.identifier_checks.fetch_url",
                side_effect=[
                    (200, {}, b'{"entities":{}}', None, 1),
                    (200, {}, b'{"error":{"code":"maxlag"}}', None, 1),
                ],
            ) as fetch,
            patch("parliament_streams.inventory.identifier_checks.time.sleep") as delay,
        ):
            identifiers, paused = check_wikidata(urls, 12)
        self.assertTrue(paused)
        self.assertEqual(len(identifiers), 101)
        self.assertEqual(set(identifiers.values()), {"unverified"})
        self.assertEqual(fetch.call_count, 2)
        delay.assert_called_once_with(1)

    def test_review_tracks_consecutive_checks_without_reclassifying_http_status(self):
        def run(code, previous=None):
            with patch(
                "parliament_streams.link_audit.fetch_url", return_value=(code, {}, b"", None, 1)
            ):
                return audit_catalogue_links(sample_catalogue(), previous=previous)

        initial = run(200)
        for code, status, review in [
            (404, "not_found", "confirmed_not_found"),
            (403, "access_blocked", "repeated_access_block"),
            (None, "error", "repeated_error"),
        ]:
            failed = run(code, initial)
            self.assertEqual(failed["review_counts"], {"new_failure": 5})
            repeated = run(code, failed)
            self.assertEqual(repeated["review_counts"], {review: 5})
            self.assertEqual(repeated["counts"][status], 5)
            recovered = run(200, repeated)
            self.assertEqual(recovered["review_counts"], {"recovered": 5})
            self.assertEqual(run(code, recovered)["review_counts"], {"intermittent": 5})
        self.assertEqual(run(403, run(404))["review_counts"], {"changed_failure": 5})
        limited = run(429)
        self.assertEqual(limited["review_counts"]["deferred"], 4)
        self.assertEqual(run(404, limited)["review_counts"]["not_found"], 4)

    def test_audit_classifies_every_http_outcome(self):
        statuses = {
            "official": 200,
            "terms": 403,
            "identity": 404,
            "embed": 500,
            "live": None,
        }

        def fetch(url: str, _timeout: int, _retries: int):
            key = url.rsplit("/", maxsplit=1)[-1]
            status = statuses[key]
            return status, {"content-type": "text/html"}, b"", url, 1

        with patch("parliament_streams.link_audit.fetch_url", side_effect=fetch):
            report = audit_catalogue_links(sample_catalogue(), timeout=1, retries=0, workers=2)

        self.assertEqual(
            report["counts"],
            {
                "reachable": 1,
                "access_blocked": 1,
                "not_found": 1,
                "error": 2,
                "links": 5,
            },
        )
        self.assertEqual(
            [result["url"] for result in report["links"]],
            sorted(f"https://example.test/{name}" for name in statuses),
        )
        reachable = next(result for result in report["links"] if result["status"] == "reachable")
        self.assertEqual(reachable["response_bytes"], 0)
        self.assertEqual(
            reachable["body_sha256"],
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )
        self.assertTrue(
            all(
                result["body_sha256"] is None
                for result in report["links"]
                if result["status"] != "reachable"
            )
        )


if __name__ == "__main__":
    unittest.main()
