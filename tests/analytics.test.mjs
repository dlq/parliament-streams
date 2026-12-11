import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import vm from 'node:vm';
import test from 'node:test';

const source = await readFile(new URL('../site/analytics.js', import.meta.url), 'utf8');
function fixture({ href = 'https://dlq.ca/parliament-streams/?search=PRIVATE#secret', referrer = 'https://social.example/private?token=PRIVATE', navigator = {}, framed = false } = {}) {
  const listeners = new Map();
  const scripts = [];
  const views = [];
  const location = new URL(href);
  const document = {
    currentScript: { src: new URL('analytics.js', location.protocol === 'file:' ? location.href : location.origin + '/parliament-streams/').href },
    referrer,
    createElement: () => ({ dataset: {} }),
    addEventListener: (name, listener) => listeners.set(name, listener),
    removeEventListener: (name) => listeners.delete(name),
    head: { append: (script) => scripts.push(script) },
  };
  const window = {};
  window.top = framed ? {} : window;
  const context = vm.createContext({ window, document, navigator, location, URL, Map });
  vm.runInContext(source, context);
  const navigate = (path) => { location.href = new URL(path, location).href; listeners.get('parliament:pagechange')?.(); };
  return {
    window, scripts, views, navigate,
    rerun: () => vm.runInContext(source, context),
    loaded: () => { window.goatcounter.count = (value) => views.push(JSON.parse(JSON.stringify(value))); scripts[0].onload(); },
  };
}

test('one count per canonical page visit, excluding query strings, fragments and referrer paths', () => {
  const f = fixture();
  assert.equal(f.scripts.length, 1);
  assert.equal(f.window.goatcounter.no_onload, true);
  assert.equal(f.window.goatcounter.no_events, true);
  assert.equal(f.scripts[0].dataset.goatcounter, 'https://dlq.goatcounter.com/count');
  assert.equal(f.scripts[0].referrerPolicy, 'no-referrer');
  f.loaded();
  f.navigate('index.html?search=PRIVATE#secret');
  f.navigate('schedule.html?jurisdiction=PRIVATE');
  f.navigate('schedule.html?lang=fr');
  f.navigate('./');
  assert.deepEqual(f.views.map((v) => v.path), ['/parliament-streams/', '/parliament-streams/schedule.html', '/parliament-streams/']);
  assert.equal(f.views[0].referrer, 'https://social.example');
  assert.equal(f.views[1].referrer, '');
  assert.equal(JSON.stringify(f.views).includes('PRIVATE'), false);
  f.rerun();
  assert.equal(f.scripts.length, 1);
});

test('slow or blocked analytics never creates an unbounded queue or counts a failed load', () => {
  const f = fixture();
  for (let i = 0; i < 100; i++) f.navigate(i % 2 ? 'map.html' : 'schedule.html');
  f.loaded();
  assert.equal(f.views.length, 20);
  const blocked = fixture();
  blocked.scripts[0].onerror();
  blocked.navigate('schedule.html');
  assert.equal(blocked.views.length, 0);
});

test('no external script for previews, frames, unsupported paths or privacy opt-outs', () => {
  for (const options of [
    { href: 'http://localhost:8080/parliament-streams/' },
    { href: 'file:///tmp/parliament-streams/index.html' },
    { href: 'https://dlq.ca/parliament-streams/private.html' },
    { framed: true }, { navigator: { globalPrivacyControl: true } },
    { navigator: { doNotTrack: '1' } }, { navigator: { doNotTrack: 'yes' } },
  ]) {
    const f = fixture(options);
    assert.equal(f.scripts.length, 0, JSON.stringify(options));
    assert.equal(f.views.length, 0);
  }
});

test('all five entry pages use the shared loader and restrictive referrer policy', async () => {
  for (const name of ['index', 'institutions', 'map', 'schedule', 'data']) {
    const html = await readFile(new URL(`../site/${name}.html`, import.meta.url), 'utf8');
    assert.equal((html.match(/src="analytics.js"/g) ?? []).length, 1);
    assert.match(html, /name="referrer" content="strict-origin-when-cross-origin"/);
    assert.doesNotMatch(html, /src="(?:https?:)?\/\/gc.zgo.at\/count.js"/);
  }
});
