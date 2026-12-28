import contextlib
import io
import json
import tempfile
import unittest
from datetime import UTC, datetime
from http.client import HTTPConnection, RemoteDisconnected
from pathlib import Path
from unittest.mock import MagicMock, patch

from parliament_streams import healthcheck
from parliament_streams.scrapers import __main__ as scraper_cli
from parliament_streams.scrapers import (
    cpac,
    ebs,
    european_parliament,
    italian_senate,
    new_zealand_parliament,
    ontario_calendar,
    portugal_agenda,
    quebec_webdiffusion,
    uk_parliament,
    un_webtv,
)
from parliament_streams.scrapers.common import clean_html, normalized_events, parse_iso


class ParserTests(unittest.TestCase):
    def test_normalized_events_deduplicate_and_classify_status(self):
        now = datetime(2026, 8, 24, 12, tzinfo=UTC)
        events = normalized_events(
            "channel",
            [
                {
                    "start": datetime(2026, 8, 24, 11, tzinfo=UTC),
                    "end": datetime(2026, 8, 24, 13, tzinfo=UTC),
                    "title": "Plenary",
                    "event_id": "official-1",
                },
                {
                    "start": datetime(2026, 8, 24, 11, tzinfo=UTC),
                    "end": datetime(2026, 8, 24, 13, tzinfo=UTC),
                    "title": "Plenary",
                    "event_id": "official-1",
                },
                {
                    "start": datetime(2026, 8, 25, 11, tzinfo=UTC),
                    "title": "Committee",
                    "status": "Cancelled",
                },
            ],
            now,
            source_timezone="Europe/London",
        )

        self.assertEqual(len(events), 2)
        self.assertEqual(events[0]["identifier_kind"], "official")
        self.assertEqual(events[0]["status"], "live")
        self.assertEqual(events[0]["end"], "2026-08-24T13:00:00Z")
        self.assertEqual(events[1]["identifier_kind"], "generated")
        self.assertEqual(events[1]["status"], "cancelled")
        self.assertEqual(events[1]["source_timezone"], "Europe/London")

    def test_un_webtv_parser_uses_live_and_coming_up_sections(self):
        html = """
        <h6>Live Now</h6>
        <div class="d-none mediaun-timezone" data-nid="live-1">2026-08-24T13:00:00-04:00</div>
        <h4><a href="/en/asset/live/one"><div class="media-asset__title">
        <div class="field__item">Security Council meeting</div></div></a></h4>
        <div class="view-display--attachment-coming-up">
        <h6>Coming Up</h6>
        <div class="d-none mediaun-timezone" data-nid="next-1">2026-08-24T14:30:00-04:00</div>
        <h4><a href="/en/asset/next/one"><div class="media-asset__title">
        <div class="field__item">General Assembly briefing</div></div></a></h4>
        """
        parsed = un_webtv.parse(html, now=datetime(2026, 8, 24, 17, 30, tzinfo=UTC))["un-web-tv"]
        self.assertEqual(parsed["current_event_title"], "Security Council meeting")
        self.assertEqual(parsed["current_event_status"], "Live now")
        self.assertEqual(parsed["current_event_id"], "live-1")
        self.assertEqual(parsed["current_event_start"], "2026-08-24T17:00:00Z")
        self.assertEqual(parsed["next_event_title"], "General Assembly briefing")
        self.assertEqual(parsed["next_event_start"], "2026-08-24T18:30:00Z")
        self.assertEqual(parsed["next_event_url"], "https://webtv.un.org/en/asset/next/one")

        request = un_webtv.request_specs(datetime(2026, 8, 25, 2, tzinfo=UTC))[0]
        self.assertTrue(request["url"].endswith("/2026-08-24"))

        empty = '<p>There are no results.</p><div class="view-display--attachment-coming-up"></div>'
        self.assertEqual(un_webtv.parse(empty), {})
        with self.assertRaisesRegex(ValueError, "explicit empty state"):
            un_webtv.parse(empty.replace("There are no results.", "Service unavailable"))

    def test_italian_senate_json_schedule(self):
        payload = json.dumps(
            [
                {
                    "title": "Seduta di Assemblea n. 448",
                    "field_date": "13:00",
                    "field_channel_id": "13440",
                    "field_vevent_channel": "WebTV1",
                },
                {
                    "title": "Commissione Affari costituzionali",
                    "field_date": "15.30",
                    "field_channel_id": "13440",
                    "field_vevent_channel": "WebTV1",
                },
            ]
        )
        parsed = italian_senate.parse(
            payload,
            "[]",
            "[]",
            now=datetime(2026, 8, 17, 10, tzinfo=UTC),
        )
        schedule = parsed["italy-senate"]
        self.assertIsNone(schedule["current_event_title"])
        self.assertEqual(schedule["next_event_title"], "Seduta di Assemblea n. 448")
        self.assertEqual(schedule["next_event_start"], "2026-08-17T11:00:00Z")
        self.assertEqual(len(schedule["events"]), 2)
        self.assertTrue(schedule["events"][0]["id"].startswith("generated-"))

    def test_italian_senate_requests_cover_three_days(self):
        requests = italian_senate.request_specs(datetime(2026, 8, 17, 10, tzinfo=UTC))
        self.assertEqual(len(requests), 3)
        self.assertIn("field_date_value%5Bmin%5D=2026-08-17T00%3A00%3A00", requests[0]["url"])

    def test_uk_parliament_whatson_calendar(self):
        requests = uk_parliament.request_specs(datetime(2026, 8, 19, 12, tzinfo=UTC))
        self.assertEqual(len(requests), 1)
        self.assertIn("startDate=2026-08-19", requests[0]["url"])
        self.assertIn("endDate=2026-09-19", requests[0]["url"])

        payload = json.dumps(
            [
                {
                    "StartDate": "2026-09-01T00:00:00",
                    "StartTime": "14:30",
                    "Description": "Foreign, Commonwealth and Development",
                    "Type": "Main Chamber",
                    "House": "Commons",
                    "Category": "Oral questions",
                    "CancelledDate": None,
                },
                {
                    "StartDate": "2026-09-01T00:00:00",
                    "StartTime": "15:45",
                    "Description": None,
                    "Type": "Select & Joint Committees",
                    "House": "Lords",
                    "Category": "Private Meeting",
                    "Committee": {"Description": "Private committee"},
                    "CancelledDate": None,
                },
                {
                    "StartDate": "2026-09-02T00:00:00",
                    "StartTime": "",
                    "Description": "Untimed chamber item",
                    "Type": "Main Chamber",
                    "House": "Commons",
                    "Category": "Legislation",
                    "CancelledDate": None,
                },
                {
                    "StartDate": "2026-09-02T00:00:00",
                    "StartTime": "10:30",
                    "Description": None,
                    "Type": "Select & Joint Committees",
                    "House": "Lords",
                    "Category": "Oral evidence",
                    "Committee": {"Description": "Domestic Abuse Act 2021 Committee"},
                    "CancelledDate": None,
                },
            ]
        )
        parsed = uk_parliament.parse(payload, now=datetime(2026, 8, 31, 12, tzinfo=UTC))[
            "uk-parliament-youtube"
        ]
        self.assertIsNone(parsed["current_event_title"])
        self.assertEqual(
            parsed["next_event_title"],
            "Commons - Main Chamber: Foreign, Commonwealth and Development",
        )
        self.assertEqual(parsed["next_event_start"], "2026-09-01T13:30:00Z")

    def test_portugal_open_data_agenda(self):
        payload = json.dumps(
            [
                {
                    "EventStartDate": "18/08/2026",
                    "EventStartTime": "10:00:00",
                    "Section": "Plenário",
                    "Title": "Reunião Plenária",
                },
                {
                    "EventStartDate": "18/08/2026",
                    "EventStartTime": "14:30:00",
                    "Section": "Comissões Parlamentares",
                    "Title": "Comissão de Assuntos Europeus",
                },
                {
                    "EventStartDate": "18/08/2026",
                    "EventStartTime": None,
                    "Section": "Grupos Parlamentares",
                    "Title": "Not a broadcast schedule",
                },
            ]
        )
        schedule = portugal_agenda.parse(payload, now=datetime(2026, 8, 17, 12, tzinfo=UTC))[
            "portugal-artv"
        ]
        self.assertIsNone(schedule["current_event_title"])
        self.assertEqual(schedule["next_event_title"], "Reunião Plenária")
        self.assertEqual(schedule["next_event_start"], "2026-08-18T09:00:00Z")

    def test_portugal_resolves_current_open_data_download(self):
        responses = {
            portugal_agenda.INDEX_URL: (
                '<a title="Pasta XVII Legislatura" href="/legislature?Path=old">XVII</a>'
                "<a href='/legislature?Path=current' title='Pasta XVIII Legislatura'>XVIII</a>"
            ),
            "https://www.parlamento.pt/legislature?Path=current": (
                '<a href="https://app.parlamento.pt/AgendaParlamentar_json.txt?token=current">'
                "JSON</a>"
            ),
            "https://app.parlamento.pt/AgendaParlamentar_json.txt?token=current": "[]",
        }

        def fetcher(spec, _timeout, _retries):
            return responses[spec["url"]]

        parsed, urls = portugal_agenda.collect(fetcher, datetime(2026, 8, 17, 12, tzinfo=UTC), 3, 0)
        self.assertEqual(parsed, {})
        self.assertEqual(
            urls[-1], "https://app.parlamento.pt/AgendaParlamentar_json.txt?token=current"
        )

    def test_common_helpers_handle_html_and_invalid_dates(self):
        self.assertEqual(
            clean_html("<strong>Hello</strong><br>world &amp; friends"), "Hello world & friends"
        )
        self.assertEqual(parse_iso("2026-08-15T12:00:00Z"), datetime(2026, 8, 15, 12, tzinfo=UTC))
        self.assertIsNone(parse_iso("not a date"))

    def test_cpac_parser_selects_current_and_next_event(self):
        html = (
            '<div data-airdate="2026-01-15T14:00:00Z">'
            '<button class="schedule-item-btn">Morning <b>committee</b></button></div>'
            '<div data-airdate="2026-01-15T16:00:00Z">'
            '<button class="schedule-item-btn">Question Period</button></div>'
        )
        result = cpac.parse(html, datetime(2026, 1, 15, 15, tzinfo=UTC))["cpac-ca"]
        self.assertEqual(result["current_event_title"], "Morning committee")
        self.assertEqual(result["next_event_title"], "Question Period")

    def test_quebec_parser_combines_live_and_upcoming_entries(self):
        live = (
            '{"d":[{"DiffusionDisponible":true,'
            '"UrlSignal":"https://example.test/canal01/live",'
            '"Titre":"Commission &amp; finances"}]}'
        )
        upcoming = '{"d":[{"Titre":"Question <b>Period</b>","Date":"16 August","Heure":"10:00"}]}'
        result = quebec_webdiffusion.parse(live, upcoming, datetime(2026, 8, 15, tzinfo=UTC))
        self.assertEqual(result["quebec-canal01"]["current_event_title"], "Commission & finances")
        self.assertIsNone(result["quebec-canal01"]["next_event_time"])
        self.assertNotIn("quebec-canal02", result)

    def test_ontario_parser_handles_event_and_empty_calendar_states(self):
        heading = (
            '<h2 id="calendar-view-heading">November 16, 2026'
            '<button aria-label="Date picker"></button></h2>'
        )
        events = (
            heading
            + """
        <div class="calendar-event-filter-item" data-event-type="tours">
          <div class="parliamentary-calendar-event" title="House tour: 9 a.m."></div>
        </div>
        <div class="calendar-event-filter-item" data-event-type="house-sitting">
          <div class="lao-pcalevent-card parliamentary-calendar-event"
               title="House in session: 10:15 a.m.">
            <div class="time">10:15 a.m.</div><div class="event-headline">House in session</div>
          </div>
        </div>
        <h2>Unrelated House heading</h2>
        """
        )
        now = datetime(2026, 11, 16, 13, tzinfo=UTC)
        schedule = ontario_calendar.parse(events, now)["ontario-house-en"]
        self.assertEqual(len(schedule["events"]), 1)
        self.assertEqual(schedule["next_event_title"], "House in session")
        self.assertEqual(schedule["next_event_start"], "2026-11-16T15:15:00Z")
        self.assertEqual(
            ontario_calendar.parse(heading + "<p>There are no events today</p>", now), {}
        )
        with self.assertRaisesRegex(ValueError, "recognizable events"):
            ontario_calendar.parse(heading + "<p>Unexpected response</p>", now)

    def test_schedule_sources_use_current_reachable_calendar_urls(self):
        self.assertEqual(
            ontario_calendar.SOURCE["url"],
            "https://www.ola.org/en/legislative-business/calendar/",
        )
        self.assertEqual(ontario_calendar.SOURCE["headers"], {})
        self.assertEqual(
            new_zealand_parliament.SOURCE["url"],
            "https://prod-win-client-home.azurewebsites.net/api/opendata/calendar/housesitting",
        )

    def test_european_parliament_parser_selects_current_and_next(self):
        payload = """{
          "pageProps": {"mediaItems": [
            {"title": "Committee", "room": "Brussels", "statusName": "LIVE",
             "EventDateStart": "2026-08-17T13:00:00Z",
             "EventDateEnd": "2026-08-17T15:00:00Z"},
            {"title": "Plenary", "room": "Strasbourg", "statusName": "UPCOMING",
             "EventDateStart": "2026-08-17T16:00:00Z",
             "EventDateEnd": "2026-08-17T18:00:00Z"}
          ]}
        }"""
        result = european_parliament.parse(payload, datetime(2026, 8, 17, 14, tzinfo=UTC))[
            "european-parliament-multimedia-centre"
        ]
        self.assertEqual(result["current_event_title"], "Committee - Brussels")
        self.assertEqual(result["next_event_title"], "Plenary - Strasbourg")

    def test_ebs_parser_selects_current_and_next(self):
        payload = """[{"programs": [
          {"startDatetime": "2026-08-17T13:00:00Z", "duration": 7200,
           "titles": [{"language": "EN", "content": "<p>Live briefing</p>"}]},
          {"startDatetime": "2026-08-17T16:00:00Z", "duration": 3600,
           "titles": [{"language": "EN", "content": "Next briefing"}]}
        ]}]"""
        result = ebs.parse(payload, datetime(2026, 8, 17, 14, tzinfo=UTC))["eu-audiovisual-ebs"]
        self.assertEqual(result["current_event_title"], "Live briefing")
        self.assertEqual(result["next_event_title"], "Next briefing")

    def test_scraper_cli_writes_json_from_saved_input(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "calendar.json"
            input_path.write_text("[]", encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(scraper_cli.main(["new-zealand-parliament", str(input_path)]), 0)
        self.assertEqual(json.loads(output.getvalue()), {})

    def test_scraper_cli_rejects_wrong_number_of_input_files(self):
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / "first.html"
            second = Path(directory) / "second.html"
            third = Path(directory) / "third.html"
            for path in (first, second, third):
                path.write_text("The House next meets on Wednesday.", encoding="utf-8")
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                scraper_cli.main(["cpac", str(first), str(second)])
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                scraper_cli.main(["quebec-webdiffusion", str(first), str(second), str(third)])


class HealthcheckTests(unittest.TestCase):
    def test_fetch_once_encodes_international_urls_for_http(self):
        urls = [
            (
                "https://www.parlament.gov.rs/преноси/архива.2082.html",
                "https://www.parlament.gov.rs/"
                "%D0%BF%D1%80%D0%B5%D0%BD%D0%BE%D1%81%D0%B8/"
                "%D0%B0%D1%80%D1%85%D0%B8%D0%B2%D0%B0.2082.html",
            ),
            (
                "https://例え.テスト:8443/議会?q=råd&next=%2Fwatch%3Fx%3D1#章",
                "https://xn--r8jz45g.xn--zckzah:8443/%E8%AD%B0%E4%BC%9A"
                "?q=r%C3%A5d&next=%2Fwatch%3Fx%3D1#%E7%AB%A0",
            ),
            (
                "http://[::1]:8080/議会?next=%2Fwatch+now",
                "http://[::1]:8080/%E8%AD%B0%E4%BC%9A?next=%2Fwatch+now",
            ),
            (
                "https://例え.テスト/a?x[]=1&signature=A%2BB#章",
                "https://xn--r8jz45g.xn--zckzah/a?x[]=1&signature=A%2BB#%E7%AB%A0",
            ),
        ]
        for original, encoded in urls:
            with self.subTest(url=original):

                def open_request(request, *, timeout, expected=encoded):
                    # Exercise the real HTTP request encoder without opening a socket.
                    connection = HTTPConnection(request.host)
                    try:
                        connection.putrequest(request.get_method(), request.selector)
                    finally:
                        connection.close()
                    self.assertEqual(request.full_url, expected)
                    response = MagicMock()
                    response.__enter__.return_value = response
                    response.status = 200
                    response.headers = {"Content-Type": "text/html"}
                    response.read.return_value = b"proceedings"
                    response.geturl.return_value = expected
                    return response

                with patch.object(healthcheck, "urlopen", side_effect=open_request):
                    result = healthcheck._fetch_once(original, timeout=1)
                self.assertEqual(result[0], 200)
                self.assertEqual(result[3], encoded)

    def test_fetch_once_preserves_already_encoded_urls(self):
        for url in [
            "https://example.test/%D0%BF?next=%2Fwatch%3Fx%3D1+now&x=1",
            "https://example.test/a?x[]=1&signature=A%2BB",
            "https://example.test/a?",
        ]:
            with self.subTest(url=url), patch.object(healthcheck, "urlopen") as open_request:
                healthcheck._fetch_once(url, timeout=1)
            self.assertEqual(open_request.call_args.args[0].full_url, url)

    def test_fetch_once_does_not_hide_response_processing_errors(self):
        response = MagicMock()
        response.status = 200
        with (
            patch.object(healthcheck, "urlopen", return_value=response),
            patch.object(healthcheck, "_response_headers", side_effect=ValueError("bug")),
            self.assertRaisesRegex(ValueError, "bug"),
        ):
            healthcheck._fetch_once("https://example.test", timeout=1)

    def test_healthcheck_retains_other_results_when_one_url_is_invalid(self):
        channels = [
            {"id": "invalid", "source_type": "official_page", "official_url": "https://[bad"},
            {"id": "valid", "source_type": "official_page", "official_url": "https://example.test"},
        ]
        response = MagicMock()
        response.__enter__.return_value = response
        response.status = 200
        response.headers = {}
        response.read.return_value = b"proceedings"
        response.geturl.return_value = "https://example.test"
        with (
            patch.object(healthcheck, "load_catalogue", return_value={"channels": channels}),
            patch.object(healthcheck, "urlopen", return_value=response),
        ):
            report = healthcheck.run_healthcheck(Path("unused.json"), 1, 0, workers=2)
        self.assertEqual(report["total"], 2)
        self.assertEqual(report["counts"], {"error": 1, "ok": 1})
        self.assertIn("Invalid IPv6 URL", report["results"][0]["note"])

    def test_fetch_once_records_redirect_encoding_failures(self):
        with patch.object(
            healthcheck,
            "urlopen",
            side_effect=UnicodeEncodeError("ascii", "GET /議会", 5, 7, "not ASCII"),
        ):
            result = healthcheck._fetch_once("https://example.test", timeout=1)
        self.assertIsNone(result[0])
        self.assertIn(b"ascii", result[2])

    def test_fetch_once_reads_successful_response(self):
        class Response:
            status = 200
            headers = {"Content-Type": "text/plain"}

            def read(self, _limit):
                return b"ok"

            def geturl(self):
                return "https://example.test/final"

            def __enter__(self):
                return self

            def __exit__(self, *_args):
                return False

        with patch.object(healthcheck, "urlopen", return_value=Response()):
            result = healthcheck._fetch_once("https://example.test", timeout=1)
        self.assertEqual(
            result, (200, {"content-type": "text/plain"}, b"ok", "https://example.test/final")
        )

    def test_fetch_once_records_remote_disconnect(self):
        with patch.object(
            healthcheck,
            "urlopen",
            side_effect=RemoteDisconnected("Remote end closed connection without response"),
        ):
            result = healthcheck._fetch_once("https://example.test", timeout=1)
        self.assertEqual(result[0], None)
        self.assertEqual(result[1], {})
        self.assertIn(b"Remote end closed connection", result[2])
        self.assertEqual(result[3], None)

    def test_fetch_retries_http_errors(self):
        response = (200, {"content-type": "text/plain"}, b"ok", "https://example.test")
        with (
            patch.object(
                healthcheck,
                "_fetch_once",
                side_effect=[(404, {}, b"transient redirect miss", None), response],
            ),
            patch.object(healthcheck.time, "sleep") as sleep,
        ):
            result = healthcheck.fetch_url("https://example.test", timeout=1, retries=1)
        self.assertEqual(result, (*response, 2))
        sleep.assert_called_once_with(0.5)

    def test_direct_hls_checks_a_sample_variant(self):
        channel = {
            "id": "sample",
            "source_type": "direct_hls",
            "source_kind": "official_vendor_hls",
            "availability": "always_on",
            "stability_risk": "low",
            "playback_url": "https://example.test/master.m3u8",
        }
        master = b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1\nvariant.m3u8\n"
        variant = b"#EXTM3U\n#EXTINF:6,\nsegment.ts\n"
        with patch.object(
            healthcheck,
            "fetch_url",
            side_effect=[
                (
                    200,
                    {"content-type": "application/vnd.apple.mpegurl"},
                    master,
                    channel["playback_url"],
                    1,
                ),
                (
                    200,
                    {"content-type": "application/vnd.apple.mpegurl"},
                    variant,
                    "https://example.test/variant.m3u8",
                    1,
                ),
            ],
        ):
            result = healthcheck.check_channel(channel, timeout=1, retries=0)
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["source_kind"], "official_vendor_hls")
        self.assertEqual(result["availability"], "always_on")
        self.assertEqual(result["stability_risk"], "low")
        self.assertEqual(result["hls_variant_count"], 1)
        self.assertTrue(result["sample_variant"]["looks_like_hls"])

    def test_hls_secondary_failures_are_visible_even_when_first_variant_works(self):
        master = b"""#EXTM3U
#EXT-X-STREAM-INF:BANDWIDTH=1428000,RESOLUTION=1280x720
high.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=978000,RESOLUTION=864x486
low.m3u8?session=private
#EXT-X-STREAM-INF:BANDWIDTH=878000,RESOLUTION=640x360
https://cdn.test/other.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=478000,RESOLUTION=512x288
last.m3u8
"""
        base = "https://example.test/live/master.m3u8"
        with patch.object(
            healthcheck,
            "fetch_url",
            side_effect=[
                (200, {}, b"#EXTM3U\n#EXTINF:6,\nvideo.ts", None, 1),
                (404, {}, b"missing", None, 2),
                (200, {}, b"<html>unavailable</html>", None, 1),
                (None, {}, b"timeout", None, 2),
            ],
        ) as fetch:
            result = healthcheck._check_hls(master, base, 12, 1)
        self.assertEqual(result["status"], "warning")
        self.assertEqual(result["hls_variants_failed"], 3)
        self.assertEqual(result["hls_variants_unchecked"], 0)
        self.assertEqual(result["sample_variant"]["status"], "ok")
        self.assertEqual(
            [(v["resolution"], v["http_status"]) for v in result["hls_variants"]],
            [("1280x720", 200), ("864x486", 404), ("640x360", 200), ("512x288", None)],
        )
        self.assertEqual(
            fetch.call_args_list[1].args,
            ("https://example.test/live/low.m3u8?session=private", 12, 1),
        )
        self.assertNotIn("private", json.dumps(result))

    def test_hls_probes_are_bounded_and_deduplicated(self):
        tag = b"#EXT-X-STREAM-INF:BANDWIDTH=1\n"
        base = "https://example.test/live/master.m3u8"
        master = b"#EXTM3U\n" + tag + b"one\n" + tag + b"./one\n" + tag + b"two\n"
        with (
            patch.object(healthcheck, "MAX_HLS_VARIANTS", 1),
            patch.object(
                healthcheck, "fetch_url", return_value=(200, {}, b"#EXTM3U", None, 1)
            ) as fetch,
        ):
            result = healthcheck._check_hls(master, base, 1, 0)
        fetch.assert_called_once_with("https://example.test/live/one", 1, 0)
        self.assertEqual(result["hls_variant_count"], 3)
        self.assertEqual(result["hls_variants_unchecked"], 1)
        self.assertEqual(result["status"], "warning")

    def test_hls_never_fetches_segments_or_invalid_variant_uris(self):
        base = "https://example.test/master.m3u8"
        tag = b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1\n"
        with patch.object(healthcheck, "fetch_url") as fetch:
            media = healthcheck._check_hls(b"#EXTM3U\n#EXTINF:6,\nvideo.ts", base, 1, 0)
            self.assertEqual(media["status"], "ok")
            for uri in (b"", b"file:///bad", b"https://[", b"#EXT-X-ENDLIST"):
                with self.subTest(uri=uri):
                    result = healthcheck._check_hls(tag + uri, base, 1, 0)
                    self.assertEqual(result["status"], "warning")
                    self.assertEqual(result["hls_variants"][0]["status"], "invalid_uri")
            fetch.assert_not_called()

    def test_healthcheck_covers_skip_error_and_success_states(self):
        skipped = {"id": "skipped", "source_type": "official_page", "official_url": None}
        self.assertEqual(healthcheck.check_channel(skipped, 1, 0)["status"], "skipped")

        broken = {
            "id": "broken",
            "source_type": "official_page",
            "official_url": "https://example.test",
        }
        with patch.object(healthcheck, "fetch_url", return_value=(None, {}, b"timeout", None, 2)):
            self.assertEqual(healthcheck.check_channel(broken, 1, 1)["status"], "error")

        with patch.object(healthcheck, "fetch_url", return_value=(404, {}, b"missing", None, 1)):
            self.assertEqual(healthcheck.check_channel(broken, 1, 0)["note"], "HTTP 404")

        hls = {
            "id": "hls",
            "source_type": "direct_hls",
            "playback_url": "https://example.test/live.m3u8",
        }
        with patch.object(
            healthcheck,
            "fetch_url",
            return_value=(200, {}, b"not a manifest", hls["playback_url"], 1),
        ):
            self.assertEqual(healthcheck.check_channel(hls, 1, 0)["status"], "warning")

        dash = {
            "id": "dash",
            "source_type": "direct_dash",
            "playback_url": "https://example.test/live.mpd",
        }
        with patch.object(
            healthcheck,
            "fetch_url",
            return_value=(200, {}, b"not an MPD", dash["playback_url"], 1),
        ):
            self.assertEqual(healthcheck.check_channel(dash, 1, 0)["status"], "warning")

        with patch.object(
            healthcheck,
            "fetch_url",
            return_value=(200, {}, b"<MPD></MPD>", dash["playback_url"], 1),
        ):
            self.assertEqual(healthcheck.check_channel(dash, 1, 0)["status"], "ok")

        with patch.object(
            healthcheck,
            "fetch_url",
            return_value=(200, {}, b"page", broken["official_url"], 1),
        ):
            self.assertEqual(healthcheck.check_channel(broken, 1, 0)["status"], "ok")

    def test_run_healthcheck_rejects_unknown_ids(self):
        with self.assertRaisesRegex(ValueError, "Unknown catalogue ids: missing"):
            healthcheck.run_healthcheck(Path("data/channels.json"), 1, 0, {"missing"})

    def test_healthcheck_cli_writes_report(self):
        report = {"counts": {}, "results": [], "checked_at": "2026-01-15T00:00:00Z"}
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "health.json"
            with patch.object(healthcheck, "run_healthcheck", return_value=report):
                self.assertEqual(healthcheck.main(["--output", str(output_path)]), 0)
            self.assertIn('"counts": {}', output_path.read_text(encoding="utf-8"))

    def test_healthcheck_cli_handles_errors_and_writes_stdout(self):
        error_report = {"counts": {"error": 1}, "results": [], "checked_at": "2026-01-15T00:00:00Z"}
        output = io.StringIO()
        with (
            patch.object(healthcheck, "run_healthcheck", return_value=error_report),
            contextlib.redirect_stdout(output),
        ):
            self.assertEqual(healthcheck.main([]), 1)
        self.assertIn('"error": 1', output.getvalue())

        with (
            patch.object(
                healthcheck,
                "run_healthcheck",
                side_effect=ValueError("Unknown catalogue ids: missing"),
            ),
            contextlib.redirect_stderr(io.StringIO()),
            self.assertRaises(SystemExit),
        ):
            healthcheck.main([])
