// Shared by every page: translations, DOM helpers, data loading, live status.
// Rule for the whole front end: text that comes from data goes in through
// textContent (el() below). OSM and operator names are third-party input.
'use strict';
(function () {
  var A = window.NAPAPP;
  var STR = {
    pt: {
      navFind: 'Procurar', navConfirm: 'Por confirmar', navConfirmS: 'Confirmar', navNet: 'Rede', navExplore: 'Explorar', navOps: 'Operadores',
      menu: 'Menu', navMain: 'Principal', navMenu: 'Menu principal', navFoot: 'Ligações do site e do grupo',
      settings: 'Definições', theme: 'Tema', vision: 'Visão', auto: 'Automático', light: 'Claro', dark: 'Escuro',
      vdefault: 'Normal', cb: 'Daltonismo', hc: 'Alto contraste',
      liveOk: 'Ao vivo · {t}', liveOkFull: 'Estado ao vivo de {t} ({n} de {m} tomadas).', liveStale: 'Estado ao vivo indisponível: a mostrar o da semana ({t}).',
      liveOff: 'Sem ligação ao estado ao vivo: a mostrar o retrato de {t}.', loading: 'A carregar…',
      loadFail: 'Não foi possível carregar os dados. Verifica a ligação e recarrega a página.',
      st_available: 'Livre', st_charging: 'A carregar', st_outOfOrder: 'Avariado', st_inoperative: 'Inoperacional',
      st_unknown: 'Sem informação', st_blocked: 'Bloqueado', st_planned: 'Planeado', st_removed: 'Removido',
      st_shared: 'Em uso pela outra tomada',
      stTip_shared: 'Este posto só carrega numa tomada de cada vez: o operador declara esta fora de serviço enquanto a outra carrega. Não é avaria.',
      mcsHeavy: 'pesados', rg_mainland: 'Continente', rg_madeira: 'Madeira', rg_azores: 'Açores', rg_OUTSIDE: 'Fora de PT',
      pw0: 'AC lento (<22 kW)', pw1: 'AC/DC 22–50 kW', pw2: 'DC rápido 50–150 kW', pw3: 'DC ultra 150–350 kW', pw4: 'DC ultra (≥350 kW)',
      pay_App: 'App', 'pay_Multibanco/contactless': 'Terminal multibanco', 'pay_QR code': 'QR code', pay_Dinheiro: 'Dinheiro',
      'pay_Cartão RFID eMSP': 'Cartão do comercializador (RFID)', 'pay_Sem autenticação': 'Sem autenticação',
      pk_opc: 'Taxa do operador (OPC), sem energia', pk_adhoc: 'Sem contrato (ad hoc), com energia',
      pk_direct: 'Fora da MOBI.E, preço único com energia', pk_napfee: 'Preço segundo o NAP, sem tarifa na MOBI.E',
      pks_opc: 'Taxa do operador', pks_adhoc: 'Sem contrato', pks_direct: 'Fora da MOBI.E', pks_napfee: 'Só no NAP',
      installLater: 'Agora não',
      pAfter: 'após {m}\u00a0min', pUpTo: 'até {m}\u00a0min'
    },
    en: {
      navFind: 'Find', navConfirm: 'Unconfirmed', navConfirmS: 'Unconfirmed', navNet: 'Network', navExplore: 'Explore', navOps: 'Operators',
      menu: 'Menu', navMain: 'Primary', navMenu: 'Main menu', navFoot: 'Site and group links',
      settings: 'Settings', theme: 'Theme', vision: 'Vision', auto: 'Automatic', light: 'Light', dark: 'Dark',
      vdefault: 'Default', cb: 'Colour-blind', hc: 'High contrast',
      liveOk: 'Live · {t}', liveOkFull: 'Live status as of {t} ({n} of {m} sockets).', liveStale: 'Live status unavailable: showing this week\'s ({t}).',
      liveOff: 'No connection to live status: showing the snapshot of {t}.', loading: 'Loading…',
      loadFail: 'Could not load the data. Check your connection and reload the page.',
      st_available: 'Free', st_charging: 'Charging', st_outOfOrder: 'Out of order', st_inoperative: 'Inoperative',
      st_unknown: 'No information', st_blocked: 'Blocked', st_planned: 'Planned', st_removed: 'Removed',
      st_shared: 'In use by the other socket',
      stTip_shared: 'This site charges on one socket at a time: the operator declares this one out of order while the other charges. It is not a fault.',
      mcsHeavy: 'heavy vehicles', rg_mainland: 'Mainland', rg_madeira: 'Madeira', rg_azores: 'Azores', rg_OUTSIDE: 'Outside PT',
      pw0: 'Slow AC (<22 kW)', pw1: 'AC/DC 22–50 kW', pw2: 'Fast DC 50–150 kW', pw3: 'Ultra DC 150–350 kW', pw4: 'Ultra DC (≥350 kW)',
      pay_App: 'App', 'pay_Multibanco/contactless': 'Bank card terminal', 'pay_QR code': 'QR code', pay_Dinheiro: 'Cash',
      'pay_Cartão RFID eMSP': 'Supplier card (RFID)', 'pay_Sem autenticação': 'No authentication',
      pk_opc: 'Operator (CPO) fee, energy not included', pk_adhoc: 'No contract (ad hoc), energy included',
      pk_direct: 'Outside MOBI.E, single price with energy', pk_napfee: 'Price according to the NAP, no tariff in MOBI.E',
      pks_opc: 'Operator fee', pks_adhoc: 'No contract', pks_direct: 'Outside MOBI.E', pks_napfee: 'NAP only',
      installLater: 'Not now',
      pAfter: 'after {m}\u00a0min', pUpTo: 'up to {m}\u00a0min'
    }
  };
  var PW = ['AC slow (<22kW)', 'AC/DC 22-50kW', 'DC fast 50-150kW', 'DC ultra 150-350kW', 'DC ultra (>=350kW)'];
  // 'shared' is ours, not DATEX II: a socket of a pair that charges one at a
  // time, declared down while its partner charges (scripts/socket_states.py).
  var STATUSES = ['available', 'charging', 'shared', 'outOfOrder', 'inoperative', 'unknown', 'blocked', 'planned', 'removed'];
  var LIVE_STATUSES = STATUSES.filter(function (s) { return s !== 'shared'; });
  var SHARED_FROM = ['outOfOrder', 'inoperative', 'blocked'];
  var listeners = [];

  function lang() { return A.state.lang; }
  function t(key, vars) {
    var s = (STR[lang()] && STR[lang()][key]);
    if (s == null) s = STR.pt[key];
    if (s == null) return key;
    return vars ? s.replace(/\{(\w+)\}/g, function (_, k) { return vars[k] != null ? vars[k] : ''; }) : s;
  }
  function addStrings(pt, en) { Object.assign(STR.pt, pt); Object.assign(STR.en, en); }
  function pwLabel(c) { var i = PW.indexOf(c); return i < 0 ? (c || '—') : t('pw' + i); }
  // min: decimals always shown (money: 0,40 and not 0,4).
  function nf(n, d, min) {
    if (n == null || n === '' || isNaN(n)) return '—';
    return Number(n).toLocaleString(lang() === 'pt' ? 'pt-PT' : 'en-GB', { maximumFractionDigits: d == null ? 0 : d, minimumFractionDigits: min || 0 });
  }
  // Every euro amount on the statistics pages: always two decimals (0,40, never 0,4 or 0,112).
  function eur(n) { return nf(n, 2, 2); }
  // A tariff as the operator publishes it: at least two decimals, up to three (0,40 and 0,125, never 0,4).
  function fee(n) { return nf(n, 3, 2); }
  // The kinds of price a socket can have (the same rule as scripts/price_kinds.py):
  //   opc     operator fee on MOBI.E (REGULAR plan): energy NOT included, the driver's CEME bills it
  //   adhoc   no-contract price on MOBI.E (AD_HOC_PAYMENT plan): energy included
  //   direct  outside MOBI.E (regime sem_ceme): one price per kWh, energy included
  //   napfee  MOBI.E socket missing from MOBI.E's tariff file: what the NAP publishes. Nobody says
  //           whether that is the operator fee or the no-contract price, so it is never either.
  // Never average or compare across kinds. Returns {kind: {kwh, min, flat, tiers}} for the kinds present.
  var PRICE_KINDS = ['opc', 'adhoc', 'direct', 'napfee'];
  function num(v) { if (Array.isArray(v)) v = v[0]; if (v && typeof v === 'object') v = v.eur; return typeof v === 'number' && isFinite(v) ? v : null; }
  function planOf(x) {
    var tiers = (x.time || []).slice().sort(function (a, b) { return (a.from || 0) - (b.from || 0); });
    return { kwh: num(x.energy), min: num(tiers), flat: num(x.flat), tiers: tiers };
  }
  function prices(p) {
    var out = {}, f = p.fees || {};
    if (p.regime === 'sem_ceme') { if (num(p.nap) != null) out.direct = { kwh: num(p.nap), min: null, flat: null, tiers: [] }; return out; }
    if (f.REGULAR) out.opc = planOf(f.REGULAR);
    if (f.AD_HOC_PAYMENT) out.adhoc = planOf(f.AD_HOC_PAYMENT);
    if (p.regime === 'mobie_sem_tarifa' && p.nap_fees) out.napfee = { kwh: num(p.nap_fees.kwh), min: num(p.nap_fees.min), flat: num(p.nap_fees.flat), tiers: [] };
    return out;
  }
  // What one session costs at one price (an entry of prices(p)), without VAT: the flat part, the
  // €/kWh part and every €/min tier over the minutes kwh takes at a constant kw. The per-minute part
  // is why a slower car pays more for the same energy. Only within one kind of price: the operator
  // fee leaves out the energy the CEME bills. null when the price has no component at all.
  function sessionCost(v, kwh, kw) {
    if (!v || !(kw > 0)) return null;
    var tiers = v.tiers && v.tiers.length ? v.tiers : v.min != null ? [{ eur: v.min, from: 0, to: null }] : [];
    if (v.kwh == null && v.flat == null && !tiers.length) return null;
    var mins = 60 * kwh / kw, c = (v.flat || 0) + (v.kwh || 0) * kwh;
    tiers.forEach(function (x) {
      if (typeof x === 'number') x = { eur: x, from: 0, to: null };
      var a = x.from || 0, b = x.to == null ? mins : Math.min(x.to, mins);
      if (b > a) c += (x.eur || 0) * (b - a);
    });
    return c;
  }
  // "0,55 €/kWh + 0,10 €/min + 0,40 €": every component of one price, zeros left out. A per-minute
  // fee that starts or stops later says when ("0,27 €/min após 30 min"): it is what makes a long
  // session dear, and sessionCost counts it.
  function priceText(v, dec) {
    var f = function (x) { return dec == null ? eur(x) : nf(x, dec, 2); }, parts = [];
    var tiers = (v.tiers && v.tiers.length ? v.tiers : v.min != null ? [{ eur: v.min, from: 0, to: null }] : [])
      .map(function (x) { return typeof x === 'number' ? { eur: x, from: 0, to: null } : x; });
    // A no-break space ties each amount to its unit, so a wrapped price never leaves a lone "€".
    if (v.kwh) parts.push(f(v.kwh) + '\u00a0€/kWh');
    tiers.forEach(function (x) {
      if (!x.eur) return;
      parts.push(f(x.eur) + '\u00a0€/min' + (x.from > 0 ? ' ' + t('pAfter', { m: nf(x.from) }) : '') +
        (x.to != null ? ' ' + t('pUpTo', { m: nf(x.to) }) : ''));
    });
    if (v.flat) parts.push(f(v.flat) + '\u00a0€');
    var zero = v.kwh === 0 || v.flat === 0 || tiers.some(function (x) { return x.eur === 0; });
    return parts.length ? parts.join(' + ') : (zero ? f(0) + '\u00a0€' : '—');
  }
  function when(ms) {
    return new Date(ms).toLocaleString(lang() === 'pt' ? 'pt-PT' : 'en-GB', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' });
  }

  // el('p', {class:'x'}, 'text', child…): strings always become text nodes.
  function el(tag, attrs) {
    var n = document.createElement(tag), i, k;
    if (attrs) for (k in attrs) {
      if (attrs[k] == null || attrs[k] === false) continue;
      if (k === 'class') n.className = attrs[k];
      else if (k.slice(0, 2) === 'on') n.addEventListener(k.slice(2), attrs[k]);
      else n.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    }
    for (i = 2; i < arguments.length; i++) add(n, arguments[i]);
    return n;
  }
  function add(n, c) {
    if (c == null || c === false) return;
    if (Array.isArray(c)) { c.forEach(function (x) { add(n, x); }); return; }
    n.appendChild(c.nodeType ? c : document.createTextNode(String(c)));
  }
  function clear(n) {
    if (n.replaceChildren) n.replaceChildren();
    else while (n.firstChild) n.removeChild(n.firstChild);
    return n;
  }
  // "text with `code`" -> text and <code> nodes (report fragments).
  function md(s) {
    return String(s || '').split('`').map(function (part, i) {
      part = part.replace(/\*\*/g, '');
      return i % 2 ? el('code', null, part) : part;
    });
  }
  function status(s, withText) {
    var known = STATUSES.indexOf(s) >= 0 ? s : 'unknown';
    var d = el('span', { class: 'dot', 'data-s': known, 'aria-hidden': 'true' });
    var tip = known === 'shared' ? t('stTip_shared') : null;
    return withText === false ? d : el('span', { class: 'st', title: tip }, d, t('st_' + known));
  }

  function applyI18n(root) {
    (root || document).querySelectorAll('[data-i18n]').forEach(function (n) { n.textContent = t(n.getAttribute('data-i18n')); });
    (root || document).querySelectorAll('[data-i18n-ph]').forEach(function (n) { n.setAttribute('placeholder', t(n.getAttribute('data-i18n-ph'))); });
    (root || document).querySelectorAll('[data-i18n-label]').forEach(function (n) { n.setAttribute('aria-label', t(n.getAttribute('data-i18n-label'))); });
    (root || document).querySelectorAll('[data-i18n-title]').forEach(function (n) { n.setAttribute('title', t(n.getAttribute('data-i18n-title'))); });
  }
  // The footer's snapshot date («7 dez 2026, 06:00»), each language's line in its own.
  function snapshotDates() {
    document.querySelectorAll('footer time[datetime]').forEach(function (n) {
      var d = new Date(n.getAttribute('datetime')), line = n.closest('[data-lang]');
      if (!line || isNaN(d)) return;
      n.textContent = d.toLocaleString(line.getAttribute('data-lang') === 'en' ? 'en-GB' : 'pt-PT',
        { day: 'numeric', month: 'long', year: 'numeric', hour: '2-digit', minute: '2-digit' });
    });
  }
  function onLang(fn) { listeners.push(fn); }
  // The Portuguese title and description are in each page's HTML (the build reads
  // them for the link previews); the English ones are here, by <meta nap-page>.
  var HEAD_EN = {
    index: ['Map of EV charging stations in Portugal | Postos PT', 'Map of the EV charging stations in Portugal: see whether they are free now, power, plugs, ways to pay and operator fee. Official data from the National Access Point.'],
    explorar: ['Explore the charging network in Portugal', 'Filter the public EV charging network in Portugal by operator, municipality, power, plug, status and payment, and see live occupancy and how it changed over time.'],
    rede: ['The charging network in Portugal, in numbers', 'Statistics of the public EV charging network in Portugal: sites, sockets, operators, power, occupancy, reliability and what changed in the last 24 hours.'],
    estados: ['Socket statuses: what the NAP declares and how we read it', 'What each socket status on the NAP means (free, charging, out of order, unknown…), and why we show shared sockets and long unknown differently.'],
    confirmar: ['Unconfirmed EV chargers in Portugal, on the map', 'Map of EV chargers in Portugal that still need checking on site: open questions on OpenStreetMap and possible new chargers. If you are passing by, tell us what you saw.'],
    volta: ['Outdoor game: EV charger photo hunt | Postos PT', 'Like geocaching? Say where you start and how long you have, and hunt for the photos EV chargers in Portugal are missing. Free, on foot, on a scooter or bike, or motorised.'],
    operadores: ['For operators (CPOs): anomalies in the data published on the NAP', 'Weekly report of anomalies in the data each charging operator (CPO) publishes on the National Access Point: impossible power, addresses, voltages and reportable errors.'],
    grupo: ['The group: the other O Carro Elétrico sites | Postos PT', 'The sites of the O Carro Elétrico group, made by the same community with open code: the electric mobility guide, ohmigo, Voltaria, the EV Tariff Comparison, Postos PT, olh\'o\'posto, Panoramax and AmpereArchive.'],
    privacidade: ['Privacy — Postos PT', 'What Postos PT keeps in your browser and what it does not collect: no cookies, no traffic analytics, requests to other domains only for live status, olh\'o\'posto, the street map when asked and the search for a typed place.'],
    condicoes: ['Terms of service — Postos PT', 'Rules for using Postos PT and the public R2 data dumps (proximacentauri.ocarroeletrico.com): free for personal, non-commercial academic and non-profit use; commercial or heavy use requires a prior licence, with few exceptions.'],
    404: ['Page not found — Postos PT']
  };
  // The English address of each page. scripts/build_site.py reads this line and
  // HEAD_EN to write those pages; privacidade and condicoes have both languages.
  var PAGE_EN = { index: 'en.html', explorar: 'explore.html', rede: 'network.html', estados: 'statuses.html', confirmar: 'unconfirmed.html', operadores: 'operators.html', grupo: 'group.html' };
  function pageHref(name) { return lang() === 'en' && PAGE_EN[name] || name + '.html'; }
  var headPt = null;
  function syncHead() {
    var page = document.querySelector('meta[name="nap-page"]'), en = page && HEAD_EN[page.getAttribute('content')];
    if (!en) return;
    var desc = document.querySelector('meta[name="description"]');
    if (!headPt) headPt = [document.title, desc && desc.getAttribute('content')];
    var use = lang() === 'en' && A.chosen && A.chosen() ? en : headPt;
    document.title = use[0];
    if (desc && use[1]) desc.setAttribute('content', use[1]);
  }
  // Links in the HTML, or built once, follow the language too: without
  // localStorage the next page only knows it from its own address.
  function syncPageLinks() {
    document.querySelectorAll('a[href]').forEach(function (a) {
      var m = /^([a-z]+\.html)(\?[^#]*)?(#.*)?$/.exec(a.getAttribute('href'));
      if (!m) return;
      if (/^(privacidade|condicoes)\.html$/.test(m[1])) { a.setAttribute('href', m[1] + (lang() === 'en' ? '?lang=en' : '') + (m[3] || '')); return; }
      for (var name in PAGE_EN) if (m[1] === name + '.html' || m[1] === PAGE_EN[name]) a.setAttribute('href', pageHref(name) + (m[2] || '').replace(/^\?lang=(pt|en)$/, '') + (m[3] || ''));
    });
  }
  function syncLangLinks() {
    var q = typeof location !== 'undefined' && /[?&]lang=(pt|en)\b/.exec(location.search || '');
    if (!q) return;
    var chosen = A.state.lang;
    document.querySelectorAll('main a[href], footer a[href]').forEach(function (a) {
      // Only plain page links: index.html?posto=… must keep its own query.
      var page = /^(?!https?:)([^?#]+\.html)(?:\?lang=(?:pt|en))?$/i.exec(a.getAttribute('href'));
      if (page) a.setAttribute('href', page[1] + '?lang=' + chosen);
    });
  }
  // PT chosen on an English page: go to the Portuguese one, or the next link
  // would bring English back. A charger or location open there stays open.
  function goPt() {
    var alt = document.querySelector('link[rel="alternate"][hreflang="pt-PT"]');
    if (!alt) return false;
    var q = new URLSearchParams(location.search), own = /^\/(posto|local)-(.+)\.html$/.exec(location.pathname);
    // Without localStorage the choice travels in the address.
    var kept = false;
    try { kept = localStorage.getItem('nap-lang') === 'pt'; } catch (e) {}
    if (kept) q.delete('lang'); else q.set('lang', 'pt');
    if (own) q.set(own[1], own[2]);
    location.href = new URL(alt.href).pathname + (q.toString() ? '?' + q : '') + location.hash;
    return true;
  }
  function refresh() { syncHead(); applyI18n(); syncTools(); syncPageLinks(); syncLangLinks(); listeners.forEach(function (fn) { fn(); }); }

  function syncTools() {
    document.querySelectorAll('[data-set]').forEach(function (b) {
      var kv = b.getAttribute('data-set').split(':');
      b.setAttribute('aria-pressed', String(A.state[kv[0]] === kv[1]));
    });
  }
  var chromeReady = false;
  function bindPopover(btn, panel) {
    if (!btn || !panel) return null;
    var hasPopover = typeof HTMLElement !== 'undefined' && Object.prototype.hasOwnProperty.call(HTMLElement.prototype, 'popover');
    if (hasPopover) {
      panel.addEventListener('toggle', function (e) {
        btn.setAttribute('aria-expanded', String(e.newState === 'open'));
      });
      return function () { if (panel.matches(':popover-open')) panel.hidePopover(); };
    }
    var close = function () { panel.classList.remove('is-open'); btn.setAttribute('aria-expanded', 'false'); };
    btn.addEventListener('click', function () {
      var open = panel.classList.toggle('is-open');
      btn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && panel.classList.contains('is-open')) { close(); btn.focus(); }
    });
    document.addEventListener('click', function (e) {
      if (panel.classList.contains('is-open') && !panel.contains(e.target) && e.target !== btn && !btn.contains(e.target)) close();
    });
    return close;
  }
  function initChrome() {
    if (chromeReady) { refresh(); return; }
    chromeReady = true;
    snapshotDates();
    bindPopover(document.getElementById('appBtn'), document.getElementById('appPanel'));
    var navPanel = document.getElementById('navPanel');
    var closeNav = bindPopover(document.getElementById('navBtn'), navPanel);
    if (navPanel && closeNav) {
      navPanel.addEventListener('click', function (e) {
        if (e.target && e.target.closest && e.target.closest('a')) closeNav();
      });
    }
    document.querySelectorAll('[data-set]').forEach(function (b) {
      b.addEventListener('click', function () {
        var kv = b.getAttribute('data-set').split(':');
        A.set(kv[0], kv[1]);
        if (kv[0] === 'lang' && kv[1] === 'pt' && A.pageEn && goPt()) return;
        refresh();
      });
    });
    refresh();
  }
  if (typeof document.readyState === 'string') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initChrome);
    else initChrome();
  }

  var cache = {};
  function load(name) {
    if (!cache[name]) {
      cache[name] = name === 'changes' ? fetchData('changes.json') : fetch('data/' + name + '.json', { credentials: 'omit' }).then(function (r) {
        if (!r.ok) throw new Error(name + ': HTTP ' + r.status);
        return r.json();
      });
      // A failed load is not remembered: «Tentar de novo» asks again.
      cache[name].catch(function () { delete cache[name]; });
    }
    return cache[name];
  }

  // Live status from the AmpereArchive: no cookies, no referrer. A point is
  // matched by point_id plus a site id equal to, or ending in "-" + the site's
  // external id; anything ambiguous keeps the weekly status. `live` says which
  // points have the archive's: the advice on slow stops counts only on those.
  var LIVE_MAX_AGE_MIN = 180;
  function liveUrl() {
    var m = document.querySelector('meta[name="nap-live-origin"]');
    return m ? m.getAttribute('content') + '/v1/PT/status.json.gz' : null;
  }
  // Still true for a page left open: the status ages after it is loaded.
  function isLive(res, now) { return !!res && !res.stale && (now || Date.now()) - res.t <= LIVE_MAX_AGE_MIN * 60000; }
  function applyLive(obj, points, now) {
    if (!obj || typeof obj !== 'object' || !obj.points || typeof obj.points !== 'object') return null;
    var pub = Date.parse(obj.publishedAt);
    if (!isFinite(pub)) return null;
    if (((now || Date.now()) - pub) > LIVE_MAX_AGE_MIN * 60000) return { stale: true, t: pub };
    var idx = new Map();
    Object.keys(obj.points).forEach(function (k) {
      var i = k.indexOf('/'); if (i < 1) return;
      var pt = k.slice(i + 1); if (!idx.has(pt)) idx.set(pt, []); idx.get(pt).push(k.slice(0, i));
    });
    var n = 0;
    points.forEach(function (p) {
      p.live = false;
      var c = (idx.get(p.point_id) || []).filter(function (s) { return s === p.site_external_id || s.endsWith('-' + p.site_external_id); });
      if (c.length !== 1) return;
      var v = obj.points[c[0] + '/' + p.point_id], st = v && v.s;
      p.nap_site = c[0];   // the NAP site id (EZC-AMD-00051): Procurar's usage history is keyed by it
      if (typeof st === 'string' && LIVE_STATUSES.indexOf(st) >= 0) { p.status = st; p.live = true; n++; }
    });
    if (n) sharedPass(points);
    return n ? { stale: false, t: pub, n: n, m: points.length } : null;
  }
  // A socket of a learned pair (`pair`: its partners' point_ids, from the
  // archive) that is declared down while a partner charges is in use by it. A
  // partner's weekly status says nothing about a live one.
  function sharedPass(points) {
    var bySite = new Map();
    points.forEach(function (p) {
      var k = p.site_external_id; if (!bySite.has(k)) bySite.set(k, new Map());
      bySite.get(k).set(p.point_id, p);
    });
    points.forEach(function (p) {
      if (!p.pair || !p.pair.length) return;
      if (p.status === 'shared') p.status = p.status_raw || 'outOfOrder';
      if (SHARED_FROM.indexOf(p.status) < 0) return;
      var site = bySite.get(p.site_external_id);
      if (p.pair.some(function (id) { var q = site.get(id); return q && q.status === 'charging' && (q.live || !p.live); })) { p.status_raw = p.status; p.status = 'shared'; }
    });
  }
  // A JSON file, 15 s at most, no cookies, no referrer. A .json.gz may arrive
  // still gzipped (served as a file, not with Content-Encoding).
  var MAX_JSON_BYTES = 16 * 1024 * 1024;
  function gunzipCapped(u) {
    if (typeof DecompressionStream !== 'function') return Promise.reject(new Error('no DecompressionStream'));
    var stream = new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'));
    var reader = stream.getReader();
    var chunks = [], total = 0;
    function step() {
      return reader.read().then(function (res) {
        if (res.done) {
          var out = new Uint8Array(total), pos = 0;
          chunks.forEach(function (c) { out.set(c, pos); pos += c.length; });
          return JSON.parse(new TextDecoder().decode(out));
        }
        total += res.value.byteLength;
        if (total > MAX_JSON_BYTES) {
          return reader.cancel().catch(function () {}).then(function () { throw new Error('response too large'); });
        }
        chunks.push(res.value);
        return step();
      });
    }
    return step();
  }
  function readCapped(r) {
    var rawLen = r.headers && r.headers.get && r.headers.get('content-length');
    var len = rawLen ? Number(rawLen) : NaN;
    if (isFinite(len) && len > MAX_JSON_BYTES) {
      if (r.body && typeof r.body.cancel === 'function') r.body.cancel().catch(function () {});
      return Promise.reject(new Error('response too large'));
    }
    if (!r.body || typeof r.body.getReader !== 'function') {
      return r.arrayBuffer().then(function (buf) {
        if (buf.byteLength > MAX_JSON_BYTES) throw new Error('response too large');
        return new Uint8Array(buf);
      });
    }
    var reader = r.body.getReader();
    var chunks = [], total = 0;
    function step() {
      return reader.read().then(function (res) {
        if (res.done) {
          var out = new Uint8Array(total), pos = 0;
          chunks.forEach(function (c) { out.set(c, pos); pos += c.length; });
          return out;
        }
        total += res.value.byteLength;
        if (total > MAX_JSON_BYTES) {
          return reader.cancel().catch(function () {}).then(function () { throw new Error('response too large'); });
        }
        chunks.push(res.value);
        return step();
      });
    }
    return step();
  }
  function fetchJson(url, cache) {
    if (typeof fetch !== 'function') return Promise.reject(new Error('no fetch'));
    var ctl = typeof AbortController === 'function' ? new AbortController() : null;
    var timer = ctl && setTimeout(function () { ctl.abort(); }, 15000);
    return fetch(url, { signal: ctl ? ctl.signal : undefined, credentials: 'omit', referrerPolicy: 'no-referrer', cache: cache || 'default' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return readCapped(r); })
      .then(function (u) {
        if (u[0] === 0x1f && u[1] === 0x8b) return gunzipCapped(u);
        return JSON.parse(new TextDecoder().decode(u));
      })
      .finally(function () { if (timer) clearTimeout(timer); });
  }
  // The files that change between deploys (the 24 h list, the usage shards)
  // come from the data origin only: never from this site's own copies.
  function fetchData(path) {
    var m = document.querySelector('meta[name="nap-data-origin"]');
    return m ? fetchJson(m.getAttribute('content') + '/' + path) : Promise.reject(new Error('no data origin'));
  }
  function fetchLive(points) {
    var url = liveUrl();
    if (window.NAP_NO_LIVE || !url) return Promise.resolve(null);
    return fetchJson(url, 'no-cache')
      .then(function (obj) { return applyLive(obj, points); })
      .catch(function () { return null; });
  }
  function liveNote(node, res, snapshot) {
    var snap = Date.parse(snapshot);
    var st = isFinite(snap) ? when(snap) : String(snapshot || '');
    var fresh = res && !res.stale;
    node.classList.toggle('fresh', !!fresh);
    if (!fresh) { node.textContent = !res ? t('liveOff', { t: st }) : t('liveStale', { t: st }); return; }
    // Short line; the full sentence (how many sockets are live) opens on tap or Enter.
    var a = { t: when(res.t), n: nf(res.n), m: nf(res.m) };
    // Update in place, so a background refresh keeps it open and focused.
    var det = node.querySelector('.livedet');
    if (!det) det = clear(node).appendChild(el('details', { class: 'livedet' }, el('summary'), el('span')));
    det.firstChild.textContent = t('liveOk', a);
    det.lastChild.textContent = ' ' + t('liveOkFull', a);
  }

  // The id people see on a socket: its EVSE code (PT*TSL*E000T2X), the one on
  // the sticker. point_id stays the key (live status, history shards), but some
  // operators publish UUIDs or bare numbers there. Older points.json has no evse.
  function sockId(p) { return p.evse || p.point_id; }

  window.NAP = { t: t, sockId: sockId, addStrings: addStrings, lang: lang, pageHref: pageHref, nf: nf, eur: eur, fee: fee, prices: prices, priceText: priceText, sessionCost: sessionCost, PRICE_KINDS: PRICE_KINDS, when: when, el: el, add: add, clear: clear, md: md,
    status: status, pwLabel: pwLabel, PW: PW, STATUSES: STATUSES, onLang: onLang, initChrome: initChrome, syncState: refresh,
    applyI18n: applyI18n, load: load, fetchLive: fetchLive, applyLive: applyLive, isLive: isLive, sharedPass: sharedPass, liveNote: liveNote, fetchJson: fetchJson, fetchData: fetchData };
})();
