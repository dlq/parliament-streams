/* Aggregate page counts only on the published site; filters and viewing activity stay local. */
(() => {
  const base = new URL('./', document.currentScript.src);
  const titles = new Map([
    ['', 'Catalogue'], ['index.html', 'Catalogue'], ['institutions.html', 'Legislatures'],
    ['map.html', 'Coverage map'], ['schedule.html', 'Schedule'], ['data.html', 'Data and methods'],
  ]);
  if (window.ParliamentStreamsAnalytics || location.origin !== 'https://dlq.ca'
    || base.pathname !== '/parliament-streams/' || !location.pathname.startsWith(base.pathname)
    || !titles.has(location.pathname.slice(base.pathname.length))
    || window.top !== window || navigator.globalPrivacyControl === true
    || ['1', 'yes'].includes(navigator.doNotTrack ?? window.doNotTrack)) return;
  window.ParliamentStreamsAnalytics = true;
  window.goatcounter = { no_onload: true, no_events: true };
  const pending = [];
  let lastPath;
  let first = true;
  function externalReferrer() {
    try {
      const url = new URL(document.referrer);
      return ['https:', 'http:'].includes(url.protocol) && url.origin !== location.origin ? url.origin : '';
    } catch { return ''; }
  }
  function send(view) {
    // Statistics must never interrupt navigation or playback.
    try { window.goatcounter.count(view); } catch { /* Best-effort analytics. */ }
  }
  function visit() {
    const name = location.pathname.slice(base.pathname.length);
    if (!titles.has(name)) return;
    const path = base.pathname + (name === 'index.html' ? '' : name);
    if (path === lastPath) return;
    lastPath = path;
    const view = { path, title: `${titles.get(name)} · Parliament Streams`, referrer: first ? externalReferrer() : '' };
    first = false;
    if (typeof window.goatcounter.count === 'function') send(view);
    else {
      if (pending.length === 20) pending.shift();
      pending.push(view);
    }
  }
  const script = document.createElement('script');
  script.async = true;
  script.src = 'https://gc.zgo.at/count.js';
  script.dataset.goatcounter = 'https://dlq.goatcounter.com/count';
  script.referrerPolicy = 'no-referrer';
  script.onload = () => {
    if (typeof window.goatcounter.count === 'function') pending.splice(0).forEach(send);
  };
  script.onerror = () => {
    pending.length = 0;
    document.removeEventListener('parliament:pagechange', visit);
  };
  document.addEventListener('parliament:pagechange', visit);
  visit();
  document.head.append(script);
})();
