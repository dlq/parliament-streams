# Catalogue link review, 28 December 2026

[Hosted audit 52342676932](https://github.com/dlq/parliament-streams/actions/runs/52342676932)
checked 913 unique URLs. Of 318 unsuccessful requests, 148 were Wikidata
rate limits and 84 were Parline browser challenges. The remaining 86 included
54 HTTP 403 responses, 27 timeouts, three certificate failures and two other
request errors. None returned 404 or 410.

## Identity evidence

Six serial Wikidata batches returned all 260 requested item IDs. One complete
Parline data explorer export matched all 84 references by country or exact
chamber code, including the codes in the Czech and Montenegrin detail URLs.
Country-only references support country-level checks. These checks cannot
validate a chamber association inferred from a country, individual subpages,
permission terms or video availability.

All 148 previously rate-limited Wikidata pages loaded locally with one request
in flight and a one-second pause between requests. Verify this pacing from
GitHub Actions before treating the hosted rate limit as resolved.

## Viewing changes

The following institution-designated channel listings returned HTTP 200 with
matching titles and video IDs. The review checked listing metadata only.
Institutional URLs remain in permission evidence. All three sources remain
link-only and their programme and reuse policies are unchanged.

| Source | Viewing destination and evidence | Reason |
| --- | --- | --- |
| Corrientes Chamber of Deputies | [Channel broadcasts](https://www.youtube.com/channel/UCaKzoDdrgujAXRX83vAukqw/streams) · [Sitting review](../health/2026-10-23-corrientes-validation.json) | The chamber index timed out. The channel ID matches the provincial chamber's designation. |
| Salta Senate | [Press clips](https://www.youtube.com/channel/UCtAVTuWAKFw8tUrcjHz57Yw/videos) · [Channel designation](2026-10-25-continued-americas-viewing-validation.json) | The Senate hostname failed DNS resolution locally. The channel links back to it. Coverage includes excerpts only. |
| Montevideo | [Board broadcasts](https://www.youtube.com/@juntadepartamentaldemontev2072/streams) · [Board designation](2026-10-24-seventeen-recording-publication-reviews.json) | The board's website failed certificate verification. The listing matches its published streaming link. |

## Outstanding checks

Of the 76 requests outside the two directories and the ten previously reviewed
fallback references, 15 returned HTTP 200 locally. The other 61 returned 34
access blocks, 16 timeouts, ten certificate errors and one DNS error. Local
and hosted trust stores and network access differ. Repeat the hosted audit
before changing source status.

- Panama, Malaysia and Montevideo failed certificate verification on both
  the original and alternate hostnames. Keep TLS verification enabled.
- Geneva's undated and dated archives timed out. Check the undated redirect
  after the year changes. Denmark's official navigation still lists the
  existing live and sharing links.
- NSW, the Northwest Territories and Taiwan loaded locally. Keep their current
  destinations. Retain the [earlier review holds](2026-12-27-external-link-review.md)
  for Navarre, Queensland and Western Australia pending a sitting-day check.
- Keep the ten fallback evidence failures visible. The previous hosted run
  reached all 19 fallback destinations and all 13 new corroborating links.
