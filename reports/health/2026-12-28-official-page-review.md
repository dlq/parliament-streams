# Official viewing pages, 28 December 2026

The [hosted catalogue audit](https://github.com/dlq/parliament-streams/actions/runs/52371348213)
reported two connection failures and ten HTTP 403 responses on primary viewing
pages. The same ten 403s occurred in runs 52337310559, 52342676932, 52349213028
and 52354432396. Classifications below use the accompanying link audit and
local GET checks. A successful listing check establishes reachability only.
No playback, redistribution or guide coverage was inferred.

| Source | Hosted result | Evidence and disposition |
| --- | --- | --- |
| Magdalena | Timeout after four successful checks | The institutional homepage returned a generic Territoriales shell with curl and failed certificate validation in the local Python client. The [assembly-designated handle](../discovery/2026-10-24-colombia-six-publication-reviews.json) and [channel ID](https://www.youtube.com/channel/UCa48uDI-GM9_MIo80-Movcw/streams) resolved to the same archive with 14 December finance committee and 15–17 December extraordinary session listings. Use the channel archive for viewing and planned recording navigation. Keep the institutional link as evidence. |
| Geneva | Five timeouts | Local archive, year, index and live page checks also timed out. Retain the [Grand Conseil archive](https://ge.ch/grandconseil/sessions/videos/) pending a browser recheck of [previously verified recordings](2026-10-24-geneva-zug-later-recordings.json). |
| Council of Europe PACE | Browser challenge | Existing YouTube fallback returned 200 in the hosted link audit. |
| OSCE | Browser challenge | Existing YouTube fallback returned 200. |
| US House committees | Browser challenge | Existing C-SPAN committees fallback returned 200. |
| New York Senate | Browser challenge | Existing YouTube fallback returned 200. |
| New South Wales | Browser challenge | Added [selected hearings and speeches](https://www.youtube.com/channel/UClgsVwcaQKkD9zikJKVH42g/videos), including firearms legislation hearings on 7 and 16 December. |
| Navarre | Browser challenge | Both hostnames challenged the client. The previously recorded canal1 master returned 404. Recheck the player during a sitting. |
| Western Australia | Firewall block | Added [selected inaugural speeches](https://www.youtube.com/channel/UCky_PN1fexRYv7pKlMOO5Xg/videos), including Luke Herdegen MLA on 22 October. The channel also carries Council and educational material. |
| Queensland | Firewall block | Chamber, committee and archive search pages also returned 403. The [channel](https://www.youtube.com/channel/UCqsdco3uFcNVqEJlZcAdykw/videos) showed education, youth parliament and ceremonial material. Seek a regular proceedings archive. |
| Taiwan | Forbidden | The local GET returned 200 with the Legislative Yuan TV title. Existing YouTube fallback returned 200 in the hosted link audit. |
| Northwest Territories | Forbidden | The local GET returned 200 with the Watch Session title. Existing YouTube fallback returned 200 in the hosted link audit. |

Both new Australian links are supplementary recordings. Keep the live
destinations and their health checks. Check the new archive in catalogue
health and both new fallback pages in the next hosted link audit.
