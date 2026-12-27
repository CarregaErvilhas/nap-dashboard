// "Para operadores": deterministic multi-source anomalies per OPC, OPC churn,
// and weekly editorial insights. All data text goes through N.el / N.md (DOM text nodes only).
'use strict';
(function () {
  var N = window.NAP, el = N.el, t = N.t;
  N.addStrings({
    opsH1: 'O que os teus dados dizem no NAP',
    opsLead: 'Escolhe o operador para ver as anomalias encontradas nos dados que publica, com a regra de cada uma e exemplos reais.',
    hIns: 'Destaques da semana',
    insNote: 'Análise editorial semanal de {d} sobre os dados multi-fonte ({m}).',
    insKind_pattern: 'Padrão sistémico',
    insKind_delta: 'Evolução semanal',
    insKind_driver_impact: 'Impacto no condutor',
    insKind_long_tail: 'Sinal emergente',
    insKind_network_shift: 'Mudança na rede',
    insImpact_high: 'Impacto alto',
    insImpact_medium: 'Impacto médio',
    hPick: 'Anomalias por operador',
    pickLabel: 'Operador (código e nome)',
    pickAll: 'Todos: ver a tabela resumo',
    srcLabel: 'Fonte',
    srcAll: 'Todas as fontes',
    src_nap: 'NAP estático',
    src_hardware: 'OSM / 800 V',
    src_caop: 'CAOP (concelhos)',
    src_dynamic: 'NAP dinâmico',
    src_archive: 'AmpereArchive',
    hChurn: 'Entradas, saídas e mudanças de operadores',
    churnNote: 'Rotatividade de OPCs desde {d} ({n} alterações). Limiares: entrada/saída sempre; variação só se |Δtomadas| ≥ 20 e ≥ 20%.',
    chOp: 'Operador', chState: 'Estado', chSites: 'Locais', chPts: 'Tomadas', chNote: 'Nota',
    chSt_new: 'Novo', chSt_left: 'Saiu', chSt_growth: 'Crescimento', chSt_drop: 'Quebra', chSt_rename: 'Possível mudança de nome',
    hErrs: 'Erros reportáveis nos dados oficiais',
    errsNote: 'Problemas de toda a rede, para quem gere os dados (NAP, MOBI.E, DGEG). A lista completa por tomada está no errors.md.',
    errsLink: 'Ler o errors.md completo no GitHub',
    repNote: 'Anomalias determinísticas de {d} (retrato {s}). Impossível = viola a física ou o esquema; suspeito = merece ser revisto.',
    repNone: 'Sem relatório de anomalias disponível.',
    repCut: 'O relatório passou o limite de tamanho do site: a lista de anomalias por operador ficou de fora (—). Os totais contam tudo; o detalhe completo está no GitHub.',
    repCutAll: 'O relatório passou o limite de tamanho do site e ficou sem a lista de operadores. O detalhe completo está no GitHub.',
    tSummary: 'Resumo por operador ({n} operadores)',
    cOp: 'Operador', cSites: 'locais', cPts: 'tomadas', cImp: 'impossíveis', cSus: 'suspeitos', cFind: 'anomalias',
    rule: 'Regra', affected: 'Afetados',
    none: 'Sem anomalias detalhadas para este operador com os filtros atuais.',
    evidence: 'Ver detalhe completo no GitHub',
    evidenceCsv: 'Descarregar CSV no GitHub',
    sumLine: '{s} locais, {p} tomadas: {i} casos impossíveis e {u} suspeitos.',
    sev_CRÍTICO: 'Crítico', sev_ALTO: 'Alto', sev_MÉDIO: 'Médio', sev_BAIXO: 'Baixo',
    back: 'Voltar à tabela resumo',
    colSite: 'Posto', colSocket: 'Tomada', colDetail: 'Detalhe',
    sortDesc: 'Ordenável', sortSorted: 'Ordenado por {col}, {dir}, {n} operadores', sortAsc: 'crescente', sortDsc: 'decrescente',
    unit_conn: 'conectores', unit_point: 'tomadas', unit_site: 'locais',
    // Rule titles & descriptions (PT)
    rt_ohm_over: 'Potência declarada acima da física (sobredeclaração)',
    rd_ohm_over: 'ratio = max_power_w / (V × I) em monofásico/DC ou √3 × V × I em mode3AC3p > 1,25.',
    rt_power_cap_global: 'Potência acima do teto físico global (> 1500 kW)',
    rd_power_cap_global: 'max_power_w > 1 500 000 W ou available_charging_power > 1 500 000 W.',
    rt_voltage_impossible: 'Tensão acima de 1500 V (limite da baixa tensão)',
    rd_voltage_impossible: 'voltage > 1500 V.',
    rt_vi_nonpositive: 'Tensão, corrente ou potência zero ou negativa',
    rd_vi_nonpositive: 'voltage <= 0, max_current <= 0 ou max_power_w <= 0.',
    rt_mode_connector: 'Conector incompatível com o modo de carga (AC/DC)',
    rd_mode_connector: 'Tomada só-AC em mode4DC/ccs ou só-DC em mode1/mode2/mode3.',
    rt_plug_cap_ac: 'Teto físico da tomada AC excedido',
    rd_plug_cap_ac: 'Potência declarada excede o máximo físico da família de tomada AC.',
    rt_dup_connector: 'Conector duplicado no mesmo ponto',
    rd_dup_connector: 'Chave (site_id, point_id, connector_type) repetida.',
    rt_dc_800v_class: 'Classe de tensão DC errada para carros de 800 V',
    rd_dc_800v_class: 'NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V.',
    rt_dc_placeholder_v: 'Tensão predefinida (750 V / 600 V) em conector DC',
    rd_dc_placeholder_v: 'Conector DC com 750 V ou 600 V (valor legado CHAdeMO).',
    rt_outside_pt: 'Coordenadas fora dos limites de Portugal',
    rd_outside_pt: 'Latitude/longitude fora dos retângulos do Continente, dos Açores e da Madeira.',
    rt_nuts_mismatch: 'NUTS1 em desacordo com as coordenadas',
    rd_nuts_mismatch: 'nuts1 (PT1/PT2/PT3) contradiz a região das coordenadas.',
    rt_enum_invalid: 'Valor fora dos enums do schema DATEX II 3.3',
    rd_enum_invalid: 'charging_mode, connector_type, connector_format ou usage_type fora do XSD.',
    rt_removed_in_static: 'Ponto marcado removed no dinâmico ainda no estático',
    rd_removed_in_static: 'Estado dinâmico removed enquanto ativo no inventário estático.',
    rt_caop_district: 'Coordenadas fora do distrito implicado pelo código do posto',
    rd_caop_district: 'O polígono oficial da CAOP é de um distrito diferente do indicado pelo código no site_id.',
    rt_ohm_under: 'Potência declarada abaixo da física (subdeclaração)',
    rd_ohm_under: 'ratio = max_power_w / esperada < 0,75.',
    rt_plug_cap_dc: 'Teto de potência da tomada DC excedido',
    rd_plug_cap_dc: 'Potência declarada acima do limite da família de tomada DC.',
    rt_fake_3p: 'Ponto declarado trifásico sem potência trifásica',
    rd_fake_3p: 'mode3AC3p com tensão 230/240 V e potência declarada < 11 kW.',
    rt_dc_missing_v: 'Conector DC sem tensão declarada',
    rd_dc_missing_v: 'Conector DC sem tensão numérica positiva.',
    rt_format_mode: 'Formato socket em carregamento DC',
    rd_format_mode: 'connector_format = socket em mode4DC ou ccs.',
    rt_caop_concelho: 'Coordenadas noutro concelho do mesmo distrito',
    rd_caop_concelho: 'Polígono oficial CAOP diverge do concelho do código (mesmo distrito).',
    rt_prolonged_outage: 'Posto com avaria prolongada no AmpereArchive (≥ 80%)',
    rd_prolonged_outage: 'Percentagem observada em outOfOrder/inoperative ≥ 80% na janela.',
    rt_counts_mismatch: 'Contagem n_points incoerente com os pontos publicados',
    rd_counts_mismatch: 'n_points = 0, sem linhas de ponto ou diferente de point_id distintos.',
    rt_emi3_suffix: 'Sufixo de tomada eMI3 diverge do point_id',
    rd_emi3_suffix: 'Último segmento de point_external_id difere do sufixo numérico de point_id.',
    rt_point_site_op_mismatch: 'Operador do ponto diverge do operador do site',
    rd_point_site_op_mismatch: 'operator_id do ponto difere do operator_id do site.',
    rt_missing_operator: 'Site sem operator_id declarado no NAP',
    rd_missing_operator: 'operator_id vazio ou nulo.',
    rt_name_fragmentation: 'Grafias fragmentadas do nome do operador',
    rd_name_fragmentation: 'Mesmo operator_id publicado com várias grafias de operator_name.',
    rt_usage_missing: 'usage_type em falta',
    rd_usage_missing: 'usage_type vazio ou nulo.',
    rt_postcode_format: 'Código postal fora do formato CP7 ou cidade em falta',
    rd_postcode_format: 'city vazia, postcode vazio ou fora do formato NNNN-NNN.',
    rt_metadata_missing: 'auth_methods vazio ou last_updated inválido',
    rd_metadata_missing: 'auth_methods vazio ou last_updated omisso, futuro ou anterior a 2020.',
    rt_dc_voltage_diff: 'Tensão DC difere do OSM na mesma classe',
    rd_dc_voltage_diff: 'Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM.'
  }, {
    opsH1: 'What your data says on the NAP',
    opsLead: 'Pick the operator to see the anomalies found in its published data, with the rule behind each one and real examples.',
    hIns: 'Weekly highlights',
    insNote: 'Weekly editorial analysis of {d} over multi-source data ({m}).',
    insKind_pattern: 'Systemic pattern',
    insKind_delta: 'Week-over-week',
    insKind_driver_impact: 'Driver impact',
    insKind_long_tail: 'Emerging signal',
    insKind_network_shift: 'Network shift',
    insImpact_high: 'High impact',
    insImpact_medium: 'Medium impact',
    hPick: 'Anomalies by operator',
    pickLabel: 'Operator (code and name)',
    pickAll: 'All: see the summary table',
    srcLabel: 'Source',
    srcAll: 'All sources',
    src_nap: 'Static NAP',
    src_hardware: 'OSM / 800 V',
    src_caop: 'CAOP (municipalities)',
    src_dynamic: 'Dynamic NAP',
    src_archive: 'AmpereArchive',
    hChurn: 'Operators joining, leaving and changing',
    churnNote: 'Operator churn since {d} ({n} changes). Thresholds: entries/exits always; change only if |Δsockets| ≥ 20 and ≥ 20%.',
    chOp: 'Operator', chState: 'Status', chSites: 'Sites', chPts: 'Sockets', chNote: 'Note',
    chSt_new: 'New', chSt_left: 'Left', chSt_growth: 'Growth', chSt_drop: 'Drop', chSt_rename: 'Possible rename',
    hErrs: 'Reportable errors in the official data',
    errsNote: 'Network-wide problems, for the data owners (NAP, MOBI.E, DGEG). The full per-socket list is in errors.md.',
    errsLink: 'Read the full errors.md on GitHub',
    repNote: 'Deterministic anomalies of {d} (snapshot {s}). Impossible = breaks physics or schema; suspect = worth a review.',
    repNone: 'No anomaly report available.',
    repCut: 'The report exceeded the site size limit: the per-operator list of findings was left out (—). Totals count everything; the full detail is on GitHub.',
    repCutAll: 'The report exceeded the site size limit and has no operator list. The full detail is on GitHub.',
    tSummary: 'Summary by operator ({n} operators)',
    cOp: 'Operator', cSites: 'sites', cPts: 'sockets', cImp: 'impossible', cSus: 'suspect', cFind: 'findings',
    rule: 'Rule', affected: 'Affected',
    none: 'No detailed findings for this operator under the active filters.',
    evidence: 'See full detail on GitHub',
    evidenceCsv: 'Download CSV on GitHub',
    sumLine: '{s} sites, {p} sockets: {i} entities in impossible categories and {u} in suspect ones.',
    sev_CRÍTICO: 'Critical', sev_ALTO: 'High', sev_MÉDIO: 'Medium', sev_BAIXO: 'Low',
    back: 'Back to the summary table',
    colSite: 'Site', colSocket: 'Socket', colDetail: 'Detail',
    sortDesc: 'Sortable', sortSorted: 'Sorted by {col}, {dir}, {n} operators', sortAsc: 'ascending', sortDsc: 'descending',
    unit_conn: 'connectors', unit_point: 'sockets', unit_site: 'sites',
    // Rule titles & descriptions (EN)
    rt_ohm_over: 'Declared power exceeds physics (over-declared)',
    rd_ohm_over: 'ratio = max_power_w / (V × I) for 1-phase/DC or √3 × V × I for mode3AC3p > 1.25.',
    rt_power_cap_global: 'Power above global physical cap (> 1500 kW)',
    rd_power_cap_global: 'max_power_w > 1,500,000 W or available_charging_power > 1,500,000 W.',
    rt_voltage_impossible: 'Voltage above 1500 V (low-voltage limit)',
    rd_voltage_impossible: 'voltage > 1500 V.',
    rt_vi_nonpositive: 'Zero or negative voltage, current or power',
    rd_vi_nonpositive: 'voltage <= 0, max_current <= 0 or max_power_w <= 0.',
    rt_mode_connector: 'Connector incompatible with charging mode (AC/DC)',
    rd_mode_connector: 'AC-only plug in mode4DC/ccs or DC-only plug in mode1/mode2/mode3.',
    rt_plug_cap_ac: 'AC connector physical power cap exceeded',
    rd_plug_cap_ac: 'Declared power exceeds the physical maximum of the AC plug family.',
    rt_dup_connector: 'Duplicate connector on the same point',
    rd_dup_connector: 'Repeated (site_id, point_id, connector_type) key.',
    rt_dc_800v_class: 'Wrong DC voltage class for 800 V cars',
    rd_dc_800v_class: 'NAP and installed equipment (OSM/catalogue) sit on opposite sides of 500 V.',
    rt_dc_placeholder_v: 'Placeholder voltage (750 V / 600 V) on DC connector',
    rd_dc_placeholder_v: 'DC connector with 750 V or 600 V (legacy CHAdeMO placeholder).',
    rt_outside_pt: 'Coordinates outside Portugal bounds',
    rd_outside_pt: 'Latitude/longitude outside Mainland, Azores and Madeira bounding boxes.',
    rt_nuts_mismatch: 'NUTS1 disagrees with coordinates',
    rd_nuts_mismatch: 'nuts1 (PT1/PT2/PT3) contradicts the coordinate region.',
    rt_enum_invalid: 'Value outside DATEX II 3.3 schema enums',
    rd_enum_invalid: 'charging_mode, connector_type, connector_format or usage_type not in XSD.',
    rt_removed_in_static: 'Point marked removed in dynamic feed still in static',
    rd_removed_in_static: 'Dynamic status is removed while still active in static inventory.',
    rt_caop_district: 'Coordinates outside the district implied by site code',
    rd_caop_district: 'Official CAOP polygon is in a different district than the site_id code.',
    rt_ohm_under: 'Declared power below physics (under-declared)',
    rd_ohm_under: 'ratio = max_power_w / expected < 0.75.',
    rt_plug_cap_dc: 'DC connector power cap exceeded',
    rd_plug_cap_dc: 'Declared power above the DC plug family limit.',
    rt_fake_3p: 'Declared three-phase without three-phase power',
    rd_fake_3p: 'mode3AC3p with 230/240 V and declared power < 11 kW.',
    rt_dc_missing_v: 'DC connector missing declared voltage',
    rd_dc_missing_v: 'DC connector without a positive numeric voltage.',
    rt_format_mode: 'Socket format on DC charging mode',
    rd_format_mode: 'connector_format = socket with mode4DC or ccs.',
    rt_caop_concelho: 'Coordinates in another municipality of the same district',
    rd_caop_concelho: 'Official CAOP polygon differs from code municipality (same district).',
    rt_prolonged_outage: 'Site with prolonged outage in AmpereArchive (≥ 80%)',
    rd_prolonged_outage: 'Observed share in outOfOrder/inoperative ≥ 80% over the window.',
    rt_counts_mismatch: 'n_points count inconsistent with published points',
    rd_counts_mismatch: 'n_points = 0, no point rows or differs from distinct point_ids.',
    rt_emi3_suffix: 'eMI3 socket suffix differs from point_id',
    rd_emi3_suffix: 'Last segment of point_external_id differs from numeric suffix of point_id.',
    rt_point_site_op_mismatch: 'Point operator differs from site operator',
    rd_point_site_op_mismatch: 'Point operator_id differs from site operator_id.',
    rt_missing_operator: 'Site missing operator_id in NAP',
    rd_missing_operator: 'Empty or null operator_id.',
    rt_name_fragmentation: 'Fragmented operator name spellings',
    rd_name_fragmentation: 'Same operator_id published with multiple operator_name spellings.',
    rt_usage_missing: 'Missing usage_type',
    rd_usage_missing: 'Empty or null usage_type.',
    rt_postcode_format: 'Postcode outside CP7 format or missing city',
    rd_postcode_format: 'Missing city, missing postcode or not matching NNNN-NNN.',
    rt_metadata_missing: 'Empty auth_methods or invalid last_updated',
    rd_metadata_missing: 'Empty auth_methods or missing/future/pre-2020 last_updated.',
    rt_dc_voltage_diff: 'DC voltage differs from OSM in the same class',
    rd_dc_voltage_diff: 'Same class (<500 V or >500 V), but different value from OSM.'
  });

  var R = null, sort = { k: 'imp', dir: -1 };
  var ORDER = ['CRÍTICO', 'ALTO', 'MÉDIO', 'BAIXO'];
  var $ = function (id) { return document.getElementById(id); };
  var sev = function (s) { return el('span', { class: 'sev', 'data-sev': s }, t('sev_' + s)); };

  function pick(id, focus) {
    $('opSel').value = id || '';
    try { history.replaceState(null, '', id ? '#opc-' + encodeURIComponent(id) : location.pathname + location.search); } catch (e) {}
    view();
    if (focus) $('opView').focus();
  }

  function siteHref(site, oop) {
    return N.pageHref('index') + '?posto=' + encodeURIComponent(oop || site);
  }

  function renderInsights() {
    var sec = $('destaques'), box = $('insView'), note = $('insNote');
    var ins = R && R.insights;
    if (!ins || !ins.insights || !ins.insights.length) { sec.hidden = true; return; }
    sec.hidden = false;
    var pt = window.NAPAPP.state.lang === 'pt';
    var model = ins.model ? ins.model.split('/').pop() : 'LLM';
    note.textContent = t('insNote', { d: ins.date || R.date || '?', m: model });
    var sum = pt ? ins.summary_pt : ins.summary_en;
    N.clear(box);
    if (sum) box.appendChild(el('p', { class: 'muted' }, sum));
    box.appendChild(el('div', { class: 'insight-grid mt12' }, ins.insights.map(function (x) {
      var title = pt ? x.title_pt : x.title_en;
      var body = pt ? x.body_pt : x.body_en;
      var chips = [];
      (x.opcs || []).forEach(function (oid) {
        chips.push(el('button', { type: 'button', class: 'chip chip-op', onclick: function () { pick(oid, true); } }, oid));
      });
      (x.sites || []).forEach(function (sid) {
        chips.push(el('a', { class: 'chip chip-link', href: N.pageHref('index') + '?posto=' + encodeURIComponent(sid) }, sid + ' →'));
      });
      return el('article', { class: 'insight' },
        el('div', { class: 'insight-head' },
          el('span', { class: 'badge', 'data-impact': x.impact || 'medium' }, t('insImpact_' + (x.impact || 'medium'))),
          el('span', { class: 'badge' }, t('insKind_' + (x.kind || 'pattern')))),
        el('h3', null, title || ''),
        el('p', null, body || ''),
        x.evidence ? el('p', { class: 'muted' }, x.evidence) : null,
        chips.length ? el('div', { class: 'chips' }, chips) : null);
    })));
  }

  function renderChurn() {
    var sec = $('mudancas'), box = $('churnView'), note = $('churnNote');
    var ch = R && R.churn;
    if (!ch || !ch.items || !ch.items.length) { sec.hidden = true; return; }
    sec.hidden = false;
    note.textContent = t('churnNote', { d: ch.since || '?', n: ch.items.length });
    N.clear(box).appendChild(el('div', { class: 'card' },
      el('div', { class: 'scroll', tabindex: '0', role: 'group', 'aria-label': t('hChurn') },
        el('table', null,
          el('thead', null, el('tr', null,
            el('th', { class: 'l', scope: 'col' }, t('chOp')),
            el('th', { scope: 'col' }, t('chState')),
            el('th', { scope: 'col' }, t('chSites')),
            el('th', { scope: 'col' }, t('chPts')),
            el('th', { class: 'l', scope: 'col' }, t('chNote')))),
          el('tbody', null, ch.items.map(function (c) {
            return el('tr', null,
              el('th', { class: 'l', scope: 'row' },
                el('a', { href: '#opc-' + encodeURIComponent(c.id), onclick: function (e) { e.preventDefault(); pick(c.id, true); } }, c.id),
                ' ', c.name || ''),
              el('td', null, t('chSt_' + c.state)),
              el('td', null, N.nf(c.sites_prev) + ' → ' + N.nf(c.sites_now)),
              el('td', null, N.nf(c.points_prev) + ' → ' + N.nf(c.points_now)),
              el('td', { class: 'l' }, c.note || ''));
          }))))));
  }

  function filterFindings(o, src) {
    if (!src) return o.findings || [];
    return (o.findings || []).filter(function (f) { return f.src === src; });
  }

  var summaryState = null;
  function table(src) {
    var cut = !!R.findings_omitted;
    var cols = [['id', 'cOp'], ['sites', 'cSites'], ['points', 'cPts'], ['imp', 'cImp'], ['sus', 'cSus'], ['n', 'cFind']];
    var compareRows = function (a, b) {
      var x = a[sort.k], y = b[sort.k];
      if (x == null) x = -1;
      if (y == null) y = -1;
      return (typeof x === 'string' ? x.localeCompare(y) : x - y) * sort.dir || b.sus - a.sus;
    };
    var rows = R.opcs.map(function (o) {
      var fs = filterFindings(o, src);
      return Object.assign({}, o, { n: cut ? null : fs.length });
    }).filter(function (o) {
      return !src || cut || o.n > 0;
    }).slice().sort(compareRows);
    var status = el('p', { class: 'sr-only', role: 'status', 'aria-live': 'polite' });
    var ths = cols.map(function (c) {
      var btn = el('button', {
        type: 'button', 'aria-description': t('sortDesc'),
        onclick: function () {
          sort = { k: c[0], dir: sort.k === c[0] ? -sort.dir : (c[0] === 'id' ? 1 : -1) };
          reorderSummary(c);
        }
      }, t(c[1]));
      return el('th', { scope: 'col', 'aria-sort': sort.k === c[0] ? (sort.dir > 0 ? 'ascending' : 'descending') : null }, btn);
    });
    var trs = rows.map(function (o) {
      var tr = el('tr', null,
        el('th', { scope: 'row', class: 'l' }, el('a', { href: '#opc-' + encodeURIComponent(o.id), onclick: function (e) { e.preventDefault(); pick(o.id, true); } }, o.id), ' ', o.name),
        el('td', null, N.nf(o.sites)), el('td', null, N.nf(o.points)), el('td', null, N.nf(o.imp)), el('td', null, N.nf(o.sus)), el('td', null, o.n == null ? '—' : o.n));
      tr._row = o;
      return tr;
    });
    var tbody = el('tbody', null, trs);
    var wrap = el('div', { class: 'card' },
      status,
      el('div', { class: 'scroll', tabindex: '0', role: 'group', 'aria-label': t('tSummary', { n: rows.length }) },
        el('table', null, el('caption', null, t('tSummary', { n: rows.length })),
          el('thead', null, el('tr', null, ths)),
          tbody)));
    summaryState = { src: src, wrap: wrap, tbody: tbody, ths: ths, cols: cols, status: status, trs: trs };
    function reorderSummary(col) {
      var dirName = sort.dir > 0 ? 'ascending' : 'descending';
      summaryState.ths.forEach(function (th, i) {
        if (summaryState.cols[i][0] === sort.k) th.setAttribute('aria-sort', dirName);
        else th.removeAttribute('aria-sort');
      });
      summaryState.trs.slice().sort(function (ra, rb) { return compareRows(ra._row, rb._row); }).forEach(function (tr) {
        summaryState.tbody.appendChild(tr);
      });
      summaryState.status.textContent = t('sortSorted', {
        col: t(col[1]),
        dir: sort.dir > 0 ? t('sortAsc') : t('sortDsc'),
        n: N.nf(summaryState.trs.length)
      });
    }
    return wrap;
  }

  function renderFinding(x) {
    if (x.code) {
      var pct = x.tot ? ' (' + N.nf(100 * x.n / x.tot, 1) + '%)' : '';
      var aff = N.nf(x.n) + ' / ' + N.nf(x.tot) + ' ' + t('unit_' + (x.unit || 'conn')) + pct;
      var tbl = x.samples && x.samples.length ? el('div', { class: 'scroll ev-table' },
        el('table', null,
          el('thead', null, el('tr', null,
            el('th', { class: 'l', scope: 'col' }, t('colSite')),
            el('th', { class: 'l', scope: 'col' }, t('colSocket')),
            el('th', { class: 'l', scope: 'col' }, t('colDetail')))),
          el('tbody', null, x.samples.map(function (s) {
            return el('tr', null,
              el('td', { class: 'l' }, el('a', { href: siteHref(s.site, s.oop) }, s.site)),
              el('td', { class: 'l' }, el('code', null, s.evse || '—')),
              el('td', { class: 'l' }, s.detail || ''));
          })))) : null;
      return el('div', { class: 'finding' },
        el('h4', null, sev(x.sev), el('span', null, t('rt_' + x.code)), el('span', { class: 'badge' }, t('src_' + x.src))),
        el('p', null, el('b', null, t('rule') + ': '), t('rd_' + x.code)),
        el('p', null, el('b', null, t('affected') + ': '), aff),
        tbl);
    }
    return el('div', { class: 'finding', lang: 'pt' },
      el('h4', null, sev(x.sev), el('span', null, N.md(x.title))),
      x.rule ? el('p', null, el('b', null, t('rule') + ': '), N.md(x.rule)) : null,
      x.affected ? el('p', null, el('b', null, t('affected') + ': '), N.md(x.affected)) : null);
  }

  function one(o, src) {
    var f = filterFindings(o, src).slice().sort(function (a, b) { return ORDER.indexOf(a.sev) - ORDER.indexOf(b.sev); });
    var detHref = (R.details_url || R.url) + '#' + (o.anchor || 'opc-' + encodeURIComponent(o.id));
    return el('div', { class: 'card' },
      el('h3', null, o.id + ' ' + o.name),
      el('p', null, t('sumLine', { s: N.nf(o.sites), p: N.nf(o.points), i: N.nf(o.imp), u: N.nf(o.sus) })),
      f.length ? f.map(renderFinding) : el('p', { class: 'muted' }, t(R.findings_omitted ? 'repCut' : 'none')),
      el('div', { class: 'actions' },
        el('a', { class: 'btn primary', href: detHref, rel: 'noopener', target: '_blank' }, t('evidence')),
        R.evidence_url ? el('a', { class: 'btn', href: R.evidence_url, rel: 'noopener', target: '_blank' }, t('evidenceCsv')) : null,
        el('button', { class: 'btn', type: 'button', onclick: function () { pick('', true); } }, t('back'))));
  }

  function view() {
    if (!R) return;
    renderInsights();
    renderChurn();
    var note = $('repNote');
    if (!R.opcs.length) { note.textContent = t(R.truncated ? 'repCutAll' : 'repNone'); N.clear($('opView')); return; }
    note.textContent = t('repNote', { d: R.date || '?', s: (R.snapshot || R.date || '?').slice(0, 10) }) +
      (R.findings_omitted ? ' ' + t('repCut') : '');

    var sel = $('opSel'), cur = sel.value;
    if (sel.options.length < 2) R.opcs.slice().sort(function (a, b) { return a.id.localeCompare(b.id); }).forEach(function (o) {
      sel.appendChild(el('option', { value: o.id }, o.id + ' ' + o.name));
    });
    sel.value = cur;

    var srcSel = $('srcSel'), curSrc = srcSel.value;
    if (srcSel.options.length < 2) {
      var srcs = (R.sources && R.sources.length) ? R.sources : ['nap', 'hardware', 'caop', 'dynamic', 'archive'];
      srcs.forEach(function (s) { srcSel.appendChild(el('option', { value: s }, t('src_' + s))); });
    } else {
      for (var i = 1; i < srcSel.options.length; i++) {
        srcSel.options[i].textContent = t('src_' + srcSel.options[i].value);
      }
    }
    srcSel.value = curSrc;

    var o = R.opcs.find(function (x) { return x.id === cur; });
    N.clear($('opView')).appendChild(o ? one(o, curSrc) : table(curSrc));
  }

  N.initChrome();
  N.onLang(view);
  $('opSel').addEventListener('change', function () { pick($('opSel').value); });
  $('srcSel').addEventListener('change', view);
  N.load('opc').then(function (r) {
    R = r; view();
    var h = /^#opc-(.+)$/.exec(location.hash);
    if (h) pick(decodeURIComponent(h[1]));
  }).catch(function () { $('repNote').textContent = t('loadFail'); });
})();
