# Privacy

Parliament Streams is a documentation and data repository with a static GitHub Pages
catalogue. It does not operate visitor accounts, push notifications, a server-side
stream proxy, or a sync backend.

## Aggregate visitor statistics

The published site uses the free hosted [GoatCounter](https://www.goatcounter.com/)
service for aggregate page counts, visitor estimates and referring sites. The
project sends only one of its five public page paths, a fixed page title and the
origin of an external referrer. Query strings, fragments, search terms, selected
sources, viewing activity and custom click events are not sent. In-page navigation
counts page changes, while language and filter changes do not create pageviews.

No analytics cookies or project visitor identifiers are stored in your browser.
GoatCounter necessarily receives network/browser information and uses IP address
and browser information temporarily to estimate repeat visits. Its
[privacy policy](https://www.goatcounter.com/help/privacy) describes aggregate
storage and temporary processing; these statistics are estimates, not a census.
The dashboard is private to logged-in account users. Individual-pageview storage
and language collection are disabled in the account settings. Aggregate browser,
system, screen-size, country and regional breakdowns are enabled. Aggregate data
currently has no automatic expiry; individual-pageview storage should remain disabled.

The integration does not run on local previews or in frames and respects Do Not
Track and Global Privacy Control. A blocked or unavailable analytics script does
not prevent site use. No visitor statistics are added to public operational logs.

## Hosting, language and playback

The static page is served by GitHub Pages. It loads the catalogue JSON from the
same published repository. HLS.js and D3 are served from that same origin.
When a visitor chooses playback, the page may request a selected source's
public stream or official provider embed directly.
The page stores the selected interface language in browser local storage; it
does not store viewing history.
GitHub and the selected source may apply their own logging, cookies,
geolocation rules, and terms; they are not controlled by this project.

The tracked repository contains public source URLs, official page URLs,
schedule/EPG endpoint notes, and research documentation. It should not contain
private correspondence, credentials, secrets, API keys, or personal viewing
history.

Fetch or validation scripts may make network requests to official
source pages, schedule pages, stream endpoints, YouTube pages, or streaming
vendor infrastructure. Those services may have their own logging, cookies,
tracking, geolocation rules, account prompts, or terms. They are not controlled
by this project.

Browser validation tools may load official pages in Chromium to observe public
player behavior and media-manifest requests. Do not run these tools while
logged in to third-party services, and do not commit cookies, local storage,
screenshots with personal account state, or raw browser profiles. Validation
reports should record technical request metadata, not personal browsing data.

Permission requests and responses should be summarized as evidence in the
rights matrix. Do not commit raw private emails unless all parties have agreed
that publication is appropriate.
