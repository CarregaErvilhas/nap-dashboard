// Runs in <head>, before first paint: theme, vision mode and language, so the
// page never flashes the wrong one. Values are checked against a closed list
// because localStorage can hold anything (another script, an old version).
window.NAPAPP = (function () {
  var OPT = { theme: ['auto', 'light', 'dark'], vision: ['default', 'cb', 'hc'], lang: ['pt', 'en'], stops: ['simple', 'full'] };
  function get(k) {
    var v = null;
    try { v = localStorage.getItem('nap-' + k); } catch (e) {}
    return OPT[k].indexOf(v) >= 0 ? v : null;
  }
  // The address decides the language: the English pages (en.html, network.html…:
  // PAGE_EN in common.js) come with <html lang="en">, and the others are in
  // Portuguese until someone picks English. Not the browser's language: a search
  // engine's browser is in English, and would index the Portuguese page in English.
  var pageEn = document.documentElement.getAttribute('lang') === 'en';
  // One charger, location or search, open from the address (a shared link).
  var oneOff = /[?&](?:posto|local|q)=/.test(location.search);
  function detectLang() {
    var q = /[?&]lang=(pt|en)\b/.exec(location.search);
    if (q) return q[1];
    if (pageEn) return 'en';
    var s = get('lang');
    if (s) return s;
    // Not indexed (below), with one address for both languages: here the browser does decide.
    return !oneOff || /^pt/i.test(navigator.language || '') ? 'pt' : 'en';
  }
  // Chosen in the address or with the toggle, not just guessed from the browser:
  // only then do the tab title and the description follow (common.js).
  var chosen = pageEn || /[?&]lang=(pt|en)\b/.test(location.search) || !!get('lang');
  var state = { theme: get('theme') || 'auto', vision: get('vision') || 'default', lang: detectLang(), stops: get('stops') || 'full' };
  function apply() {
    var r = document.documentElement;
    if (state.theme === 'auto') r.removeAttribute('data-theme'); else r.setAttribute('data-theme', state.theme);
    if (state.vision === 'default') r.removeAttribute('data-vision'); else r.setAttribute('data-vision', state.vision);
    r.setAttribute('lang', state.lang === 'pt' ? 'pt-PT' : 'en');
    var meta = document.querySelector && document.querySelector('meta[name="color-scheme"]');
    if (meta) meta.setAttribute('content', state.theme === 'auto' ? 'light dark' : state.theme);
  }
  function set(k, v) {
    if (!OPT[k] || OPT[k].indexOf(v) < 0) return;
    state[k] = v;
    if (k === 'lang') chosen = true;
    try { localStorage.setItem('nap-' + k, v); } catch (e) {}
    apply();
  }
  if (typeof window.addEventListener === 'function') {
    window.addEventListener('storage', function (e) {
      var k = e && e.key;
      if (k && k !== 'nap-theme' && k !== 'nap-vision' && k !== 'nap-lang') return;
      if (!k || k === 'nap-theme') state.theme = get('theme') || 'auto';
      if (!k || k === 'nap-vision') state.vision = get('vision') || 'default';
      if (!k || k === 'nap-lang') { state.lang = (!pageEn && get('lang')) || detectLang(); chosen = chosen || !!get('lang'); }
      apply();
      if (window.NAP && typeof window.NAP.syncState === 'function') window.NAP.syncState();
    });
  }
  apply();
  // The same page as the home: keep it out of the search engines, which index
  // each one apart whatever the canonical link says. That link goes too (it comes later in the
  // <head>), since "noindex" and "the real page is /" contradict each other.
  if (oneOff && document.head && document.createElement) {
    var robots = document.createElement('meta');
    robots.setAttribute('name', 'robots');
    robots.setAttribute('content', 'noindex');
    document.head.appendChild(robots);
    document.addEventListener('DOMContentLoaded', function () {
      var canon = document.querySelector('link[rel="canonical"]');
      if (canon) canon.remove();
    });
  }
  return { pageEn: pageEn, state: state, set: set, OPT: OPT, chosen: function () { return chosen; } };
})();
