// "Paragem lenta": a motorway service area where one car ahead costs over an
// hour (stats.json `motorway`, from scripts/motorway_stops.py), and where to
// stop instead. The model stores up to five alternatives per slow stop, with
// the drive, the detour and the charging time; the choice between them is made
// here, when the page opens, from three things:
//   1. the live status: one with no free CCS is out;
//   2. the usual occupancy of each at the hour you get there (sites.json `hb`);
//   3. how often it is out of order (`hd`).
// History ranks and warns; it never promises a free charger. Without the live
// status the choice uses the history only, and the box says so.
(function () {
  'use strict';
  var N = window.NAP, t = N.t, el = N.el;
  N.addStrings({
    slowTag: 'Paragem lenta', slowBy2: 'a dividir por 2', slowOne: 'uma só CCS',
    slGo: 'Segue mais {m} minutos.', slFork: 'Segue mais {m} minutos, se vais para esses lados.', slBefore: 'Carrega antes, {em}.',
    slBusy: 'Já lá está um carro. Segue {para}.', slFull: 'Está ocupado. Segue {para}.', slDown: 'Está fora de serviço. Segue {para}.',
    slBusyB: 'Já lá está um carro. Melhor antes, {em}.', slFullB: 'Está ocupado. Melhor antes, {em}.', slDownB: 'Está fora de serviço. Melhor antes, {em}.',
    slX: 'Passa para o outro lado.', slBusyX: 'Já lá está um carro. Passa para o outro lado.', slFullX: 'Está ocupado. Passa para o outro lado.', slDownX: 'Está fora de serviço. Passa para o outro lado.',
    slFree: 'Está livre: podes parar.', slNone: 'Conta com mais de uma hora aqui.', slNoneDown: 'Está fora de serviço.',
    wShare: 'Aqui há um só posto, de {kw} kW. Com dois carros ligados, cada um fica com {f}.',
    wShareBusy: 'Os {kw} kW dividem-se pelos dois: ficavas com {f}.',
    wWait: 'Aqui há uma só tomada CCS, de {kw} kW. Se estiver ocupada, esperas.',
    wWaitShared: 'Aqui há uma só tomada CCS, de {kw} kW. Se estiver ocupada, esperas. E se alguém usar a outra tomada, os {s} kW dividem-se.',
    wOther: 'Aqui há {n} postos, mas fracos: o melhor é de {kw} kW.',
    wNoCcs: 'Aqui não há nenhuma tomada CCS, a que os carros elétricos atuais usam para carregar depressa.',
    wAc: 'Aqui só há tomadas AC, até {kw} kW. Não servem para uma paragem de viagem.',
    wCalm: 'Sozinho, demoras quase o mesmo que {em}.',
    tCap: 'Para carregar uns 200 km', tAlone: 'Aqui, se ficares sozinho', tSecond: 'Aqui, se chegar outro carro', tWith: 'Aqui, com o carro que já lá está',
    tIfFree: 'Aqui, se estiver livre', tWait: 'Aqui, se tiveres de esperar', tWaitNow: 'Aqui, à espera de que acabe', tBest: 'Aqui, no melhor posto', tNext: 'Aqui, se o melhor estiver ocupado',
    tAc: 'Aqui, em corrente alterna', tThere: '{Em}', tThereD: '{Em}, já com o desvio', upTo2: 'até {t}',
    sgStay: 'Área de serviço, sem sair da via', sgStop: 'Área de serviço na {road}', sgOther: 'Área de serviço, do outro lado', sgExit: 'Saída {x}', sgBefore: 'Antes desta área',
    sgKm: '{n} km', sgKmB: '{n} km antes', sgWhat: '{n} tomadas CCS de {kw} kW', sgWhat2: '{n} tomadas CCS de {a} a {b} kW', sgFree: '{n} livres agora', sgFree1: '1 livre agora',
    slTake: 'Como chegar {a}', slSee: 'Ver o posto', slMore: 'Mostrar tempos e histórico', slLess: 'Vista simples',
    fLowH: 'Pouca bateria?', fLow: 'Uns {m} minutos aqui chegam para lá ires.',
    fForkH: 'Vais para outro lado?', fFork: 'A {road} acaba antes de lá chegares: só compensa se fores para esses lados.',
    fDownH: 'Confirma se funciona.', fDown: 'Esteve fora de serviço {p} % do tempo nos últimos {d} dias.',
    fBusyH: 'Costuma estar ocupado a esta hora.', fBusy: 'Nos últimos {d} dias, {r} do tempo.',
    fThere0: 'Costuma haver lugar.', fThere1: 'Costuma ter movimento.', fThere2: 'Costuma estar cheio.',
    fThere: 'À hora a que lá chegas, as tomadas {de} estão ocupadas {r} do tempo.', rLow: 'menos de 10 %', rMid: '{a} a {b} %',
    fAllFull: 'Cheias agora.', fAllFullT: 'As alternativas não têm nenhuma CCS livre neste momento. Escolhemos pelo número de tomadas.',
    fMoreH: 'Outras à frente:', fMoreBH: 'Outras antes:', fMoreKm: '{km} km', fMoreFree: '{km} km, {n} livres',
    fNoLive: 'Sem estado ao vivo neste momento: a sugestão usa só o histórico.',
    fNoAlt: 'Não há melhor à frente nos próximos 40 minutos de caminho.',
    slSrc: 'Contas para 40 kWh na bateria, num carro que carrega a 97 kW de média. Potência partilhada e percurso: OpenStreetMap. Ocupação e avarias: AmpereArchive.',
    slSheet: 'Um carro à tua frente custa-te mais de uma hora.', slKey: 'um carro à tua frente custa-te mais de uma hora',
    dirN: 'norte', dirS: 'sul', dirE: 'nascente', dirW: 'poente', dirBoth: 'os dois',
    mwLead: 'Contámos {n} lados de área de serviço com carregadores. Em {s}, basta um carro à tua frente para ficares lá mais de uma hora.',
    mwMap: 'Mapa das autoestradas de Portugal continental com as áreas de serviço lentas, apertadas e boas',
    mwSlow: 'Lenta: mais de 1 hora', mwTight: 'Apertada: 40 a 60 minutos', mwGood: 'Boa: menos de 40 minutos', mwPair: 'O mapa junta os dois lados de cada área e mostra o pior. Os números contam cada lado.',
    mwRoad: 'Via', mwName: 'Área de serviço', mwDir: 'Sentido', mwHas: 'O que há', mwTime: 'Com um à frente', mwDown: 'Fora de serviço', mwCap: 'Áreas de serviço lentas',
    hShare: '1 posto, {kw} kW a dividir por 2', hWait: '1 só CCS, {kw} kW', hOther: '{n} postos, até {kw} kW', hAc: 'só AC, {kw} kW', hNoCcs: 'sem CCS',
    mwNote: 'Tempo para 40 kWh na bateria (uns 200 km), num carro que carrega a 97 kW de média, com outro carro já no melhor lugar. Fora de serviço: parte dos últimos {d} dias em que o operador o declarou avariado, quando passa de 10 %. Fontes: NAP, OpenStreetMap, AmpereArchive e a lista de modelos de carregadores de Alexandre Moleiro.'
  }, {
    slowTag: 'Slow stop', slowBy2: 'split between 2', slowOne: 'a single CCS',
    slGo: 'Drive {m} more minutes.', slFork: 'Drive {m} more minutes, if you are heading that way.', slBefore: 'Charge earlier, {em}.',
    slBusy: 'There is a car there already. Drive on {para}.', slFull: 'It is taken. Drive on {para}.', slDown: 'It is out of order. Drive on {para}.',
    slBusyB: 'There is a car there already. Better earlier, {em}.', slFullB: 'It is taken. Better earlier, {em}.', slDownB: 'It is out of order. Better earlier, {em}.',
    slX: 'Cross to the other side.', slBusyX: 'There is a car there already. Cross to the other side.', slFullX: 'It is taken. Cross to the other side.', slDownX: 'It is out of order. Cross to the other side.',
    slFree: 'It is free: you can stop.', slNone: 'Expect over an hour here.', slNoneDown: 'It is out of order.',
    wShare: 'There is a single {kw} kW charger here. With two cars plugged in, each gets {f}.',
    wShareBusy: 'The {kw} kW are split between you two: you would get {f}.',
    wWait: 'There is a single CCS plug here, {kw} kW. If it is taken, you wait.',
    wWaitShared: 'There is a single CCS plug here, {kw} kW. If it is taken, you wait. And if someone uses the other socket, the {s} kW are split.',
    wOther: 'There are {n} chargers here, but weak ones: the best is {kw} kW.',
    wNoCcs: 'There is no CCS plug here, the one current electric cars use to charge fast.',
    wAc: 'There are only AC sockets here, up to {kw} kW. They are no use for a stop on a trip.',
    wCalm: 'On your own, it takes about as long as {em}.',
    tCap: 'To charge about 200 km', tAlone: 'Here, if you stay alone', tSecond: 'Here, if another car comes', tWith: 'Here, with the car already there',
    tIfFree: 'Here, if it is free', tWait: 'Here, if you have to wait', tWaitNow: 'Here, waiting for it to finish', tBest: 'Here, on the best charger', tNext: 'Here, if the best one is taken',
    tAc: 'Here, on AC', tThere: '{Em}', tThereD: '{Em}, detour included', upTo2: 'up to {t}',
    sgStay: 'Service area, without leaving the road', sgStop: 'Service area on the {road}', sgOther: 'Service area, on the other side', sgExit: 'Exit {x}', sgBefore: 'Before this service area',
    sgKm: '{n} km', sgKmB: '{n} km before', sgWhat: '{n} CCS plugs of {kw} kW', sgWhat2: '{n} CCS plugs of {a} to {b} kW', sgFree: '{n} free now', sgFree1: '1 free now',
    slTake: 'Directions {a}', slSee: 'See the charger', slMore: 'Show times and history', slLess: 'Simple view',
    fLowH: 'Low battery?', fLow: 'About {m} minutes here are enough to get there.',
    fForkH: 'Heading elsewhere?', fFork: 'The {road} ends before you get there: it only pays off if you are going that way.',
    fDownH: 'Check that it works.', fDown: 'It was out of order {p}% of the time over the last {d} days.',
    fBusyH: 'It is usually busy at this hour.', fBusy: 'Over the last {d} days, {r} of the time.',
    fThere0: 'There is usually room.', fThere1: 'It is usually fairly busy.', fThere2: 'It is usually full.',
    fThere: 'At the hour you get there, the sockets {de} are busy {r} of the time.', rLow: 'less than 10%', rMid: '{a} to {b}%',
    fAllFull: 'Full right now.', fAllFullT: 'None of the alternatives has a free CCS at the moment. We picked by number of plugs.',
    fMoreH: 'Others ahead:', fMoreBH: 'Others before:', fMoreKm: '{km} km', fMoreFree: '{km} km, {n} free',
    fNoLive: 'No live status right now: the suggestion uses the history only.',
    fNoAlt: 'There is nothing better within the next 40 minutes of driving.',
    slSrc: 'Worked out for 40 kWh into the battery, in a car that averages 97 kW. Shared power and route: OpenStreetMap. Occupancy and faults: AmpereArchive.',
    slSheet: 'One car ahead of you costs you over an hour.', slKey: 'one car ahead of you costs you over an hour',
    dirN: 'north', dirS: 'south', dirE: 'east', dirW: 'west', dirBoth: 'both',
    mwLead: 'We counted {n} sides of service areas with chargers. At {s} of them, one car ahead of you is enough to keep you there for over an hour.',
    mwMap: 'Map of mainland Portugal\'s motorways with the slow, tight and good service areas',
    mwSlow: 'Slow: over 1 hour', mwTight: 'Tight: 40 to 60 minutes', mwGood: 'Good: under 40 minutes', mwPair: 'The map joins the two sides of each area and shows the worse one. The numbers count each side.',
    mwRoad: 'Road', mwName: 'Service area', mwDir: 'Direction', mwHas: 'What is there', mwTime: 'With one ahead', mwDown: 'Out of order', mwCap: 'Slow service areas',
    hShare: '1 charger, {kw} kW split between 2', hWait: 'a single CCS, {kw} kW', hOther: '{n} chargers, up to {kw} kW', hAc: 'AC only, {kw} kW', hNoCcs: 'no CCS',
    mwNote: 'Time for 40 kWh into the battery (about 200 km), in a car that averages 97 kW, with another car already on the best spot. Out of order: share of the last {d} days the operator declared it broken, when over 10%. Sources: NAP, OpenStreetMap, AmpereArchive and Alexandre Moleiro\'s list of charger models.'
  });

  // ---- the choice (validate_site.py runs these in node: keep them free of the DOM)

  var GLASS = 'M6 3h12M6 21h12M8 3v4l4 5-4 5v4M16 3v4l-4 5 4 5v4';
  var NEAR = 0.4, FEW = 10;     // NEAR: as in motorway_stops.py; FEW: minutes not worth the drive
  var DOWN = { outOfOrder: 1, inoperative: 1, blocked: 1, removed: 1 };
  var fast = function (p) { return /CCS/.test(p.connectors || ''); };
  // What the CCS plugs of these sites are doing. cx = { site(id), pts(site), live, now }.
  function count(ids, cx, minKw) {
    var c = { n: 0, free: 0, busy: 0, down: 0, unk: 0 };
    ids.forEach(function (id) {
      var s = cx.site(id);
      (s ? cx.pts(s) : []).forEach(function (p) {
        if (!fast(p) || (minKw && (p.kw || 0) < minKw)) return;
        c.n++;
        if (!p.live) c.unk++;     // the weekly status says nothing about now
        else if (p.status === 'available') c.free++;
        else if (p.status === 'charging' || p.status === 'shared') c.busy++;
        else if (DOWN[p.status]) c.down++;
        else c.unk++;
      });
    });
    return c;
  }
  // The plugs an alternative is suggested for: the slower ones beside them do
  // not count as free, and there are never more free than the plate says there are.
  // n is only the plugs whose state is known; dead = every one is out of order.
  function there(a, cx) {
    var c = count(a.sites, cx, a.minKw || a.kw);
    if (!c.n) c = count(a.sites, cx, 75);
    c.dead = c.n > 0 && c.down === c.n;
    c.n -= c.unk;
    if (a.ccs) { c.free = Math.min(c.free, a.ccs); c.n = Math.min(c.n, a.ccs); }
    return c;
  }
  // Where to send the driver: the alternative's main site, unless the free
  // plugs are at another of its sites.
  function goal(a, cx) {
    var free = function (id) { var c = count([id], cx, a.minKw || a.kw); return c.n ? c.free : 0; }, ids = [a.at].concat(a.sites);
    var id = cx.live && !free(a.at) ? ids.slice().sort(function (p, q) { return free(q) - free(p); })[0] : a.at;
    return cx.site(id) || cx.site(a.at) || cx.site(a.sites[0]);
  }
  var DAYS = { Sat: 24, Sun: 24 };
  // The usual occupancy (0 to 1) of these sites `min` minutes from now, Lisbon
  // time, each site weighing its sockets; null without history.
  function usual(ids, cx, min) {
    var f = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Lisbon', weekday: 'short', hour: '2-digit', hourCycle: 'h23' }), at = {};
    f.formatToParts(new Date(cx.now + min * 60000)).forEach(function (x) { at[x.type] = x.value; });
    var i = (DAYS[at.weekday] || 0) + (+at.hour), sum = 0, w = 0;
    ids.forEach(function (id) {
      var s = cx.site(id), c = s && s.hb ? s.hb.charAt(i) : '.';
      if (c === '' || c === '.') return;
      sum += (+c / 10) * (s.npts || 1); w += s.npts || 1;
    });
    return w ? sum / w : null;
  }
  function broken(ids, cx) {
    var xs = ids.map(function (id) { return (cx.site(id) || {}).hd; }).filter(function (x) { return x != null; });
    return xs.length ? xs.reduce(function (a, b) { return a + b; }, 0) / xs.length : 0;
  }
  // The alternatives, best first. A full one only comes back when all are; one
  // that is all out of order never does.
  function rank(st, cx) {
    var all = (st.alternatives || []).map(function (a) {
      var c = cx.live ? there(a, cx) : { n: 0 }, u = usual(a.sites, cx, a.before ? 0 : a.min), seen = c.n ? 1 - c.free / c.n : null;
      // Now matters less the longer the drive: in 40 minutes only the habit is left.
      var w = Math.max(0, 1 - a.min / 40), x = seen == null ? u : u == null ? seen : w * seen + (1 - w) * u;
      return { a: a, c: c, usual: u, full: c.n > 0 && !c.free && !c.unk,
        score: (a.detour || 0) + a.charge + a.min * NEAR + 20 * (x || 0) * (x || 0) + broken(a.sites, cx) * 0.2 };
    }).filter(function (r) { return !r.c.dead; });
    var open = all.filter(function (r) { return !r.full; });
    if (open.length) return open.sort(function (p, q) { return p.score - q.score; });
    return all.sort(function (p, q) { return q.a.ccs - p.a.ccs || p.score - q.score; });
  }
  // A CHAdeMO or AC socket here that is in use, or may be: it draws from the same power.
  function partner(st, cx) {
    // A legacy stop with a single site and a declared total still has an unambiguous group.
    var g = st.sharing || (st.sharedKw && st.sites.length === 1 && { site: st.sites[0] });
    var s = g && cx.site(g.site);
    return !!s && cx.pts(s).some(function (p) {
      return !fast(p) && (g.unit == null || p.u === g.unit)
        && (!p.live || p.status === 'charging' || p.status === 'shared' || p.status === 'unknown');
    });
  }
  // What to tell the driver: lone = nobody else draws from the power, here = free | busy (a car, and room for another) |
  // full | down | null (not known), stop = true when staying is fine.
  function advise(st, cx) {
    var c = cx.live ? count(st.sites, cx) : { n: 0 }, r = rank(st, cx), best = r[0] || null, here = null;
    if (c.n) here = c.down === c.n ? 'down' : c.free === c.n ? 'free' : c.free ? (c.busy ? 'busy' : null) : c.busy && !c.unk ? 'full' : null;
    var habit = usual(st.sites, cx, 0), lone = here === 'free' && !((st.fullKw || st.sharedKw) && partner(st, cx));
    var stop = lone && st.alone != null && (!best || best.full || (!best.a.before && st.alone <= (best.a.detour || 0) + best.a.charge + FEW)) && !(habit >= 0.4);
    // Two more at most, each in a town not named yet: "Matosinhos, Matosinhos" helps nobody.
    var names = best ? [best.a.name] : [], others = r.slice(1).filter(function (x) { return !x.full && names.indexOf(x.a.name) < 0 && names.push(x.a.name); }).slice(0, 2);
    return { here: here, lone: lone, stop: !!stop, best: best, others: others, habit: habit, live: !!cx.live && (!best || best.c.n > 0 || c.n > c.unk) };
  }

  // Minutes here that are enough to get to `a`: 0,25 kWh per km and one for
  // margin, plus the minute the charger takes to start. Unless nobody else
  // is known to be there, count on sharing the power or on the weaker plug.
  function topUp(st, a, lone) {
    var kw = st.kw * 0.95;
    if (!lone) kw = Math.min(kw, st.fullKw || (st.sharedKw ? st.sharedKw / 2 : st.nextKw ? st.nextKw * 0.95 : kw));
    return Math.ceil((a.km * 0.25 + 1) / kw * 60) + 1;
  }

  // ---- words

  // "em Braga", but "no Porto", "na Guarda", "nas Caldas da Rainha".
  var ART = {};
  'Porto|Fundão|Barreiro|Seixal|Montijo|Entroncamento|Cartaxo|Cadaval|Bombarral|Marco de Canaveses|Sabugal|Crato|Gavião|Alandroal|Redondo|Peso da Régua|Sardoal|Caia'.split('|').forEach(function (n) { ART[n] = 'o'; });
  'Guarda|Amadora|Maia|Trofa|Covilhã|Figueira da Foz|Marinha Grande|Nazaré|Lousã|Moita|Golegã|Chamusca|Batalha|Mealhada|Murtosa|Lourinhã|Póvoa de Varzim|Póvoa de Lanhoso|Sertã|Vidigueira|Azambuja|CREL'.split('|').forEach(function (n) { ART[n] = 'a'; });
  ART['Caldas da Rainha'] = 'as';
  var FORMS = { em: { '': 'em ', o: 'no ', a: 'na ', as: 'nas ' }, a: { '': 'a ', o: 'ao ', a: 'à ', as: 'às ' }, para: { '': 'para ', o: 'para o ', a: 'para a ', as: 'para as ' }, de: { '': 'de ', o: 'do ', a: 'da ', as: 'das ' } };
  function place(name) {
    var k = ART[name] || '', pt = N.lang() === 'pt', f = function (p, en) { return (pt ? FORMS[p][k] : en + ' ') + name; }, em = f('em', 'in');
    return { em: em, Em: em.charAt(0).toUpperCase() + em.slice(1), a: f('a', 'to'), para: f('para', 'to'), de: f('de', 'in') };
  }
  // To the nearest 5 minutes: the sums are not finer than that.
  function dur(min) {
    var m = Math.round(min / 5) * 5, h = Math.floor(m / 60);
    if (m < 60) return m + ' min';
    return h + ' h' + (m % 60 ? ' ' + String(m % 60).padStart(2, '0') : '');
  }
  function range(u) { var d = Math.min(9, Math.floor(u * 10 + 1e-9)); return d ? t('rMid', { a: d * 10, b: d * 10 + 10 }) : t('rLow'); }
  function icon(px) {
    var S = 'http://www.w3.org/2000/svg', v = document.createElementNS(S, 'svg'), p = document.createElementNS(S, 'path');
    v.setAttribute('viewBox', '0 0 24 24'); v.setAttribute('width', px); v.setAttribute('height', px); v.setAttribute('aria-hidden', 'true'); v.setAttribute('class', 'hg');
    p.setAttribute('d', GLASS); v.appendChild(p);
    return v;
  }
  function tag() { return el('span', { class: 'tag slow' }, icon(14), t('slowTag')); }
  // Under the card's power: why its kW are not what they seem.
  function small(st) { return !st ? null : st.how === 'share' ? t('slowBy2') : st.how === 'wait' && st.ccs === 1 ? t('slowOne') : null; }

  // ---- the box

  function why(st, v) {
    var p = { kw: N.nf(st.kw, 1), f: N.nf(st.fullKw, 1), n: st.chargers, s: N.nf(st.sharedKw, 1) };
    if (st.how === 'share' && st.chargers === 1) return t(v.here === 'busy' ? 'wShareBusy' : 'wShare', p);
    if (!st.ccs) return t(st.how === 'ac' ? 'wAc' : 'wNoCcs', p);
    return st.how === 'wait' ? t(st.sharedKw ? 'wWaitShared' : 'wWait', p) : t('wOther', p);
  }
  // The other side of this same area, when the two are joined.
  function across(st, a, stops) { var o = a.stop && stops[a.stop]; return !!o && o.road === st.road && o.heading !== st.heading && a.km < 3; }
  function head(st, v, stops) {
    var b = v.best && v.best.a, p = b ? place(b.name) : {};
    if (v.stop) return t('slFree');
    if (!b) return t(v.here === 'down' ? 'slNoneDown' : 'slNone');
    var k = { busy: 'slBusy', full: 'slFull', down: 'slDown' }[v.here];
    if (across(st, b, stops)) return t((k || 'sl') + 'X');
    if (k) return t(b.before ? k + 'B' : k, p);
    return b.before ? t('slBefore', p) : t(b.fork ? 'slFork' : 'slGo', { m: b.min });
  }
  // One bar per option, all on the same scale: hatched is time not charging.
  function times(st, v) {
    var a = v.best && v.best.a, rows = [], add = function (k, txt, parts, p) { rows.push([t(k, p), txt, parts]); };
    if (v.here !== 'down') {
      if (st.how === 'noccs') { /* no time to give: the car cannot use it */ }
      else if (st.how === 'ac') { var ac = 43 / Math.min(11, st.kw || 11) * 60; add('tAc', dur(ac), [['b', ac]]); }
      else if (st.how === 'wait') {
        if (v.here !== 'full') add('tIfFree', dur(st.alone), [['a', st.alone]]);
        add(v.here === 'full' ? 'tWaitNow' : 'tWait', t('upTo2', { t: dur(st.second) }), [['w', st.second - st.alone], ['b', st.alone]]);
      } else if (st.how === 'share') {
        if (v.here !== 'busy') add('tAlone', dur(st.alone), [['a', st.alone]]);
        add(v.here === 'busy' ? 'tWith' : 'tSecond', dur(st.second), [['b', st.second]]);
      } else { add('tBest', dur(st.alone), [['a', st.alone]]); add('tNext', dur(st.second), [['b', st.second]]); }
    }
    if (a) { var d = a.detour || 0; add(d >= 2 ? 'tThereD' : 'tThere', dur(d + a.charge), (d >= 2 ? [['d', d]] : []).concat([['c', a.charge]]), place(a.name)); }
    if (!rows.length) return null;
    var sum = function (r) { return r[2].reduce(function (x, y) { return x + y[1]; }, 0); }, max = Math.max.apply(null, rows.map(sum));
    return el('div', { class: 'times sb-more' }, el('p', { class: 'cap' }, t('tCap')), rows.map(function (r) {
      return el('p', { class: 'time' }, el('span', null, r[0]), el('b', null, r[1]), el('span', { class: 'tbar', 'aria-hidden': 'true' }, r[2].map(function (x) {
        var i = el('i', { class: x[0] }); i.style.width = (98 * x[1] / max) + '%'; return i; })));
    }));
  }
  function via(st, a, stops) {
    if (a.before) return t('sgBefore');
    if (a.stop) {
      var o = stops[a.stop];
      if (!o || !o.road || o.road !== st.road) return t('sgStop', { road: (o && o.road) || '' });
      return t(o.heading === st.heading ? 'sgStay' : 'sgOther');
    }
    var x = a.exit || {}, txt = [x.ref, (x.to || []).join(', ')].filter(Boolean).join(', ');
    return txt ? t('sgExit', { x: txt }) : '';
  }
  // The plate is short: "Powerdot", not "Powerdot, S.A".
  function brand(op) { return op.replace(/(,? (S\.? ?A\.?|Lda\.?|Unipessoal|GmbH|OPC))+$/i, ''); }
  function sign(st, r, cx, stops) {
    var a = r.a, ops = [];
    a.sites.forEach(function (id) { var s = cx.site(id); var o = s && s.op && brand(s.op); if (o && ops.indexOf(o) < 0) ops.push(o); });
    var what = a.minKw && a.minKw < a.kw ? t('sgWhat2', { n: a.ccs, a: N.nf(a.minKw), b: N.nf(a.kw) }) : t('sgWhat', { n: a.ccs, kw: N.nf(a.kw) });
    if (r.c.n) what += ', ' + t(r.c.free === 1 ? 'sgFree1' : 'sgFree', { n: r.c.free });
    return el('div', { class: 'sign' }, el('div', null,
      el('p', { class: 'via' }, st.road ? el('span', { class: 'shield' }, st.road) : null, via(st, a, stops)),
      el('p', { class: 'to' }, a.name), el('p', { class: 'km' }, t(a.before ? 'sgKmB' : 'sgKm', { n: N.nf(Math.round(a.km)) })),
      el('p', { class: 'what' }, what + '.' + (ops.length ? ' ' + ops.slice(0, 3).join(', ') + '.' : ''))));
  }
  function maps(s) { return 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(s.lat + ',' + s.lon); }
  // The whole box. open(site) shows another site's card. It opens with every
  // detail; a button folds it to what to do, why, where and the warnings the
  // advice depends on (hiding class sb-more), and the choice is remembered
  // (boot.js `stops`).
  function box(st, stops, cx, open) {
    var v = advise(st, cx), b = v.best, a = b && b.a, at = a && goal(a, cx), facts = [];
    var fact = function (h, x, more) { facts.push(el('li', more ? { class: 'sb-more' } : null, h ? el('b', null, h) : null, h ? ' ' : '', x)); };
    if (b && b.full) fact(t('fAllFull'), t('fAllFullT'));
    if (a && !a.before && st.ccs && v.here !== 'down' && v.here !== 'full' && !v.stop) {
      fact(t('fLowH'), t('fLow', { m: topUp(st, a, v.lone) }));
    }
    if (a && a.fork && st.road) fact(t('fForkH'), t('fFork', { road: st.road }));
    if (b && b.usual != null) fact(t(b.usual < 0.3 ? 'fThere0' : b.usual < 0.6 ? 'fThere1' : 'fThere2'), t('fThere', { de: place(a.name).de, r: range(b.usual) }), true);
    if (v.habit >= 0.4) fact(t('fBusyH'), t('fBusy', { d: st.days || 28, r: range(v.habit) }), true);
    if (st.down >= 10) fact(t('fDownH'), t('fDown', { p: N.nf(st.down, 0), d: st.days || 28 }), !v.stop);
    if (!a) fact(null, t('fNoAlt'));
    if (v.others.length) {
      var li = el('li', { class: 'sb-more' }, el('b', null, t(a.before ? 'fMoreBH' : 'fMoreH')), ' ');
      v.others.forEach(function (o, i) {
        var s = goal(o.a, cx), km = N.nf(Math.round(o.a.km));
        if (i) li.appendChild(document.createTextNode(', '));
        li.appendChild(s ? el('button', { type: 'button', class: 'linkbtn', onclick: function () { open(s); } }, o.a.name) : document.createTextNode(o.a.name));
        li.appendChild(document.createTextNode(' (' + (o.c.n ? t('fMoreFree', { km: km, n: o.c.free }) : t('fMoreKm', { km: km })) + ')'));
      });
      li.appendChild(document.createTextNode('.'));
      facts.push(li);
    }
    if (!v.live) fact(null, t('fNoLive'));
    var A = window.NAPAPP, node, btn = el('button', { type: 'button', class: 'btn sm sb-toggle', onclick: function () {
      A.set('stops', A.state.stops === 'full' ? 'simple' : 'full'); sync(); node.scrollIntoView({ block: 'nearest' });
    } });
    function sync() {
      var full = A.state.stops === 'full';
      node.classList.toggle('full', full); btn.setAttribute('aria-expanded', String(full)); btn.textContent = t(full ? 'slLess' : 'slMore');
    }
    node = el('section', { class: 'slowbox' + (v.stop ? ' calm' : ''), 'aria-label': t('slowTag') }, el('div', { class: 'sb-in' },
      el('div', { class: 'sb-main' },
        el('div', null, el('h3', null, head(st, v, stops)), el('p', { class: 'why' }, v.stop && a ? t('wCalm', place(a.name)) + ' ' + why(st, v) : why(st, v))),
        times(st, v)),
      el('div', { class: 'sb-side' },
        a ? el('div', null, sign(st, b, cx, stops), at ? el('div', { class: 'go' },
          el('a', { class: 'btn' + (v.stop ? '' : ' primary'), href: maps(at), rel: 'noopener noreferrer', target: '_blank' }, t('slTake', place(a.name))),
          el('button', { type: 'button', class: 'btn', onclick: function () { open(at); } }, t('slSee'))) : null) : null,
        facts.length ? el('ul', { class: 'facts' }, facts) : null),
      el('p', { class: 'src sb-more' }, t('slSrc')), btn));
    sync();
    return { node: node, stay: v.stop || !a };
  }

  // ---- Rede: every motorway stop

  function svg(name, attrs, kids) {
    var e = document.createElementNS('http://www.w3.org/2000/svg', name);
    Object.keys(attrs || {}).forEach(function (k) { e.setAttribute(k, attrs[k]); });
    (kids || []).forEach(function (k) { e.appendChild(k); });
    return e;
  }
  var RANK = { good: 0, tight: 1, slow: 2 };
  function dot(tier, x, y, k) {
    if (tier !== 'slow') return svg('circle', { class: 'mw-' + tier, cx: x, cy: y, r: 4.5 * k });
    return svg('g', { class: 'mw-slow', transform: 'translate(' + x + ' ' + y + ')' }, [svg('circle', { r: 10 * k }),
      svg('path', { d: GLASS, transform: 'scale(' + 0.48 * k + ') translate(-12 -12)' })]);
  }
  // Both sides of one area: same road, same name.
  function areas(stops) {
    var by = {}, out = [];
    stops.forEach(function (s) { var k = s.road + '|' + s.name; if (!by[k]) out.push(by[k] = []); by[k].push(s); });
    return out;
  }
  function has(s) {
    var p = { kw: N.nf(s.kw, 1), n: s.chargers };
    return t(s.how === 'ac' ? 'hAc' : s.how === 'noccs' ? 'hNoCcs' : s.how === 'share' && s.chargers === 1 ? 'hShare' : s.how === 'wait' ? 'hWait' : 'hOther', p);
  }
  function section(root, M) {
    N.clear(root);
    if (!M || !M.stops || !M.stops.length) return false;
    var m = M.map, n = { slow: 0, tight: 0, good: 0 }, list = areas(M.stops);
    M.stops.forEach(function (s) { n[s.tier]++; });
    var pts = list.map(function (g) {
      var worst = g.slice().sort(function (a, b) { return RANK[b.tier] - RANK[a.tier]; })[0].tier, avg = function (k) { return g.reduce(function (a, s) { return a + s[k]; }, 0) / g.length; };
      return [worst, Math.round((avg('lon') - m.lon) * m.c * m.k * 10) / 10, Math.round((m.lat - avg('lat')) * m.k * 10) / 10];
    }).sort(function (a, b) { return RANK[a[0]] - RANK[b[0]]; });
    var map = svg('svg', { class: 'mwmap', viewBox: '-6 -6 394 762', role: 'img', 'aria-label': t('mwMap') },
      [svg('path', { class: 'mw-land', d: m.land }), svg('path', { class: 'mw-road', d: m.roads })]
        .concat(pts.map(function (p) { return dot(p[0], p[1], p[2], 1); })));
    var key = function (tier, txt) { return el('li', null, svg('svg', { width: 22, height: 22, viewBox: '-11 -11 22 22', 'aria-hidden': 'true' }, [dot(tier, 0, 0, 0.9)]), el('span', null, t(txt)), el('b', null, N.nf(n[tier]))); };
    var rows = list.map(function (g) { return g.filter(function (s) { return s.tier === 'slow'; }); }).filter(function (g) { return g.length; })
      .sort(function (a, b) { return (+String(a[0].road).slice(1) || 999) - (+String(b[0].road).slice(1) || 999) || a[0].name.localeCompare(b[0].name, 'pt'); });
    var last = null, uniq = function (xs) { return xs.filter(function (x, i) { return x && xs.indexOf(x) === i; }); };
    var body = rows.map(function (g) {
      var road = g[0].road, first = road !== last, slow = g.filter(function (s) { return s.second; }), worst = slow.length ? Math.max.apply(null, slow.map(function (s) { return s.second; })) : null;
      var down = g.map(function (s) { return s.down || 0; }), top = Math.max.apply(null, down);
      last = road;
      return el('tr', null,
        el('td', { class: 'l' }, road ? el('span', { class: 'shield' + (first ? '' : ' sr') }, road) : '—'),
        el('th', { scope: 'row', class: 'l' }, el('a', { href: N.pageHref('index') + '?posto=' + encodeURIComponent(g[0].sites[0]) }, g[0].name)),
        el('td', { class: 'l muted' }, g.length > 1 ? t('dirBoth') : t('dir' + g[0].heading)),
        el('td', { class: 'l' }, uniq(g.map(has)).join('; ')),
        el('td', null, el('b', null, worst ? dur(worst) : '—')),
        el('td', { class: top >= 50 ? 'bad' : null }, top < 10 ? '' : uniq(down.map(function (x) { return N.nf(x, 0) + (N.lang() === 'pt' ? ' %' : '%'); })).join(' / ')));
    });
    var days = Math.max.apply(null, M.stops.map(function (s) { return s.days || 0; }));
    N.add(root, [el('p', { class: 'mw-lead' }, t('mwLead', { n: N.nf(M.stops.length), s: N.nf(n.slow) })),
      el('div', { class: 'mw' },
        el('div', { class: 'mw-fig' }, map, el('ul', { class: 'mw-key' }, key('slow', 'mwSlow'), key('tight', 'mwTight'), key('good', 'mwGood')), el('p', { class: 'src' }, t('mwPair'))),
        el('div', { class: 'mw-list' }, el('div', { class: 'card' }, el('div', { class: 'scroll', tabindex: '0', role: 'group', 'aria-label': t('mwCap') },
          el('table', { class: 'mwt' }, el('caption', { class: 'sr' }, t('mwCap')),
            el('thead', null, el('tr', null, ['mwRoad', 'mwName', 'mwDir', 'mwHas', 'mwTime', 'mwDown'].map(function (k, i) { return el('th', { scope: 'col', class: i < 4 ? 'l' : null }, t(k)); }))),
            el('tbody', null, body)))), el('p', { class: 'src' }, t('mwNote', { d: days || 28 }))))]);
    return true;
  }

  window.NAP_STOPS = { GLASS: GLASS, count: count, usual: usual, rank: rank, advise: advise, topUp: topUp, goal: goal, dur: dur, place: place, tag: tag, icon: icon, small: small, box: box, section: section };
})();
