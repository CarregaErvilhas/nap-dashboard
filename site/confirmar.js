// "Por confirmar": what people can go and check, map first. The rows come from
// scripts/to_confirm.py (data/confirmar.json), which turned the free text of the
// two sources into codes; the sentences for those codes are here. What was
// written goes in the detail, as it is, and only as a text node (el()).
'use strict';
(function () {
  var N = window.NAP, el = N.el, t = N.t, nf = N.nf;
  N.addStrings({
    cfH1: 'Postos por confirmar', cfTipBtn: 'Sobre o nome',
    cfTip: '«Caça aos Postos de Carregamento»: é assim que o Alexandre Moleiro chama ao mapa que deu a ideia a esta página.',
    cfTrip: 'Caça aos Postos', cfLead: 'Há dúvidas que só se tiram no local. Se passares por lá, diz o que viste.',
    cfKicker: 'Jogo ao ar livre', cfGameLead: 'Escolhe o tempo, recebe uma volta e vai ver: cada foto ou resposta tira uma dúvida do mapa.',
    cfPlay: 'Jogar', cfFree: 'Grátis', cfModes: 'A pé, de trotinete ou bicicleta, ou motorizado: de 30 min a 4 h.',
    cfQ: 'Localidade, operador ou código', cfNear: 'Perto de mim', cfKinds: 'O que mostrar', cfMapH: 'Mapa dos postos por confirmar',
    cfMain: 'Continente', cfAzores: 'Açores', cfIn: 'Aproximar', cfOut: 'Afastar', cfDetail: 'Mapa detalhado', cfMapDesc: 'A lista tem os mesmos postos e a mesma informação.',
    cfSort: 'Ordem', cfSortFirst: 'Os mais duvidosos', cfSortOld: 'Há mais tempo sem edição', cfSortNew: 'Mais recentes', cfSortNear: 'Mais perto', cfMore: 'Mostrar mais',
    doubt: 'Dúvidas', lead: 'Possíveis novos', lgDoubt: 'Dúvida', lgLead: 'Possível novo', lgEmpty: 'Nada no local, na última visita',
    g_exists: 'Existe mesmo?', g_place: 'Local exato', g_pay: 'Pagar e ativar', g_tech: 'Ficha técnica', g_access: 'Acesso e operador', unseen: 'Esconder onde não havia nada',
    n1: '1 posto', nN: '{n} postos', inView: ' nesta zona', none: 'Nada por confirmar aqui. Afasta o mapa ou limpa a pesquisa.', fail: 'Não foi possível carregar os postos. Verifica a ligação e recarrega a página.',
    cfView: 'Vista', toList: 'Lista', toMap: 'Mapa', upTo: 'até', km: '{d} km',
    q_exists: 'Ainda existe?', q_service: 'Está a funcionar?', q_works: 'Há obras, ou já há posto?', q_spot: 'Qual é o local exato?', q_floor: 'Em que piso está?',
    q_card: 'Tem terminal multibanco?', q_mobie: 'Aceita cartões MOBI.E?', q_terminal: 'O terminal multibanco funciona?', q_qr: 'Ativa-se e paga-se por QR code?', q_start: 'Como se ativa?', q_price: 'Qual é o preço?',
    q_sockets: 'Que tomadas tem, e quantas?', q_power: 'Qual é a potência?', q_current: 'Qual é a corrente máxima?', q_voltage: 'Qual é a tensão máxima?', q_model: 'Qual é a marca e o modelo?',
    payHint: 'Diz o que viste: um terminal multibanco (leitor de cartões no posto), um QR code, ou os dois. Escrever os dados do cartão num site, depois de ler o QR code, não conta como terminal.',
    q_operator: 'Quem é o operador?', q_access: 'O acesso é público?', q_hours: 'Qual é o horário?', q_code: 'Qual é o código do posto?', q_parking: 'O estacionamento é pago?', q_details: 'Faltam detalhes.',
    qLead: 'Há aqui posto ou obras?', qEmpty: 'Nada no local a {d}. Já há alguma coisa?', qWorks: 'Havia obras a {d}. Já abriu?', qWorksNd: 'Há obras. Já abriu?',
    tPost: 'Posto {op}', tNoOp: 'Posto sem operador conhecido', tLead: 'Possível posto novo', tFast: 'Possível posto rápido', tSlow: 'Possível posto lento', tTesla: 'Possível Supercharger da Tesla',
    works: 'Em construção no OSM', planned: 'Planeado no OSM', disused: 'Desativado no OSM', edited: 'Última edição no OSM: {d}', fromMap: 'Do mapa Caça aos Postos',
    go: 'Como chegar', onMap: 'Ver no mapa', street: 'Mapa detalhado', dCode: 'Código', dSockets: 'Tomadas', dNap: 'No NAP', yes: 'Sim, já publicado', no: 'Não', dBeside: 'Já lá há', customers: 'Só para clientes', dCoord: 'Coordenadas', dRaw: 'Nota original',
    byNap: 'Há um posto do NAP a {m} m ({id}): vê se não é o mesmo.', byWorks: 'O OSM tem um posto em construção a {m} m: pode ser este.',
    been: 'Já lá foste?', beenOsm: 'Quando a dúvida for resolvida no OSM, o posto sai desta lista.', beenMap: 'Conta no grupo, para o mapa se atualizar.', noPage: 'Se lá houver posto ou obras, envia uma foto: cria a página dele no olh\'o\'posto.',
    which: 'Comentário e foto sobre o posto:', comment: 'Comentar no olh\'o\'posto', photo: 'Enviar foto', osm: 'Ver/editar no OSM', telegram: 'Contar no Telegram',
    geoNo: 'Não foi possível saber onde estás. Escreve uma localidade.', glLoad: 'A carregar as ruas…', glFail: 'Não foi possível carregar o mapa detalhado.',
    credit: 'Possíveis novos: {a}, de Alexandre Moleiro.', creditName: 'Caça aos Postos de Carregamento'
  }, {
    cfH1: 'Unconfirmed chargers', cfTipBtn: 'About the name',
    cfTip: '“Caça aos Postos de Carregamento” (the charger hunt) is what Alexandre Moleiro calls the map that gave this page its idea.',
    cfTrip: 'Caça aos Postos', cfLead: 'Some questions can only be answered on site. If you’re passing by, tell us what you saw.',
    cfKicker: 'Outdoor game', cfGameLead: 'Pick a time, get a route and go: every photo or answer clears a question from the map.',
    cfPlay: 'Play', cfFree: 'Free', cfModes: 'On foot, on a scooter or bike, or motorised: 30 min to 4 h.',
    cfQ: 'Town, operator or code', cfNear: 'Near me', cfKinds: 'What to show', cfMapH: 'Map of unconfirmed chargers',
    cfMain: 'Mainland', cfAzores: 'Azores', cfIn: 'Zoom in', cfOut: 'Zoom out', cfDetail: 'Detailed map', cfMapDesc: 'The list has the same chargers and the same information.',
    cfSort: 'Order', cfSortFirst: 'Least certain first', cfSortOld: 'Longest without an edit', cfSortNew: 'Most recent', cfSortNear: 'Nearest', cfMore: 'Show more',
    doubt: 'Open questions', lead: 'Possible new chargers', lgDoubt: 'Open question', lgLead: 'Possible new charger', lgEmpty: 'Nothing there on the last visit',
    g_exists: 'Is it there?', g_place: 'Exact location', g_pay: 'Paying and starting', g_tech: 'Specifications', g_access: 'Access and operator', unseen: 'Hide where nothing was found',
    n1: '1 charger', nN: '{n} chargers', inView: ' in this area', none: 'Nothing unconfirmed here. Zoom out or clear the search.', fail: 'The chargers could not be loaded. Check your connection and reload the page.',
    cfView: 'View', toList: 'List', toMap: 'Map', upTo: 'up to', km: '{d} km',
    q_exists: 'Is it still there?', q_service: 'Is it working?', q_works: 'Is there building work, or a charger already?', q_spot: 'Where exactly is it?', q_floor: 'Which floor is it on?',
    q_card: 'Does it have a bank card terminal?', q_mobie: 'Does it take MOBI.E cards?', q_terminal: 'Does the bank card terminal work?', q_qr: 'Can you start it and pay with a QR code?', q_start: 'How do you start it?', q_price: 'What is the price?',
    q_sockets: 'Which sockets, and how many?', q_power: 'What is its power?', q_current: 'What is its maximum current?', q_voltage: 'What is its maximum voltage?', q_model: 'What make and model is it?',
    payHint: 'Say what you saw: a bank card terminal (a card reader at the charger), a QR code, or both. Typing your card into a website after scanning the QR code does not count as a terminal.',
    q_operator: 'Who is the operator?', q_access: 'Is it open to the public?', q_hours: 'What are its hours?', q_code: 'What is its code?', q_parking: 'Is parking paid?', q_details: 'Details are missing.',
    qLead: 'Is there a charger here, or building work?', qEmpty: 'Nothing there on {d}. Anything now?', qWorks: 'There was building work on {d}. Is it open yet?', qWorksNd: 'It is being built. Is it open yet?',
    tPost: '{op} charger', tNoOp: 'Charger with no known operator', tLead: 'Possible new charger', tFast: 'Possible fast charger', tSlow: 'Possible slow charger', tTesla: 'Possible Tesla Supercharger',
    works: 'Under construction on OSM', planned: 'Planned on OSM', disused: 'Disused on OSM', edited: 'Last edited on OSM: {d}', fromMap: 'From the Caça aos Postos map',
    go: 'Directions', onMap: 'Show on map', street: 'Detailed map', dCode: 'Code', dSockets: 'Sockets', dNap: 'On the NAP', yes: 'Yes, already listed', no: 'No', dBeside: 'Already there', customers: 'Customers only', dCoord: 'Coordinates', dRaw: 'Original note',
    byNap: 'There is a NAP charger {m} m away ({id}): check it is not the same one.', byWorks: 'OSM has a charger under construction {m} m away: it may be this one.',
    been: 'Been there?', beenOsm: 'Once the question is settled on OSM, the charger leaves this list.', beenMap: 'Tell the group, so the map gets updated.', noPage: 'If there is a charger or building work there, send a photo: it creates its page on olh\'o\'posto.',
    which: 'Comment and photo about charger:', comment: 'Comment on olh\'o\'posto', photo: 'Send a photo', osm: 'View/edit on OSM', telegram: 'Tell the Telegram group',
    geoNo: 'We could not tell where you are. Type a town instead.', glLoad: 'Loading the streets…', glFail: 'The detailed map could not be loaded.',
    credit: 'Possible new chargers: {a}, by Alexandre Moleiro.', creditName: 'Caça aos Postos de Carregamento'
  });

  var $ = function (i) { return document.getElementById(i); };
  var PAY = { card: 1, terminal: 1, qr: 1 };   // the questions `payHint` is for
  var KINDS = ['doubt', 'lead'], GROUPS = ['exists', 'place', 'pay', 'tech', 'access'], CONN = { T2: 'Type2', CHADEMO: 'CHAdeMO' };
  var VIEWS = { mainland: [-9.75, 36.85, -6.0, 42.25], madeira: [-17.4, 32.35, -16.15, 33.2], azores: [-31.5, 36.8, -24.8, 39.85] };
  var PAGE = 20, rows = [], byId = {}, result = [], listed = [], groupOf = {}, hasLeads = false, failed = false;
  var F = { doubt: true, lead: true, group: null, unseen: false, q: '' };
  var openId = null, pin = null, here = null, shown = PAGE, moved = false, view = VIEWS.mainland.slice();
  var norm = function (s) { return s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); };
  var phone = function () { return !window.matchMedia('(min-width: 980px)').matches; };
  var day = function (iso) { return new Date(iso + 'T12:00:00').toLocaleDateString(N.lang() === 'pt' ? 'pt-PT' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric' }); };

  // ---- marks: 24x24 paths, the same on the map and in the page ----
  var SHAPE = { doubt: 'M12 2a10 10 0 1 0 0 20a10 10 0 1 0 0-20Z', lead: 'M7 2.500H17A4.500 4.500 0 0 1 21.500 7V17A4.500 4.500 0 0 1 17 21.500H7A4.500 4.500 0 0 1 2.500 17V7A4.500 4.500 0 0 1 7 2.500Z' };
  var ASK = 'M9.300 9.400a2.800 2.800 0 1 1 4 2.550c-.9.450-1.300 1-1.300 1.900M12 16.900v.01', SIGN = { doubt: ASK, lead: 'M12 7.800v8.400M7.800 12h8.400', empty: 'M8 12h8' };
  function mark(r) {
    var k = r.lead ? 'lead' : 'doubt', empty = k === 'lead' && r.lead.found === 'empty';
    return { k: k, empty: empty, sign: empty ? SIGN.empty : SIGN[k] };
  }
  function svg(m) {
    var S = 'http://www.w3.org/2000/svg', v = document.createElementNS(S, 'svg');
    var path = function (d, c) { var p = document.createElementNS(S, 'path'); p.setAttribute('d', d); p.setAttribute('class', c); v.appendChild(p); return p; };
    v.setAttribute('viewBox', '0 0 24 24'); v.setAttribute('width', 20); v.setAttribute('height', 20); v.setAttribute('aria-hidden', 'true'); v.setAttribute('class', 'k');
    path(SHAPE[m.k], 'k-' + m.k + (m.empty ? ' k-empty' : '')).setAttribute('stroke-width', m.empty ? 2 : 0);
    if (m.sign) path(m.sign, 'k-sign');
    return v;
  }
  var P2 = {}, p2 = function (d) { return P2[d] || (P2[d] = new Path2D(d)); };
  function paint(g, m, x, y, size, c) {
    var k = size / 24;
    g.save(); g.translate(x - size / 2, y - size / 2); g.scale(k, k); g.lineJoin = g.lineCap = 'round';
    g.strokeStyle = c.land; g.lineWidth = 5; g.stroke(p2(SHAPE[m.k]));
    g.fillStyle = m.empty ? c.land : c[m.k]; g.fill(p2(SHAPE[m.k]));
    if (m.empty) { g.strokeStyle = c[m.k]; g.lineWidth = 2.5; g.stroke(p2(SHAPE[m.k])); }
    if (m.sign) { g.strokeStyle = m.empty ? c[m.k] : c.on; g.lineWidth = 2.3; g.stroke(p2(m.sign)); }
    g.restore();
  }
  function colors() {
    var cs = getComputedStyle(document.documentElement), v = function (n) { return cs.getPropertyValue(n).trim(); };
    return { doubt: v('--k-doubt'), lead: v('--k-lead'), on: v('--k-on'), land: v('--card'), line: v('--muted'), fg: v('--fg'), ink: v('--ink'), fam: getComputedStyle(document.body).fontFamily };
  }

  // ---- words ----
  function title(r) {
    if (r.src === 'umap') return t(r.lead.kind === 'tesla' ? 'tTesla' : r.lead.speed === 'fast' ? 'tFast' : r.lead.speed === 'slow' ? 'tSlow' : 'tLead');
    return r.name || (r.op ? t('tPost', { op: r.op }) : t('tNoOp'));
  }
  function asks(r) {
    var L = r.lead;
    if (L) return [L.found === 'empty' ? t(L.seen ? 'qEmpty' : 'qLead', { d: L.seen && day(L.seen) }) : L.found === 'works' ? t(L.seen ? 'qWorks' : 'qWorksNd', { d: L.seen && day(L.seen) }) : t('qLead')];
    return r.tasks.map(function (k) { return t('q_' + k); });
  }
  function where(r) { return [r.lead && r.lead.place, r.city, r.op].filter(Boolean).join(', '); }
  function age(r) { return r.lead ? t('fromMap') : r.ts ? t('edited', { d: day(r.ts) }) : null; }

  // Safari ignores `hidden` on an option: `disabled` keeps it from being picked.
  function offer(v, on) { var o = $('sort').querySelector('[value="' + v + '"]'); o.hidden = o.disabled = !on; }

  // ---- list ----
  // `at`: where the card is, because on a phone the open one is in the list and in the sheet.
  function card(r, at) {
    var open = openId === r.id, id = at + '-' + r.id.replace(/\W/g, '_');
    var li = el('li', { class: 'site' + (open ? ' sel' : ''), 'data-id': r.id },
      el('button', { type: 'button', 'aria-expanded': String(open), 'aria-controls': id, onclick: function () { openId = open ? null : r.id; render(); } },
        el('span', { class: 'nm' }, title(r)),
        here ? el('span', { class: 'kw' }, t('km', { d: nf(r.km, r.km < 10 ? 1 : 0) })) : r.kw ? el('span', { class: 'kw' }, nf(r.kw, 1) + ' kW', el('small', null, t('upTo'))) : null,
        el('span', { class: 'where' }, where(r)),
        el('span', { class: 'ask' }, svg(mark(r)), el('span', null, asks(r).map(function (a, i) { return [i ? el('br') : null, a]; }))),
        r.life || r.access === 'customers' ? el('span', { class: 'line' }, r.life ? el('span', { class: 'tag' }, t(r.life)) : null,
          r.access === 'customers' ? el('span', { class: 'tag warn' }, t('customers')) : null) : null,
        el('span', { class: 'age' }, age(r))));
    if (open) li.appendChild(detail(r, id));
    return li;
  }
  function link(href, text, cls) { return el('a', { class: 'btn' + (cls || ''), href: href, target: '_blank', rel: 'noopener noreferrer' }, text); }
  // Every row has a page on olh'o'posto, for comments and photos: it makes them from the
  // network model (`toConfirm`). A lead that came in since its last import may wait an hour.
  // A row with no `oop` (data from before, or a run without the umap) has no page yet:
  // its first photo makes one (we fill in the name and where), and comments wait for it.
  function oop(r) {
    var en = N.lang() === 'en', to = 'https://olhaoposto.ocarroeletrico.com' + (en ? '/en' : ''), enc = encodeURIComponent, id = r.picked || r.oop;
    if (!id) return [link(to + (en ? '/stations/add' : '/postos/adicionar') + '?nome=' + enc([title(r), r.lead && r.lead.place, r.city].filter(Boolean).join(', ').slice(0, 120)) + '&lat=' + r.lat + '&lon=' + r.lon, t('photo'))];
    return [link(to + (en ? '/stations/' : '/postos/') + enc(id) + '#comentarios', t('comment')),
      link(to + (en ? '/upload' : '/enviar') + '?posto=' + enc(id), t('photo'))];
  }
  function detail(r, id) {
    var ll = r.lat + ',' + r.lon, dl = el('dl'), osm = 'https://www.openstreetmap.org/';
    var add = function (k, v) { if (v) N.add(dl, [el('dt', null, t(k)), el('dd', null, v)]); };
    var acts = el('div', { class: 'actions' }), fill = function () { N.add(N.clear(acts), [oop(r), r.el ? link(osm + r.el, t('osm')) : null, link('https://t.me/chatpostoscarregamento', t('telegram'))]); };
    fill();
    add('dCode', (r.codes || []).join(', '));
    add('dSockets', r.n ? nf(r.n) + (r.conns ? ' (' + r.conns.map(function (c) { return CONN[c] || c; }).join(', ') + ')' : '') : null);
    if (!r.lead) add('dNap', t(r.nap ? 'yes' : 'no'));
    add('dBeside', r.lead && r.lead.beside);
    add('dCoord', ll);
    return el('div', { class: 'detail', id: id },
      el('div', { class: 'actions actions-top' },
        link('https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(ll), t('go'), ' primary'),
        el('button', { class: 'btn', type: 'button', onclick: function () { onMap(r); } }, t('onMap')),
        el('button', { class: 'btn', type: 'button', onclick: function () { onMap(r, true); } }, t('street'))),
      r.by ? el('p', { class: 'small' }, t(r.lead ? 'byWorks' : 'byNap', { m: nf(r.byM), id: r.by }), ' ',
        r.lead ? el('a', { href: osm + r.by, target: '_blank', rel: 'noopener noreferrer' }, t('osm')) : null) : null,
      dl,
      r.raw ? [el('h3', null, t('dRaw')), r.raw.map(function (x) { return el('blockquote', { class: 'small muted', lang: 'pt' }, '«' + x + '»'); })] : null,
      el('h3', null, t('been')),
      el('p', { class: 'small muted' }, (r.picked || r.oop ? '' : t('noPage') + ' ') + t(r.lead ? 'beenMap' : 'beenOsm')),
      (r.tasks || []).some(function (k) { return PAY[k]; }) ? el('p', { class: 'small' }, t('payHint')) : null,
      // Several NAP sites in one card, each with its own page on olh'o'posto.
      r.sites ? el('label', { class: 'small which' }, t('which'), el('select', { onchange: function (e) { r.picked = e.target.value; fill(); } },
        r.sites.map(function (s) { return el('option', { value: s.id, selected: s.id === (r.picked || r.oop) ? '' : null }, s.code); }))) : null,
      acts);
  }
  function inView(r) { return r.lon >= view[0] && r.lon <= view[2] && r.lat >= view[1] && r.lat <= view[3]; }
  function inGroup(r, g) { return (r.tasks || []).some(function (k) { return groupOf[k] === g; }); }
  function kindOk(r) {
    if (r.lead) return F.lead && !F.group && !(F.unseen && r.lead.found === 'empty');
    if (F.group) return F.doubt && inGroup(r, F.group);
    return F.doubt;
  }
  function textOk(r) { return !F.q || norm(F.q).split(/\s+/).every(function (w) { return r.txt.indexOf(w) >= 0; }); }
  // First what may not be there at all, then the oldest; a lead with nothing on site goes last.
  function rank(r) { return inGroup(r, 'exists') ? 0 : r.lead && r.lead.found === 'empty' ? 2 : 1; }
  function seen(r) { return r.ts || r.lead && r.lead.seen || ''; }
  function apply(fit) {
    // No date, no place in an order by date: those go last, both ways.
    var s = $('sort').value, byDate = function (a, b, dir) {
      var x = seen(a), y = seen(b);
      return x === y ? 0 : !x ? 1 : !y ? -1 : x < y ? -dir : dir;
    };
    result = rows.filter(function (r) { return kindOk(r) && textOk(r); }).sort(
      s === 'near' ? function (a, b) { return a.km - b.km; } : s === 'new' ? function (a, b) { return byDate(a, b, -1); }
        : s === 'old' ? function (a, b) { return byDate(a, b, 1); } : function (a, b) { return rank(a) - rank(b) || byDate(a, b, 1); });
    shown = PAGE; pin = null;
    if (openId && result.indexOf(byId[openId]) < 0) openId = null;   // filtered out: its card goes too
    if (fit) { if (F.q && result.length) fitTo(result); else { view = VIEWS.mainland.slice(); square(); } moved = false; glFit(); }
    controls(); render();
  }
  function controls() {
    var some = rows.filter(textOk), n = function (f) { return nf(some.filter(f).length); };
    var counts = { doubt: n(function (r) { return !r.lead; }), lead: n(function (r) { return !!r.lead; }) };
    var at = document.activeElement && document.activeElement.getAttribute('data-k');
    var kinds = hasLeads ? KINDS : [];   // one kind alone is nothing to choose from
    var ic = { doubt: { k: 'doubt', sign: ASK }, lead: { k: 'lead', sign: SIGN.lead } };
    N.add(N.clear($('kinds')), kinds.map(function (k) {
      return el('button', { class: 'btn', type: 'button', 'data-k': k, 'aria-pressed': String(F[k]), onclick: function () {
        F[k] = !F[k];
        if (!kinds.some(function (x) { return F[x]; })) kinds.forEach(function (x) { F[x] = x !== k; });
        if (k !== 'doubt' || !F.doubt) F.group = null;
        apply();
      } }, svg(ic[k]), t(k), el('b', null, counts[k]));
    }));
    // The card shows the same counts, and no lead chip when there are no leads.
    $('cacaDoubt').textContent = counts.doubt;
    $('cacaLead').textContent = counts.lead;
    $('cacaLeadChip').hidden = !hasLeads;
    N.add(N.clear($('subs')), [GROUPS.map(function (g) {
      return el('button', { class: 'btn sm', type: 'button', 'data-k': g, 'aria-pressed': String(F.group === g), onclick: function () { F.group = F.group === g ? null : g; if (F.group) F.doubt = true; apply(); } },
        t('g_' + g), el('small', null, n(function (r) { return inGroup(r, g); })));
    }), hasLeads ? el('button', { class: 'btn sm', type: 'button', 'data-k': 'unseen', 'aria-pressed': String(F.unseen), onclick: function () { F.unseen = !F.unseen; apply(); } },
      t('unseen'), el('small', null, n(function (r) { return r.lead && r.lead.found === 'empty'; }))) : null]);
    if (at) { var b = document.querySelector('.cf [data-k="' + at + '"]'); if (b) b.focus({ preventScroll: true }); }
  }
  function render() {
    listed = moved ? result.filter(inView) : result;
    var n = listed.length, none = !n && rows.length > 0, ul = $('sites'), f = document.activeElement, had = f && f.closest && f.closest('.site') && f.closest('.site').getAttribute('data-id');
    if (failed) $('mapNote').textContent = t('fail');   // phones open on the map, without the list
    $('resH').textContent = failed ? t('fail') : (n === 1 ? t('n1') : t('nN', { n: nf(n) })) + (moved ? t('inView') : '');
    // The one picked on the map goes to the top of the list.
    var i = listed.findIndex(function (r) { return r.id === pin; });
    if (i > 0) listed = [listed[i]].concat(listed.slice(0, i), listed.slice(i + 1));
    N.add(N.clear(ul), !none ? listed.slice(0, shown).map(function (r) { return card(r, 'd'); }) : el('li', { class: 'empty' }, t('none')));
    $('more').hidden = shown >= n;
    $('mapNone').hidden = !none; $('mapNone').textContent = none ? t('none') : '';   // phones do not see the list from here
    var o = openId && byId[openId], sh = $('sheet');
    sh.hidden = !(o && phone() && document.body.getAttribute('data-view') === 'map');
    N.clear(sh); if (!sh.hidden) sh.appendChild(el('ul', { class: 'sites' }, card(o, 's')));
    if (had) { var b = [].filter.call(document.querySelectorAll('.site[data-id] > button'), function (x) { return x.parentNode.getAttribute('data-id') === had && x.offsetParent; })[0]; if (b) b.focus({ preventScroll: true }); }
    draw(); glSync();
  }
  function show(v) {
    document.body.setAttribute('data-view', v);
    document.querySelectorAll('.cf-views [data-v]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-v') === v)); });
    render(); if (v === 'map' && gl) gl.resize();
  }
  function pick(r) {
    openId = pin = r.id;
    if (moved && !inView(r)) { view = [r.lon - .05, r.lat - .05, r.lon + .05, r.lat + .05]; square(); glFit(); }
    render();
    if (phone()) $('sheet').scrollIntoView({ block: 'nearest' }); else $('results').scrollTop = 0;
  }
  // `street`: the detailed map, close enough to see where it stands (as on Procurar).
  function onMap(r, street) {
    if (document.body.getAttribute('data-view') !== 'map') show('map');
    var d = street ? .002 : .05;
    openId = r.id; view = [r.lon - d, r.lat - d, r.lon + d, r.lat + d]; square(); go();
    if (!street) glFit(); else if (gl) gl.fly([r.lon, r.lat], 17); else if ($('mDetail').disabled) asked = r; else detailed(true, r);
    if (phone()) window.scrollTo(0, 0);
  }

  // ---- the simple map: outline, roads and names, as on Procurar ----
  var cv = $('map'), dpr = 1, hits = [], outline = null, base = null, gt;
  function proj() {
    var k = Math.cos((view[1] + view[3]) / 2 * Math.PI / 180), sc = Math.min(cv.width / ((view[2] - view[0]) * k), cv.height / (view[3] - view[1]));
    var ox = (cv.width - (view[2] - view[0]) * k * sc) / 2, oy = (cv.height - (view[3] - view[1]) * sc) / 2;
    return { x: function (l) { return ox + (l - view[0]) * k * sc; }, y: function (l) { return oy + (view[3] - l) * sc; },
      lon: function (x) { return view[0] + (x - ox) / k / sc; }, lat: function (y) { return view[3] - (y - oy) / sc; }, sc: sc, k: k };
  }
  // The view takes the canvas's shape, so the list holds exactly what the map shows.
  function square() { if (cv.width) { var p = proj(); view = [p.lon(0), p.lat(cv.height), p.lon(cv.width), p.lat(0)]; } }
  function fitTo(list) {
    var lon = list.map(function (r) { return r.lon; }), lat = list.map(function (r) { return r.lat; });
    var b = [Math.min.apply(null, lon), Math.min.apply(null, lat), Math.max.apply(null, lon), Math.max.apply(null, lat)];
    var px = Math.max((b[2] - b[0]) * .15, .004), py = Math.max((b[3] - b[1]) * .15, .004);
    view = [b[0] - px, b[1] - py, b[2] + px, b[3] + py]; square();
  }
  function zoom(f, x, y) {
    if (gl) { gl.zoomBy(f < 1 ? 1 : -1); return; }
    var p = proj(), lo = x == null ? (view[0] + view[2]) / 2 : p.lon(x), la = y == null ? (view[1] + view[3]) / 2 : p.lat(y), s = (view[3] - view[1]) * f;
    if (s > 14 || s < .004) return;
    view = [lo - (lo - view[0]) * f, la - (la - view[1]) * f, lo + (view[2] - lo) * f, la + (view[3] - la) * f]; go();
  }
  // The map moved: draw now, redo the list when it stops.
  function go() {
    asked = true; moved = true; draw(); clearTimeout(gt);
    gt = setTimeout(function () { shown = PAGE; if (openId && !(byId[openId] && inView(byId[openId]))) openId = pin = null; render(); }, 160);
  }
  var ROAD_AT = [6.5, 3.2, 1.3], ROAD_W = [1.5, 1.2, 1], PLACE_AT = [6.5, 2.4, .7, .22], PLACE_PX = [14, 13, 12, 11];
  function draw() {
    var w = cv.clientWidth, h = cv.clientHeight; if (!w || gl) return;
    dpr = window.devicePixelRatio || 1;
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); square(); }
    var g = cv.getContext('2d'), p = proj(), span = view[3] - view[1], c = colors();
    g.clearRect(0, 0, cv.width, cv.height);
    if (outline) {
      g.fillStyle = c.land; g.strokeStyle = c.line; g.lineWidth = dpr;
      Object.keys(outline).forEach(function (k) { outline[k].forEach(function (ring) {
        g.beginPath(); ring.forEach(function (q, i) { g[i ? 'lineTo' : 'moveTo'](p.x(q[0]), p.y(q[1])); });
        g.closePath(); g.fill(); g.globalAlpha = .25; g.stroke(); g.globalAlpha = 1; }); });
    }
    if (base) {
      g.save(); g.lineCap = g.lineJoin = 'round'; g.strokeStyle = c.line; g.globalAlpha = .5;
      for (var cl = 2; cl >= 0; cl--) {
        if (span > ROAD_AT[cl]) continue;
        g.lineWidth = ROAD_W[cl] * dpr * (span < .3 ? 1.8 : 1); g.beginPath();
        base.roads.forEach(function (r) {
          if (r.c !== cl || r.b[2] < view[0] || r.b[0] > view[2] || r.b[3] < view[1] || r.b[1] > view[3]) return;
          for (var j = 0; j < r.f.length; j += 2) g[j ? 'lineTo' : 'moveTo'](p.x(r.f[j]), p.y(r.f[j + 1]));
        });
        g.stroke();
      }
      g.restore();
    }
    // Marks that would cover each other become one, with how many, until zoomed in.
    var size = 22 * dpr, gap = span < .012 ? 0 : 28 * dpr, ms = [], sel = null;
    result.forEach(function (r) {
      var x = p.x(r.lon), y = p.y(r.lat); if (x < -20 || y < -20 || x > cv.width + 20 || y > cv.height + 20) return;
      if (r.id === openId) { sel = { x: x, y: y, l: [r] }; return; }
      var o = gap && ms.find(function (m) { return Math.abs(m.x - x) < gap && Math.abs(m.y - y) < gap; });
      if (o) o.l.push(r); else ms.push({ x: x, y: y, l: [r] });
    });
    if (sel) ms.push(sel);
    if (base) names(g, p, c, span, ms);
    ms.forEach(function (m) {
      var n = m.l.length;
      m.r = n > 1 ? (n > 99 ? 19 : n > 9 ? 16 : 13.5) * dpr : size / 2;
      if (n === 1) {
        if (m === sel) { g.strokeStyle = c.ink; g.lineWidth = 3 * dpr; g.beginPath(); g.arc(m.x, m.y, size * .85, 0, 7); g.stroke(); }
        paint(g, mark(m.l[0]), m.x, m.y, size, c); return;
      }
      var lw = 4 * dpr, a = -Math.PI / 2, gapA = 2 * dpr / m.r, by = KINDS.map(function (k) { return m.l.filter(function (r) { return mark(r).k === k; }).length; });
      var parts = by.filter(Boolean).length;
      g.fillStyle = c.land; g.beginPath(); g.arc(m.x, m.y, m.r + 1.5 * dpr, 0, 7); g.fill(); g.lineWidth = lw;
      KINDS.forEach(function (k, i) {
        if (!by[i]) return; var b = a + 2 * Math.PI * by[i] / n;
        g.strokeStyle = c[k]; g.beginPath(); g.arc(m.x, m.y, m.r - lw / 2, a + (parts > 1 ? gapA / 2 : 0), b - (parts > 1 ? gapA / 2 : 0)); g.stroke(); a = b;
      });
      g.font = '800 ' + 12.5 * dpr + 'px ' + c.fam; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = c.fg; g.fillText(String(n), m.x, m.y + dpr * .8);
    });
    if (here) { g.fillStyle = c.ink; g.strokeStyle = c.land; g.lineWidth = 3 * dpr; g.beginPath(); g.arc(p.x(here.lon), p.y(here.lat), 7 * dpr, 0, 7); g.stroke(); g.fill(); }
    hits = ms;
    g.font = '600 ' + 11 * dpr + 'px ' + c.fam; g.textAlign = 'right'; g.textBaseline = 'bottom'; g.strokeStyle = c.land; g.lineWidth = 3 * dpr; g.fillStyle = c.line;
    g.strokeText('© OpenStreetMap', cv.width - 6 * dpr, cv.height - 4 * dpr); g.fillText('© OpenStreetMap', cv.width - 6 * dpr, cv.height - 4 * dpr);
  }
  function names(g, p, c, span, ms) {
    var placed = ms.map(function (m) { return [m.x - 14 * dpr, m.y - 14 * dpr, 28 * dpr, 28 * dpr]; }), n = 0;
    g.save(); g.textAlign = 'left'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = c.land; g.fillStyle = c.fg; g.lineWidth = 3 * dpr;
    for (var i = 0; i < base.places.length && n < 70; i++) {
      var q = base.places[i], k = q[3]; if (span > PLACE_AT[k] || q[1] < view[0] || q[1] > view[2] || q[2] < view[1] || q[2] > view[3]) continue;
      var px = PLACE_PX[k] * dpr, x = p.x(q[1]), y = p.y(q[2]); g.font = (k < 2 ? '700 ' : '600 ') + px + 'px ' + c.fam;
      var b = [x - 4 * dpr, y - px / 2, g.measureText(q[0]).width + 12 * dpr, px];
      if (b[0] + b[2] > cv.width || placed.some(function (o) { return b[0] < o[0] + o[2] && b[0] + b[2] > o[0] && b[1] < o[1] + o[3] && b[1] + b[3] > o[1]; })) continue;
      placed.push(b); n++; g.globalAlpha = .6; g.beginPath(); g.arc(x, y, 2 * dpr, 0, 7); g.fill(); g.globalAlpha = .85; g.strokeText(q[0], x + 6 * dpr, y); g.fillText(q[0], x + 6 * dpr, y);
    }
    g.restore();
  }
  // Drag, pinch, wheel and tap.
  var fingers = {}, from = null, far = false;
  function pos(e) { var b = cv.getBoundingClientRect(); return [(e.clientX - b.left) * dpr, (e.clientY - b.top) * dpr]; }
  cv.addEventListener('pointerdown', function (e) { try { cv.setPointerCapture(e.pointerId); } catch (_) {} fingers[e.pointerId] = pos(e); if (Object.keys(fingers).length === 1) { from = pos(e); far = false; } cv.classList.add('drag'); });
  cv.addEventListener('pointermove', function (e) {
    var a = fingers[e.pointerId], b = pos(e); if (!a) return;
    var other = Object.keys(fingers).filter(function (k) { return +k !== e.pointerId; })[0];
    if (other) {
      var o = fingers[other], d0 = Math.hypot(a[0] - o[0], a[1] - o[1]), d1 = Math.hypot(b[0] - o[0], b[1] - o[1]);
      far = true; fingers[e.pointerId] = b; if (d0 && d1) zoom(d0 / d1, (b[0] + o[0]) / 2, (b[1] + o[1]) / 2); return;
    }
    if (!far && Math.hypot(b[0] - from[0], b[1] - from[1]) < 5 * dpr) return;
    far = true; var p = proj(), dx = (b[0] - a[0]) / p.k / p.sc, dy = (b[1] - a[1]) / p.sc; fingers[e.pointerId] = b;
    view = [view[0] - dx, view[1] + dy, view[2] - dx, view[3] + dy]; go();
  });
  ['pointerup', 'pointercancel'].forEach(function (type) { cv.addEventListener(type, function (e) {
    var tap = type === 'pointerup' && !far && Object.keys(fingers).length === 1, a = pos(e);
    delete fingers[e.pointerId]; cv.classList.remove('drag');
    if (!tap) return;
    var m = hits.map(function (h) { return [Math.hypot(h.x - a[0], h.y - a[1]), h]; }).filter(function (h) { return h[0] < h[1].r + 8 * dpr; }).sort(function (x, y) { return x[0] - y[0]; })[0];
    if (!m) { if (openId) { openId = pin = null; render(); } return; }
    if (m[1].l.length > 1) { fitTo(m[1].l); go(); } else pick(m[1].l[0]);
  }); });
  cv.addEventListener('wheel', function (e) { e.preventDefault(); var b = pos(e); zoom(Math.exp(Math.max(-80, Math.min(80, e.deltaY)) * .0035), b[0], b[1]); }, { passive: false });

  // ---- "Mapa detalhado" (mapa.mjs): the streets, only when asked for ----
  // `asked`: where someone asked to look while it loads, a site or (true) the view.
  var gl = null, glKeys = {}, asked = null;
  function glKey(r) { var m = mark(r), k = [m.k, m.empty ? 'e' : '', m.sign === ASK ? 'q' : ''].join('-'); glKeys[k] = m; return k; }
  function glSite(r) { return { ext: r.id, lat: r.lat, lon: r.lon, k: glKey(r) }; }
  function glSync() { if (gl) gl.update({ sites: result.map(glSite), groups: [], selected: openId, here: here }); }
  function glFit() { asked = true; if (gl) gl.fit([[view[0], view[1]], [view[2], view[3]]]); }
  function isDark() { var th = document.documentElement.getAttribute('data-theme'); return th ? th === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches; }
  function detailed(on, at) {
    var b = $('mDetail'), note = $('mapNote'), quiet = function () { note.hidden = !failed; if (failed) note.textContent = t('fail'); };
    if (!on) { if (gl) gl.remove(); gl = null; b.setAttribute('aria-pressed', 'false'); $('mapgl').hidden = true; cv.hidden = false; quiet(); square(); draw(); return; }
    b.disabled = true; note.hidden = false; note.textContent = t('glLoad'); rows.forEach(glKey);
    var lang = N.lang(), dark = isDark(); asked = null;
    import('./mapa.mjs').then(function (m) {
      $('mapgl').hidden = false; cv.hidden = true;
      return m.open({ box: $('mapgl'), bounds: at ? undefined : [[view[0], view[1]], [view[2], view[3]]], center: at && [at.lon, at.lat], zoom: at && 17, lang: lang, dark: dark, sites: result.map(glSite), groups: [], statusOf: function (s) { return s.k; },
        statuses: Object.keys(glKeys), selected: openId, here: here, ink: colors().ink, locIcon: function () {}, onPickLoc: function () {}, powerInfo: function () {},
        icon: function (k, px) { var c = document.createElement('canvas'); c.width = c.height = px; var g = c.getContext('2d'); paint(g, glKeys[k], px / 2, px / 2, px * .84, colors()); return g.getImageData(0, 0, px, px); },
        onPick: function (id) { if (byId[id]) pick(byId[id]); },
        onMove: function (v) { if (gl) { view = v; go(); } } });
    }).then(function (map) { gl = map; b.setAttribute('aria-pressed', 'true'); quiet(); glSync();
      // What changed while it loaded: where to look, the language, the theme.
      if (asked === true) glFit(); else if (asked) gl.fly([asked.lon, asked.lat], 17);
      if (lang !== N.lang() || dark !== isDark()) repaint(); })
      .catch(function () { $('mapgl').hidden = true; cv.hidden = false; gl = null; note.textContent = t('glFail'); draw(); })
      .then(function () { b.disabled = false; });
  }

  // Whichever comes last, the rows or the position, works them out.
  function distances() {
    if (!here) return;
    var k = Math.cos(here.lat * Math.PI / 180);
    rows.forEach(function (r) { r.km = 111.32 * Math.hypot(r.lat - here.lat, (r.lon - here.lon) * k); });
  }

  // ---- controls ----
  var qt;
  $('q').addEventListener('input', function () { clearTimeout(qt); qt = setTimeout(function () { F.q = $('q').value.trim(); openId = null; apply(true); }, 180); });
  $('search').addEventListener('submit', function (e) { e.preventDefault(); });
  $('sort').addEventListener('change', function () { apply(); });
  $('more').addEventListener('click', function () { shown += PAGE; render(); });
  document.querySelectorAll('.cf-views [data-v]').forEach(function (b) { b.addEventListener('click', function () { show(b.getAttribute('data-v')); }); });
  $('zIn').addEventListener('click', function () { zoom(.55); });
  $('zOut').addEventListener('click', function () { zoom(1.8); });
  $('mDetail').addEventListener('click', function () { detailed(!gl); });
  document.querySelectorAll('.maptools [data-region]').forEach(function (b) { b.addEventListener('click', function () { view = VIEWS[b.getAttribute('data-region')].slice(); square(); glFit(); go(); }); });
  $('near').addEventListener('click', function () {
    var no = function () { $('geo').textContent = t('geoNo'); $('geo').hidden = false; $('q').focus(); };
    if (!navigator.geolocation) { no(); return; }
    navigator.geolocation.getCurrentPosition(function (p) {
      here = { lat: p.coords.latitude, lon: p.coords.longitude };
      distances();
      $('geo').hidden = true; offer('near', true); $('sort').value = 'near';
      view = [here.lon - .3, here.lat - .3, here.lon + .3, here.lat + .3]; square(); glFit(); moved = true; openId = null; apply();
    }, no, { timeout: 10000 });
  });
  // The tooltip: hover or focus shows it, a tap toggles it, Escape closes it.
  var tip = $('tipBtn').parentNode, tipOn = function (v) { tip.classList.toggle('open', v); };
  tip.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') tipOn(true); });
  tip.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') tipOn(false); });
  $('tipBtn').addEventListener('focus', function () { if ($('tipBtn').matches(':focus-visible')) tipOn(true); });
  $('tipBtn').addEventListener('blur', function () { tipOn(false); });
  $('tipBtn').addEventListener('click', function () { if (!window.matchMedia('(hover: hover)').matches) tipOn(!tip.classList.contains('open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') tipOn(false); });

  function words() {
    var lg = hasLeads ? [[{ k: 'doubt', sign: ASK }, 'lgDoubt'], [{ k: 'lead', sign: SIGN.lead }, 'lgLead'], [{ k: 'lead', empty: true, sign: SIGN.empty }, 'lgEmpty']] : [];
    $('kinds').hidden = $('legend').hidden = !hasLeads;
    N.add(N.clear($('legend')), lg.map(function (x) { return el('li', null, svg(x[0]), t(x[1])); }));
    var cr = $('credit'); cr.hidden = !hasLeads; N.clear(cr);
    if (hasLeads) t('credit', { a: '\u0000' }).split('\u0000').forEach(function (s, i) {
      if (i) cr.appendChild(el('a', { href: 'https://umap.openstreetmap.fr/pt-pt/map/caca-aos-postos-de-carregamento_1386222', target: '_blank', rel: 'noopener' }, t('creditName')));
      cr.appendChild(document.createTextNode(s));
    });
    controls(); render();
  }
  function syncPlay() {
    var a = $('cacaPlay');
    if (a) a.href = N.lang() === 'en' ? 'https://cabosolto.ocarroeletrico.com/en/' : 'https://cabosolto.ocarroeletrico.com/';
  }
  syncPlay();
  function repaint() { if (gl) gl.theme(isDark(), N.lang()); else draw(); }
  document.body.setAttribute('data-view', 'map');
  N.onLang(syncPlay);
  N.onLang(words);
  var rt, small = phone();
  new ResizeObserver(function () {
    if (gl) gl.resize(); else draw();
    // The map may hold other chargers now, and the list follows it; the open card moves
    // between the list and the sheet.
    clearTimeout(rt); rt = setTimeout(function () { if (moved || small !== phone()) { small = phone(); render(); } }, 160);
  }).observe($('mapbox'));
  new MutationObserver(repaint).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme', 'data-vision', 'lang'] });
  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', repaint);
  N.load('outline').then(function (o) { outline = o.outline; draw(); }).catch(function () {});
  N.load('basemap').then(function (b) {
    base = { places: b.places, roads: b.roads.map(function (r) {
      var f = r[1], x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (var i = 0; i < f.length; i += 2) { x0 = Math.min(x0, f[i]); x1 = Math.max(x1, f[i]); y0 = Math.min(y0, f[i + 1]); y1 = Math.max(y1, f[i + 1]); }
      return { c: r[0], f: f, b: [x0, y0, x1, y1] };
    }) };
    draw();
  }).catch(function () {});
  N.load('confirmar').then(function (d) {
    rows = d.rows; groupOf = d.groups; hasLeads = rows.some(function (r) { return r.src === 'umap'; });
    rows.forEach(function (r) {
      if (r.src === 'umap' && !r.lead) r.lead = {};
      byId[r.id] = r;
      r.txt = norm([r.name, r.op, r.city, r.lead && r.lead.place, (r.codes || []).join(' '), (r.raw || []).join(' ')].join(' '));
    });
    // Without edit dates (an OSM copy from before them) there is no order by date.
    if (!rows.some(function (r) { return r.ts; })) ['old', 'new'].forEach(function (v) { offer(v, false); });
    distances(); words(); apply();
    $('mDetail').disabled = false;   // not before: it takes the marks from the rows
  }).catch(function () { failed = true; $('mapNote').hidden = false; render(); });
  if (document.fonts) document.fonts.ready.then(draw);
})();
