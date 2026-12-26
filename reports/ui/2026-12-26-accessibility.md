# Website accessibility review, 26 December 2026

[Issue #57](https://github.com/dlq/parliament-streams/issues/57) remains open
for real device and assistive technology checks. This report covers the local
site on macOS 27.3.1 in Playwright Chromium 161.0.8219.4 with audio muted.
The Browser plugin was unavailable. I inspected rendered screenshots, keyboard
focus, accessible names and layout measurements. No screen reader was running.

## Journeys and findings

| Journey | Observation |
| --- | --- |
| Catalogue | Tab and Enter on the skip link reached the catalogue. Searching for Alberta narrowed the list to one of 261. Enter on a source previously left focus on the desktop row. Keyboard activation now focuses the viewer title. Escape returns focus to the source. Pointer selection retains the desktop list position. |
| Desktop viewer | On the Alberta record, Arrow Left on Move changed the left edge from 784 to 774 pixels. The resize control changed width from 480 to 470 pixels. Escape dismissed the viewer. Programme changes in an open viewer preserved its heading node. |
| Legislatures | Skip reached the inventory list. The accessibility tree exposed the search, country and research status controls. An Alberta query produced one entry and one country group in the status region. |
| Coverage map | Arrow Right then Enter on a map area moved focus to the Canary Islands heading. Searching for Alberta and pressing Enter moved focus to the matching index button. The result status showed 1 / 225 jurisdictions. Forced colours made the legend squares indistinguishable while SVG fills remained coloured. The swatches now retain those same fills, with system-colour outlines. Active modes and selected index items also get non-colour cues. |
| Schedule | Skip reached the guide. Both selects had accessible names. The channel count changed with the fixture filters, including zero, one and two results at 320 pixels in all 26 locales. Clock changes avoid rewriting unchanged polite status text. |
| Data and methods | Skip focused the page title. The accessibility tree identified primary navigation and the separate on-page navigation. |
| Navigation and sheet | At 390 × 844 with touch emulation, tapping Alberta opened the sheet. Tapping the 30-pixel-high grabber changed its height from 282 to 150 pixels. The 40-pixel-high close control dismissed it and returned focus. Tapping through all five tabs focused each destination heading. Navigation targets were 44 pixels high. |

## Display checks

At 100% browser zoom, all five pages fit 320 CSS pixels with normal text.
Doubling the root font size at 320 pixels initially produced widths of
382–407 pixels. The header now stacks when text needs more room and the
repository link wraps. All five pages fit 320 pixels on retest. With doubled
text at 1280 pixels the brand formerly overlapped the first navigation link.
The header now responds to available space in text units. Regression checks
compare the brand and navigation rectangles as well as document width.

The forced-colour check used Chromium emulation. Automated regression coverage
is in [site checks](../../tools/check_site.mjs) and
[viewer checks](../../tools/check_viewer.mjs). A browser accessibility tree
cannot establish what a screen reader will announce.

## Remaining manual verification

- [ ] With VoiceOver and Safari or NVDA and Firefox, record versions, browse
  landmarks and headings, listen for filter changes, and verify map index,
  viewer focus, Escape and navigation announcements without duplicate speech.
- [ ] Exercise real browser zoom at 200% and 400% and OS high contrast.
  Check sticky controls, text spacing, reading order and visible focus.
- [ ] On a physical phone, record OS, browser, orientation and font settings.
  Check scrolling, tap accuracy, sheet expansion, dismissal, focus and
  navigation in both orientations with playback muted.

These checks do not establish WCAG conformance or broadcaster accessibility.
