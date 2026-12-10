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
  function detectLang() {
    var q = /[?&]lang=(pt|en)\b/.exec(location.search);
    if (q) return q[1];
    var s = get('lang');
    if (s) return s;
    return /^pt/i.test(navigator.language || '') ? 'pt' : 'en';
  }
  // Chosen in ?lang= or with the toggle, not just guessed from the browser:
  // only then do the tab title and the description follow (common.js), so a
  // crawler with an English browser still indexes the Portuguese ones.
  var chosen = /[?&]lang=(pt|en)\b/.test(location.search) || !!get('lang');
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
      if (!k || k === 'nap-lang') { state.lang = get('lang') || detectLang(); chosen = chosen || !!get('lang'); }
      apply();
      if (window.NAP && typeof window.NAP.syncState === 'function') window.NAP.syncState();
    });
  }
  apply();
  return { state: state, set: set, OPT: OPT, chosen: function () { return chosen; } };
})();
