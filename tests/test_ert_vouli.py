import unittest
from datetime import UTC, datetime
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

from parliament_streams.catalogue import load_catalogue
from parliament_streams.iptv import render_xmltv, select_iptv_hls_channels
from parliament_streams.schedule_collection import collect_schedules
from parliament_streams.scrapers import SCRAPERS
from parliament_streams.scrapers import ert_vouli as ert

HEADER = '<link rel="canonical" href="/tv/program/vouli-tv/">'
EMPTY = HEADER + "<h4>Δεν υπάρχει καταχωρημένο πρόγραμμα</h4>"
OVERNIGHT = (
    HEADER
    + """
<article class="broadcast" id="broadcast_51"
 data-start-time="2026-10-24 23:00:00+0300" data-end-time="2026-10-25 08:55:00+0200">
 <strong class="section-title fs-lg">ΒΟΥΛΗ &amp; <em>TV</em></strong>
 <strong>Ενημέρωση</strong>
</article>"""
)
MORNING = (
    HEADER
    + """
<article class="broadcast" id="broadcast_52"
 data-start-time="2026-10-25 08:55:00+0200" data-end-time="2026-10-25 09:00:00+0200">
 <strong class="section-title">ΣΑΝ ΣΗΜΕΡΑ</strong>
</article>"""
)
NOW = datetime(2026, 10, 24, 22, tzinfo=UTC)  # Already Sunday in Athens.


class VouliGuideTests(unittest.TestCase):
    def test_overnight_clock_change_and_playlist_mapping(self):
        source = SCRAPERS["ert-vouli-tv"]
        pages = {"2026-10-24": OVERNIGHT, "2026-10-25": MORNING, "2026-10-26": EMPTY}
        with patch.dict(SCRAPERS, {"ert-vouli-tv": source}, clear=True):
            snapshot = collect_schedules(
                now=NOW, fetcher=lambda spec, *_: pages[spec["url"].split("?dt=")[1]]
            )
        channel = "greece-hellenic-parliament-tv"
        schedule = snapshot["channels"][channel]
        self.assertEqual(schedule["source_url"], ert.URL)
        self.assertEqual(schedule["current_event_title"], "ΒΟΥΛΗ & TV")
        self.assertEqual(schedule["next_event_title"], "ΣΑΝ ΣΗΜΕΡΑ")
        self.assertEqual(schedule["events"][0]["id"], "51")
        catalogue = load_catalogue(Path(__file__).resolve().parents[1] / "data/channels.json")
        self.assertIn(channel, {item["id"] for item in select_iptv_hls_channels(catalogue)})
        xml, count, skipped = render_xmltv(catalogue, snapshot)
        self.assertEqual((count, skipped), (2, 0))
        shows = ET.fromstring(xml).findall(f"programme[@channel='{channel}']")
        self.assertEqual([show.findtext("title") for show in shows], ["ΒΟΥΛΗ & TV", "ΣΑΝ ΣΗΜΕΡΑ"])
        self.assertEqual(shows[0].get("start"), "20261024200000 +0000")
        self.assertEqual(shows[0].get("stop"), "20261025065500 +0000")
        self.assertEqual(shows[1].get("start"), shows[0].get("stop"))

    def test_only_explicit_empty_pages_are_empty(self):
        self.assertEqual(ert.parse(EMPTY, EMPTY, EMPTY, now=NOW), {})
        for page in (
            HEADER,
            OVERNIGHT,
            MORNING.replace("vouli-tv", "ert1"),
            MORNING.replace("52", "51"),
            MORNING.replace("52", "unknown"),
            MORNING.replace("ΣΑΝ ΣΗΜΕΡΑ", ""),
            MORNING.replace("</article>", ""),
            MORNING.replace("09:00:00", "08:55:00"),
            MORNING.replace("+0200", "+0300"),
            MORNING.replace("data-end-time", "missing"),
        ):
            with self.subTest(page=page), self.assertRaises(ValueError):
                ert.parse(OVERNIGHT, page, EMPTY, now=NOW)
