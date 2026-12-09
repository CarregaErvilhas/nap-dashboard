// "Energia vendida": an estimate of the kWh each site sells, from the time its
// sockets spend charging (scripts/energy_model.py). Two views: the Rede >
// Energia section (stats.json `energy`) and one block in Procurar's site
// detail (sites.json: each site's `en` and the national `energy_site`).
// Never a measurement: every figure says so, and comes with its range.
(function () {
  'use strict';
  var N = window.NAP, t = N.t, el = N.el;
  N.addStrings({
    enTitle: 'Energia vendida (estimativa)', enLead: 'Quanta energia cada posto vende, estimada a partir do tempo que as tomadas passam a carregar. Não é uma medição: cada número vem com o seu intervalo.', enScope: 'Rede', enAll: 'Todas as redes', enMobie: 'Só MOBI.E', enFora: 'Fora da MOBI.E',
    enKDay: 'Energia por dia', enKDayS: 'entre {lo} e {hi} MWh', enKDayAll: '{m} MOBI.E · {f} fora',
    enKSess: 'Sessões por dia', enKSessS: '≈ {k} kWh por sessão', enKDc: 'Em carregadores DC', enKDcS: 'da energia',
    enKIdle: 'Postos sem sessões', enKIdleS: 'de {n} ({p} %), nos últimos {d} dias',
    enTop: 'Os {n} postos que mais vendem', enTopNote: 'MWh em 30 dias, ao ritmo dos últimos {d} dias; entre parêntesis, o intervalo.',
    enColSite: 'Posto', enColOp: 'Operador', enColCity: 'Localidade', enColMwh: 'MWh em 30 dias', enColSess: 'Sessões por dia',
    enFora1: 'fora da MOBI.E', enNoOp: 'Sem operador no NAP',
    enOps: 'Quem vende: MWh em 30 dias, por operador', enOpsMore: 'E mais {n} operadores.',
    enConc: 'Poucos postos vendem quase tudo', enConcTxt: 'Os 10 % de postos que mais vendem levam {a} % da energia. Metade dos postos leva {b} %.',
    enConcAxis: 'Eixo horizontal: % dos postos, do que mais vende para o que menos vende. Vertical: % da energia.',
    enHours: 'A que horas se carrega, em todas as redes: MWh por hora do dia', enHoursNote: 'Hora de Portugal continental, média dos últimos {d} dias.',
    enHour: 'Hora', enAc: 'AC', enDc: 'DC', enTable: 'Ver como tabela',
    enCls: 'Por classe de potência, em todas as redes', enClsN: 'Tomadas', enClsKwh: 'kWh por tomada por dia', enClsSess: 'Sessões por tomada por dia',
    cls_ac7: 'AC até 7,4 kW', cls_ac: 'AC acima de 7,4 kW', cls_dc: 'DC abaixo de 100 kW', cls_dc100: 'DC de 100 kW ou mais',
    enHow: 'Como se calcula',
    enHow1: 'O NAP diz quando cada tomada está a carregar, nunca quantos kWh passaram. Cada período seguido a carregar conta como uma sessão.',
    enHow2: 'Energia de uma sessão = duração × potência média, com um teto por sessão. AC: a potência da tomada, até 7,4 kW, e no máximo 30 kWh. DC: 80 % da potência da tomada, até 70 kW, e no máximo 40 kWh. O teto segura as tomadas que ficam dias a dizer "a carregar".',
    enHow3: 'O intervalo vem de dois carros médios diferentes: um mais lento, com tetos de 25 e 30 kWh, e um mais rápido, até 11 kW em AC e 90 kW em DC, com tetos de 40 e 50 kWh.',
    enHow4: 'Uma versão anterior deste modelo, comparada com os totais mensais que a MOBI.E publica, ficou entre 7 % abaixo e 12 % acima em quatro meses de 2026; esta dá cerca de 5 % mais nas mesmas semanas. Fora da MOBI.E (Tesla, Continente e outros) não há um total publicado com que comparar.',
    enHow5: 'Janela: {a} a {b}, {d} dias com leituras. Os estados são declarados pelos operadores ao NAP (IMT / MOBI.E) e guardados pelo AmpereArchive. Uso não comercial.',
    enBlockTitle: 'Energia vendida (estimativa)',
    enBig: '≈ {v} em 30 dias', enRange: 'entre {lo} e {hi}', enSessDay: '≈ {s} sessões por dia',
    enPerSock: '{k} kWh por tomada e por dia. A média nacional das tomadas {c} é {m}.',
    enRankAll: '{r}.º do país', enRankMobie: '{r}.º na MOBI.E', enRankFora: '{r}.º fora da MOBI.E',
    enBlockNote: 'Ao ritmo dos últimos {d} dias. Estimada a partir do tempo que as tomadas passam a carregar, não medida.',
    enBlockHow: 'Como se calcula'
  }, {
    enTitle: 'Energy sold (estimate)', enLead: 'How much energy each site sells, estimated from the time its sockets spend charging. It is not a measurement: every figure comes with its range.', enScope: 'Network', enAll: 'All networks', enMobie: 'MOBI.E only', enFora: 'Outside MOBI.E',
    enKDay: 'Energy per day', enKDayS: 'between {lo} and {hi} MWh', enKDayAll: '{m} MOBI.E · {f} outside',
    enKSess: 'Sessions per day', enKSessS: '≈ {k} kWh per session', enKDc: 'On DC chargers', enKDcS: 'of the energy',
    enKIdle: 'Sites with no sessions', enKIdleS: 'of {n} ({p}%), over the last {d} days',
    enTop: 'The {n} sites that sell the most', enTopNote: 'MWh in 30 days at the rate of the last {d} days; in brackets, the range.',
    enColSite: 'Site', enColOp: 'Operator', enColCity: 'Town', enColMwh: 'MWh in 30 days', enColSess: 'Sessions per day',
    enFora1: 'outside MOBI.E', enNoOp: 'No operator in the NAP',
    enOps: 'Who sells: MWh in 30 days, by operator', enOpsMore: 'And {n} more operators.',
    enConc: 'A few sites sell almost everything', enConcTxt: 'The 10% of sites that sell the most take {a}% of the energy. Half of the sites take {b}%.',
    enConcAxis: 'Horizontal axis: % of sites, from the one that sells the most to the one that sells the least. Vertical: % of the energy.',
    enHours: 'When people charge, all networks: MWh per hour of the day', enHoursNote: 'Mainland Portugal time, average of the last {d} days.',
    enHour: 'Hour', enAc: 'AC', enDc: 'DC', enTable: 'View as a table',
    enCls: 'By power class, all networks', enClsN: 'Sockets', enClsKwh: 'kWh per socket per day', enClsSess: 'Sessions per socket per day',
    cls_ac7: 'AC up to 7.4 kW', cls_ac: 'AC above 7.4 kW', cls_dc: 'DC below 100 kW', cls_dc100: 'DC 100 kW or more',
    enHow: 'How it is worked out',
    enHow1: 'The NAP says when each socket is charging, never how many kWh went through. Each stretch of charging counts as one session.',
    enHow2: 'Energy of a session = duration × average power, with a cap per session. AC: the socket\'s power, up to 7.4 kW, and at most 30 kWh. DC: 80% of the socket\'s power, up to 70 kW, and at most 40 kWh. The cap holds back the sockets that say "charging" for days.',
    enHow3: 'The range comes from two different average cars: a slower one, with caps of 25 and 30 kWh, and a faster one, up to 11 kW on AC and 90 kW on DC, with caps of 40 and 50 kWh.',
    enHow4: 'An earlier version of this model, against the monthly totals MOBI.E publishes, came out between 7% below and 12% above over four months of 2026; this one gives about 5% more over the same weeks. Outside MOBI.E (Tesla, Continente and others) there is no published total to compare with.',
    enHow5: 'Window: {a} to {b}, {d} days with reads. The statuses are declared by the operators to the NAP (IMT / MOBI.E) and kept by the AmpereArchive. Non-commercial use.',
    enBlockTitle: 'Energy sold (estimate)',
    enBig: '≈ {v} in 30 days', enRange: 'between {lo} and {hi}', enSessDay: '≈ {s} sessions per day',
    enPerSock: '{k} kWh per socket per day. The national average for {c} sockets is {m}.',
    enRankAll: '#{r} in the country', enRankMobie: '#{r} on MOBI.E', enRankFora: '#{r} outside MOBI.E',
    enBlockNote: 'At the rate of the last {d} days. Estimated from the time the sockets spend charging, not measured.',
    enBlockHow: 'How it is worked out'
  });

  var NS = 'http://www.w3.org/2000/svg';
  var SCOPES = [['all', 'enAll'], ['mobie', 'enMobie'], ['fora', 'enFora']];
  var scope = 'all';

  function mwh(v) { return N.nf(v, v < 10 ? 1 : 0); }
  // kWh in 30 days, as MWh from 1 MWh up.
  function energy30(kwhDay) {
    var k = kwhDay * 30;
    return k >= 1000 ? N.nf(k / 1000, k < 10000 ? 1 : 0) + ' MWh' : N.nf(k, 0) + ' kWh';
  }
  function day(iso) {
    try { return new Intl.DateTimeFormat(N.lang() === 'en' ? 'en-GB' : 'pt-PT', { day: 'numeric', month: 'long' }).format(new Date(iso)); }
    catch (e) { return String(iso).slice(0, 10); }
  }
  function sv(tag, attrs) {
    var e = document.createElementNS(NS, tag);
    Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    return e;
  }
  // Same markup as rede.js bars(): label, bar, value.
  function bars(caption, rows, fmt) {
    var max = Math.max.apply(null, rows.map(function (r) { return r[1] || 0; }).concat([0]));
    return el('table', { class: 'bars' }, el('caption', null, caption),
      el('thead', { class: 'sr' }, el('tr', null, el('th', { scope: 'col' }, ''), el('td', null), el('th', { scope: 'col' }, ''))),
      el('tbody', null, rows.map(function (r) {
        var fill = el('div', { class: 'fill' }); fill.style.width = (max ? 100 * (r[1] || 0) / max : 0) + '%';
        return el('tr', null, el('th', { scope: 'row' }, r[0]), el('td', { class: 'b', 'aria-hidden': 'true' }, el('div', { class: 'track' }, fill)),
          el('td', null, fmt(r)));
      })));
  }

  function kpis(E, S) {
    var li = function (tt, v, s) { return el('li', null, el('span', { class: 't' }, tt), el('span', { class: 'v' }, v), el('span', { class: 's' }, s)); };
    return el('ul', { class: 'kpis' },
      li(t('enKDay'), mwh(S.mwh[1]) + ' MWh', scope === 'all' && E.scopes.mobie && E.scopes.fora
        ? t('enKDayAll', { m: N.nf(E.scopes.mobie.mwh[1], 0), f: N.nf(E.scopes.fora.mwh[1], 0) }) + ' · ' + t('enKDayS', { lo: N.nf(S.mwh[0], 0), hi: N.nf(S.mwh[2], 0) })
        : t('enKDayS', { lo: N.nf(S.mwh[0], 0), hi: N.nf(S.mwh[2], 0) })),
      li(t('enKSess'), N.nf(S.sess), t('enKSessS', { k: N.nf(S.kwh_sess, 1) })),
      li(t('enKDc'), S.dc == null ? '—' : N.nf(S.dc) + ' %', t('enKDcS')),
      li(t('enKIdle'), N.nf(S.idle), t('enKIdleS', { n: N.nf(S.sites), p: N.nf(S.sites ? 100 * S.idle / S.sites : 0, 0), d: N.nf(E.days, 0) })));
  }

  function topTable(E, S) {
    var rows = S.top || [];
    return el('div', { class: 'card' }, el('div', { class: 'scroll', tabindex: '0', role: 'group', 'aria-label': t('enTop', { n: rows.length }) },
      el('table', null, el('caption', null, t('enTop', { n: rows.length })),
        el('thead', null, el('tr', null, [['#'], [t('enColSite'), 'l'], [t('enColOp'), 'l'], [t('enColCity'), 'l'], [t('enColMwh')], [t('enColSess')]].map(function (h) { return el('th', { scope: 'col', class: h[1] || null }, h[0]); }))),
        el('tbody', null, rows.map(function (r, i) {
          return el('tr', null, el('td', null, String(i + 1)),
            el('th', { scope: 'row', class: 'l' }, el('a', { href: 'index.html?posto=' + encodeURIComponent(r[0]) }, r[1] || r[0]),
              scope === 'all' && r[8] === 'fora' ? [' ', el('span', { class: 'tag' }, t('enFora1'))] : null),
            el('td', { class: 'l' }, r[2] || t('enNoOp')), el('td', { class: 'l' }, r[3] || '—'),
            el('td', null, el('b', null, mwh(r[4])), ' ', el('span', { class: 'muted small' }, '(' + mwh(r[5]) + '–' + mwh(r[6]) + ')')),
            el('td', null, N.nf(r[7])));
        })))),
      el('p', { class: 'small muted' }, t('enTopNote', { d: N.nf(E.days, 0) })));
  }

  function opsCard(S) {
    var rows = (S.ops || []).map(function (o) { return [o[0] || t('enNoOp'), o[1], o[2]]; });
    var more = (S.n_ops || 0) - rows.length;
    return el('div', { class: 'card enops' }, bars(t('enOps'), rows, function (r) { return [el('b', null, N.nf(r[1])), ' ', el('span', { class: 'muted small' }, N.nf(r[2], 0) + ' %')]; }),
      more > 0 ? el('p', { class: 'small muted' }, t('enOpsMore', { n: N.nf(more) })) : null);
  }

  // The concentration curve: % of the energy in the top x % of sites.
  function concCard(S) {
    var c = S.conc || [];
    if (!c.length) return null;
    var step = 100 / c.length, pts = ['0,100'].concat(c.map(function (v, i) { return ((i + 1) * step) + ',' + (100 - v); }));
    var svg = sv('svg', { viewBox: '-2 -2 104 104', class: 'enconc', 'aria-hidden': 'true', focusable: 'false' });
    svg.appendChild(sv('line', { x1: 0, y1: 100, x2: 100, y2: 0, class: 'diag' }));
    svg.appendChild(sv('polyline', { points: pts.join(' '), class: 'curve' }));
    var at = function (p) { return c[Math.round(p / step) - 1]; };
    return el('div', { class: 'card' }, el('h3', null, t('enConc')),
      el('p', null, t('enConcTxt', { a: N.nf(at(10), 0), b: N.nf(at(50), 0) })), svg,
      el('p', { class: 'small muted' }, t('enConcAxis')));
  }

  function hoursCard(E) {
    var H = E.hours;
    if (!H || !H.ac || !H.dc) return null;
    var tot = H.ac.map(function (a, i) { return a + H.dc[i]; }), max = Math.max.apply(null, tot.concat([0])) || 1;
    var chart = el('div', { class: 'enhours', 'aria-hidden': 'true' }, tot.map(function (v, i) {
      var col = el('span', { class: 'col', title: i + ' h: ' + N.nf(v, 1) + ' MWh' });
      var dc = el('i', { class: 'dc' }), ac = el('i', { class: 'ac' });
      dc.style.setProperty('--h', (100 * H.dc[i] / max) + '%'); ac.style.setProperty('--h', (100 * H.ac[i] / max) + '%');
      col.appendChild(ac); col.appendChild(dc);
      return el('span', { class: 'cell' }, col, el('span', { class: 'lab' }, i % 3 === 0 ? String(i) : ''));
    }));
    var table = el('details', null, el('summary', null, t('enTable')),
      el('table', null, el('thead', null, el('tr', null, [t('enHour'), t('enAc'), t('enDc')].map(function (h) { return el('th', { scope: 'col' }, h); }))),
        el('tbody', null, tot.map(function (v, i) {
          return el('tr', null, el('th', { scope: 'row' }, i + ' h'), el('td', null, N.nf(H.ac[i], 1)), el('td', null, N.nf(H.dc[i], 1)));
        }))));
    return el('div', { class: 'card' }, el('h3', null, t('enHours')), chart,
      el('p', { class: 'enkey small' }, el('span', null, el('i', { class: 'enk ac' }), t('enAc')), el('span', null, el('i', { class: 'enk dc' }), t('enDc'))),
      el('p', { class: 'small muted' }, t('enHoursNote', { d: N.nf(E.days, 0) })), table);
  }

  function classCard(E) {
    var C = E.classes || [];
    if (!C.length) return null;
    return el('div', { class: 'card' }, el('div', { class: 'scroll', tabindex: '0', role: 'group', 'aria-label': t('enCls') },
      el('table', null, el('caption', null, t('enCls')),
        el('thead', null, el('tr', null, ['', t('enClsN'), t('enClsKwh'), t('enClsSess')].map(function (h) { return el('th', { scope: 'col' }, h); }))),
        el('tbody', null, C.map(function (r) {
          return el('tr', null, el('th', { scope: 'row', class: 'l' }, t('cls_' + r[0])), el('td', null, N.nf(r[1])), el('td', null, N.nf(r[2], 1, 1)), el('td', null, N.nf(r[3], 2, 2)));
        })))));
  }

  function how(E) {
    return el('details', { class: 'card' }, el('summary', null, el('b', null, t('enHow'))),
      ['enHow1', 'enHow2', 'enHow3', 'enHow4'].map(function (k) { return el('p', { class: 'small' }, t(k)); }),
      el('p', { class: 'small muted' }, t('enHow5', { a: day(E.start), b: day(E.end), d: N.nf(E.days, 0) })));
  }

  // Rede > Energia. Returns false when stats.json has no estimate (the tab hides).
  function section(box, E) {
    if (!box) return false;
    N.clear(box);
    if (!E || !E.scopes || !E.scopes.all) return false;
    if (!E.scopes[scope]) scope = 'all';
    var S = E.scopes[scope];
    var seg = el('div', { class: 'seg', role: 'group', 'aria-label': t('enScope') }, el('span', { class: 'lbl' }, t('enScope')),
      SCOPES.filter(function (s) { return E.scopes[s[0]]; }).map(function (s) {
        return el('button', { class: 'btn sm', type: 'button', 'aria-pressed': String(scope === s[0]), onclick: function () {
          scope = s[0]; section(box, E);
          // The buttons are drawn again: keep the keyboard on the one just picked.
          var b = box.querySelector('.seg button[aria-pressed="true"]'); if (b) b.focus();
        } }, t(s[1]));
      }));
    N.add(box, [el('div', { class: 'uctl' }, seg), kpis(E, S), topTable(E, S),
      el('div', { class: 'grid two' }, opsCard(S), concCard(S)),
      hoursCard(E), classCard(E), how(E)]);
    return true;
  }

  // Procurar's site detail: one block from the site's `en` (energy_model.summarize):
  // [kWh/day central, low, high, sessions/day × 10, rank in the country, rank in
  // its scope, kWh per socket per day, the class when all its sockets share one].
  function block(s, pts) {
    var e = s && s.en;
    if (!e || !(e[0] > 0)) return null;
    var mobie = (pts || []).some(function (p) { return String(p.regime || '').indexOf('mobie') === 0; });
    var chips = el('p', { class: 'enrank' });
    var per = el('p', { class: 'small' });
    var note = el('p', { class: 'small muted' }, t('enBlockNote', { d: '28' }), ' ',
      el('a', { href: 'rede.html' + (N.lang() === 'en' ? '?lang=en' : '') + '#energia' }, t('enBlockHow')));
    var box = el('div', { class: 'enblock' }, el('h4', null, t('enBlockTitle')),
      el('p', { class: 'enbig' }, t('enBig', { v: energy30(e[0]) })),
      el('p', { class: 'small' }, t('enRange', { lo: energy30(e[1]), hi: energy30(e[2]) }), ' · ', t('enSessDay', { s: N.nf(e[3] / 10, e[3] < 100 ? 1 : 0) })),
      per, chips, note);
    N.load('sites').then(function (d) {
      var M = d && d.energy_site;
      if (!M) return;
      N.clear(note).appendChild(document.createTextNode(t('enBlockNote', { d: N.nf(M.days, 0) }) + ' '));
      note.appendChild(el('a', { href: 'rede.html' + (N.lang() === 'en' ? '?lang=en' : '') + '#energia' }, t('enBlockHow')));
      if (e[7] && M.cls && M.cls[e[7]] != null && e[6] != null)
        per.appendChild(document.createTextNode(t('enPerSock', { k: N.nf(e[6]), c: t('cls_' + e[7]), m: N.nf(M.cls[e[7]], 0) })));
      N.add(chips, [el('span', { class: 'tag' }, t('enRankAll', { r: N.nf(e[4]) })), ' ',
        el('span', { class: 'tag' }, t(mobie ? 'enRankMobie' : 'enRankFora', { r: N.nf(e[5]) }))]);
    }).catch(function () {});
    return box;
  }

  window.NAP_ENERGY = { section: section, block: block };
})();
