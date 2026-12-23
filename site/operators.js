// Who is who among the operators (OPC): the one table of their codes and names.
// The browser uses it here, the pipeline reads the same rows (scripts/operator_table.py)
// and ohmigo_dataset.py publishes them in the network model (`operators`), for ohmigo and
// olh'o'posto. How to add a name or an operator: docs/pipeline.md, "Operator names".
(function () {
  'use strict';
  // One row per NAP operatorId. `code`: the 3 letters that start its site ids, the same as
  // MOBI.E's partyId. `name`: what the site calls it. `also`: every other name in use, today
  // or in the archive (case, accents, punctuation and legal suffixes don't matter). `legal`:
  // the company, exactly as in DGEG's list. `group`: companies people look for as one; the
  // filter joins them, the statistics don't.
  // The names come from the NAP, OSM and DGEG, never from the PCVE tracker (no reuse licence).
  // "Galp Electric" is OSM's brand for Galp Power and Galpgeste alike: without the company, the larger one.
  // <operators> strict JSON, read by scripts/operator_table.py too.
  var TABLE = [
    {"id": "ACCI", "code": "ACC", "name": "Acciona", "also": ["Acciona Recarga Portugal"], "legal": "Acciona Recarga Portugal, Unipessoal Lda"},
    {"id": "ALFA", "code": "ALF", "name": "Alfa Energia", "legal": "Alfa Energia, Lda."},
    {"id": "ATLA", "code": "ATL", "name": "Atlante", "also": ["Atlante Portugal", "Atlante Infra Portugal"], "legal": "Atlante Infra Portugal, SA"},
    {"id": "AUCH", "code": "AUC", "name": "Auchan", "also": ["Auchan Retail Portugal"], "legal": "Auchan Retail Portugal, S.A."},
    {"id": "BBGE", "code": "BBG", "name": "Morenergy", "also": ["BBG Energia"]},
    {"id": "BELM", "code": "BEL", "name": "Blk Mobility", "also": ["Bel Mobility"], "legal": "Blk Mobility, Lda"},
    {"id": "BINT", "code": "INT", "name": "Bluint", "also": ["Bluint - Engenharia e Tecnologias Integradas"], "legal": "Bluint - Engenharia e Tecnologias Integradas, Unipessoal Lda."},
    {"id": "BLUE", "code": "BLU", "name": "Bluecharge", "legal": "Blue Charge, Lda."},
    {"id": "BRIG", "code": "BRI", "name": "Brightcity", "legal": "Brightcity S.A."},
    {"id": "CAPW", "code": "CAP", "name": "Capwatt Services", "also": ["CapWatt"], "legal": "Capwatt Services, S.A."},
    {"id": "CARG", "code": "CGG", "name": "Cargga Inteligente", "legal": "Cargga Inteligente, Lda."},
    {"id": "CEPS", "code": "CPS", "name": "Moeve", "also": ["Cepsa", "Cepsa Portuguesa Petroleos"], "legal": "Moeve Comercial Portuguesa, Unipessoal, Lda."},
    {"id": "CEVE", "code": "CEV", "name": "CEVE", "also": ["CEVE - Cooperativa Eléctrica do Vale D’Este C.R.L.", "Cooperativa Elétrica de Vale d´Este"], "legal": "Cooperativa Elétrica do Vale d´Este, CRL"},
    {"id": "CIRC", "code": "CIR", "name": "Circuitos Energy Solutions", "also": ["Circuitos de Inovação"], "legal": "Circuitos Energy Solutions, Lda"},
    {"id": "CMEL", "code": "CME", "name": "CME", "legal": "CME – Construção e Manutenção Eletromecânica S.A."},
    {"id": "CONM", "code": "CON", "name": "ConectaMais", "legal": "ConectaMais, Lda."},
    {"id": "CONT", "code": "CNT", "name": "Continente", "also": ["Modelo Continente Hipermercados"], "legal": "Modelo Continente Hipermercados, S.A."},
    {"id": "CSCP", "code": "CSC", "name": "Cascais Próxima", "legal": "Cascais Próxima – Gestão de Mobilidade, Espaços Urbanos e Energias, E.M.- S.A."},
    {"id": "DTEI", "code": "DTE", "name": "DTE", "also": ["DTE Instalações Especiais"], "legal": "DTE, Instalações Especiais, S.A"},
    {"id": "ECOI", "code": "ECI", "name": "Ecoinside", "also": ["Ecoinside - Soluções em Ecoeficiência e Sustentabilidade"], "legal": "Ecoinside - Soluções Em Ecoeficiência e Sustentabilidade, Lda"},
    {"id": "EDPC", "code": "EDP", "name": "EDP Comercial", "also": ["EDP"], "legal": "EDP Comercial – Comercialização de Energia, S.A."},
    {"id": "EMAC", "code": "EMA", "name": "EMACOM", "also": ["EMACOM - Telecomunicações da Madeira"]},
    {"id": "EMEL", "code": "EML", "name": "EMEL", "also": ["EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M."], "legal": "EMEL - Empresa Pública Municipal de Estacionamento de Lisboa , EM"},
    {"id": "EMOB", "code": "EMT", "name": "Emobtec", "also": ["Emobtec - Tec. Mobilidade Elétrica", "Emobtec - Tecnologia para a mobilidade eléctrica"], "legal": "Emobtec – Tecnologias para a Mobilidade Elétrica, Lda."},
    {"id": "ENBL", "code": "ENB", "name": "Enable Mobility Solutions", "legal": "ENABLE - Mobility Solutions, SA"},
    {"id": "EPKS", "code": "EPK", "name": "Telpark"},
    {"id": "EPOC", "code": "EPO", "name": "EPOCH", "legal": "Epoch Solutions, Lda."},
    {"id": "EVAE", "code": "EVA", "name": "EVAZ Energy", "legal": "EVAZ Energy, Lda"},
    {"id": "EVCE", "code": "EVC", "name": "EVCE Power / Mobismart", "also": ["EVCE"], "legal": "EVCE Power, Lda."},
    {"id": "EVGR", "code": "EGR", "name": "Green Evolut", "legal": "Green Evolut, Lda."},
    {"id": "EVIO", "code": "EVI", "name": "EVIO", "also": ["EVIO - Electrical Mobility"], "legal": "Evio – Electrical Mobility Lda."},
    {"id": "EVPW", "code": "EVP", "name": "EVpower", "also": ["EVpower, Charging Solutions"], "legal": "EVPower – Charging Solutions, Lda."},
    {"id": "EZC3", "code": "EZC", "name": "EZ-Charg3", "legal": "EZ-CHARG3, Lda"},
    {"id": "EZUR", "code": "EZU", "name": "Ezu Energia", "legal": "EZU Energia, Lda."},
    {"id": "FACT", "code": "FAC", "name": "FactorENERGIA", "legal": "Fator Energia Tecnologias de Energia e Ambiente Unipessoal, Lda."},
    {"id": "FCTO", "code": "FCT", "name": "Iberdrola | bp pulse", "also": ["Fast Charging Together", "Charging Together"], "legal": "Charging Together, Unipessoal Lda."},
    {"id": "FRIO", "code": "FRI", "name": "Distrifrio Supermercados", "legal": "Distrifrio Supermercados, Lda."},
    {"id": "FRTR", "code": "FRR", "name": "Frontrow", "legal": "Frontrow, Lda."},
    {"id": "GASF", "code": "GSF", "name": "Gasfomento", "also": ["Gasfomento - Sistemas e Instalações de Gás"], "legal": "Gasfomento - Sistemas e Instalações de Gás S.A."},
    {"id": "GENJ", "code": "GEN", "name": "Generation Journey", "legal": "Generation Journey, Lda"},
    {"id": "GLPG", "code": "GLG", "name": "Galpgeste", "also": ["Galp Gest"], "legal": "Galpgeste- Gestão de Áreas de Serviço Lda"},
    {"id": "GLPP", "code": "GLP", "name": "Galp Power", "also": ["Galp Power OPC", "Galp Electric"]},
    {"id": "GOLD", "code": "GLD", "name": "Goldenergy", "legal": "Gold Energy – Comercializadora de Energia, S.A."},
    {"id": "GRCA", "code": "GRC", "name": "GRCAPP", "legal": "GRCAPP Unipessoal, Lda."},
    {"id": "GREE", "code": "GRN", "name": "Green Charge", "also": ["Green Charge - Mobilidade Elétrica"], "legal": "Green Charge- Mobilidade Elétrica, Lda."},
    {"id": "HELX", "code": "HLX", "name": "Helexia II", "also": ["Helexia II Energy Services"], "legal": "Helexia II Energy Services, Lda."},
    {"id": "HEXA", "code": "HEX", "name": "Hexagonal Ocean", "legal": "Hexagonal Ocean, Lda"},
    {"id": "HIGH", "code": "HGP", "name": "High Green Power", "legal": "High Green Power, Unipessoal, Lda."},
    {"id": "HORZ", "code": "HRZ", "name": "Powerdot", "also": ["Horizon Distance"], "legal": "Powerdot S.A."},
    {"id": "IBRD", "code": "IBD", "name": "Iberdrola", "also": ["Iberdrola Clientes Portugal"], "legal": "Iberdrola Clientes Portugal, Unipessoal Lda."},
    {"id": "IHOM", "code": "IHM", "name": "iHome", "legal": "iHome, Lda."},
    {"id": "IMAG", "code": "IMG", "name": "Image4all", "also": ["Image4all - Eficiência Energética, Comunicação e Imagem"], "legal": "Image 4 all – Eficiência Energética, Comunicação e Imagem, Lda."},
    {"id": "INVP", "code": "IVP", "name": "Intervilapraia", "legal": "Intervilapraia – Supermercados Lda."},
    {"id": "IONY", "code": "IOY", "name": "IONITY", "also": ["IONITY GmbH"], "legal": "Ionity GmbH – Sucursal em Portugal"},
    {"id": "KLCS", "code": "KLS", "name": "KLC", "also": ["KLC Serviços", "Kilometer Low Cost II Serviços"], "legal": "Kilometer Low Cost II Serviços, S.A."},
    {"id": "KPMS", "code": "KPM", "name": "KPM", "also": ["KPM Serviços de Engenheria, Unip"], "legal": "KPM Serviços de Engenharia, Unipessoal Lda."},
    {"id": "LOGI", "code": "LOG", "name": "uCharge", "also": ["Logical Gravity"], "legal": "Logical Gravity, Lda."},
    {"id": "LOUL", "code": "LCG", "name": "Loulé Concelho Global", "legal": "Loulé Concelho Global E.M., Unipessoal S.A."},
    {"id": "LUSI", "code": "LUZ", "name": "Lusiadaenergia", "also": ["Luzigás"], "legal": "LusiadaEnergia S.A."},
    {"id": "MEOE", "code": "MEO", "name": "MEO", "also": ["MEO Energia", "MEO Energia - Comercialização de Energia"], "legal": "Meo Energia – Comercialização de Energia, S.A."},
    {"id": "MLTR", "code": "MLT", "name": "Galp | Mobiletric", "also": ["Mobiletric"]},
    {"id": "MOBA", "code": "MOA", "name": "MOBI A", "also": ["Mobel", "MOBI A - Mobilidade e Ambiente"], "legal": "Mobi A - Mobilidade e Ambiente, Lda"},
    {"id": "MOBI", "code": "MOB", "name": "MOBI.E", "also": ["DPC"]},
    {"id": "MOON", "code": "MOO", "name": "MOON", "also": ["MoonPowerPortugal", "MOO", "Siva - Sociedade de Importação de Veículos Automóveis", "Siva - Sociedade de Importação de Veículos Automóveis / (sub-CEME da Iberdola)"], "legal": "Siva - Sociedade De Importação De Veículos Automóveis, S.A."},
    {"id": "MOTA", "code": "MOT", "name": "Mota-Engil Renewing", "also": ["Mota Engil II"], "legal": "Mota–Engil Renewing, S.A.", "group": "REMO / Mota-Engil"},
    {"id": "NEUR", "code": "NEU", "name": "Neureifen", "also": ["Neureifen - Electric Mobility"], "legal": "Neureifen - Electric Mobility, Lda"},
    {"id": "NRGS", "code": "NRG", "name": "Original Sunenergy", "also": ["NRG", "NRG - Sistemas de Energia Renováveis"], "legal": "Original Sunenergy, Lda."},
    {"id": "PACO", "code": "PAC", "name": "PACORP", "legal": "Pacorp, Lda"},
    {"id": "PARI", "code": "PAR", "name": "Parinox Energia", "legal": "Parinox Energia, Lda"},
    {"id": "PLUG", "code": "PLG", "name": "e-Plug", "also": ["Plug"], "legal": "E-Plug, Lda."},
    {"id": "PQTJ", "code": "PQT", "name": "Parques Tejo", "legal": "Parques Tejo, E. M."},
    {"id": "PRIO", "code": "PRI", "name": "Prio.E", "also": ["Prio.E Mobility Solutions"], "legal": "Prio-E - Mobility Solutions, Lda."},
    {"id": "PROP", "code": "PRP", "name": "Propel", "also": ["Propel - Produtos de Petróleo"], "legal": "Propel-Produtos de Petróleo, Lda."},
    {"id": "PTER", "code": "PTE", "name": "Petrotermica Energia", "legal": "Petrotérmica Energia, S.A."},
    {"id": "REMO", "code": "REM", "name": "REMO", "also": ["Mota-Engil Remo Charging"], "legal": "Mota-Engil Remo Charging, SA.", "group": "REMO / Mota-Engil"},
    {"id": "REPS", "code": "REP", "name": "Repsol", "also": ["Repsol Portuguesa", "Repso1 Portuguesa"], "legal": "Repsol Portuguesa S.A."},
    {"id": "SARE", "code": "SAR", "name": "Superareosa", "also": ["Superareosa Supermercados"], "legal": "Superareosa - Supermercados, Lda."},
    {"id": "SCRZ", "code": "SCR", "name": "Município de Santa Cruz"},
    {"id": "SDBR", "code": "SDB", "name": "SodiBraga", "also": ["SodiBraga - Supermercados"], "legal": "Sodibraga - Supermercados, Lda."},
    {"id": "SEGM", "code": "SEG", "name": "Segma", "also": ["SEGMA - Serviços de Engenharia Gestão e Manutenção"], "legal": "Segma – Serviços de Engenharia, Gestão e Manutenção, Lda."},
    {"id": "SFAF", "code": "SFF", "name": "Superfafe", "also": ["Superfafe - Supermercados"], "legal": "Superfafe – Supermercados, Lda."},
    {"id": "SGMR", "code": "SGM", "name": "Superguimarães", "also": ["Superguimarães - Supermercados"], "legal": "Superguimarães – Supermercados, Lda."},
    {"id": "SILV", "code": "SLV", "name": "Silver Ridge", "also": ["SR Energy", "Silver Ridge - Asset Management"], "legal": "Silver Ridge - Asset Management, Lda"},
    {"id": "SOLX", "code": "SLX", "name": "SOLX", "legal": "Solx, Lda"},
    {"id": "TRUE", "code": "TRK", "name": "WOWPLUG", "also": ["True Kare"], "legal": "WowPlug, Lda."},
    {"id": "TSLA", "code": "TSL", "name": "Tesla", "legal": "Tesla Portugal, Sociedade Unipessoal Lda."},
    {"id": "VEIM", "code": "VEI", "name": "Veimonte", "legal": "Veimonte, Lda."},
    {"id": "VIAV", "code": "VIA", "name": "Via Verde", "also": ["VVTE", "Via Verde Transição Energética"], "legal": "Via Verde Transição Energética, S.A."},
    {"id": "VISA", "code": "VIS", "name": "Visacasa", "also": ["Visacasa - Serviços de Assistência e Manutenção Global"], "legal": "Visacasa - Serviços Assistência e Manutenção Global, S.A."},
    {"id": "WENE", "code": "WEN", "name": "Wenea Services", "also": ["Wenea Services Spain S.L."], "legal": "Wenea Services Spain S.L."},
    {"id": "ZUND", "code": "ZUN", "name": "Zunder", "group": "Zunder"},
    {"id": "ZUNP", "code": "ZUP", "name": "Zunder Portugal", "also": ["Grupo Easycharger, SL"], "legal": "Zunder Portugal, Unipessoal LDA.", "group": "Zunder"}
  ];
  // </operators>

  // scripts/operator_table.py norm() does the same (tests/test_operator_table.py compares them).
  function norm(n) {
    return String(n == null ? '' : n).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
      .replace(/[^a-z0-9]+/g, ' ').replace(/\b(lda|s a|sa|ltd|unipessoal|sociedade)\b/g, ' ').replace(/ /g, '');  // "HighGreenPower" = "High Green Power"
  }
  var byName = new Map(), byCode = new Map(), names = new Map(), codes = new Map();
  function groupKey(r) { return norm(r.group || r.name); }
  TABLE.forEach(function (r) {
    [r.name].concat(r.also || [], r.legal && !byName.has(norm(r.legal)) ? r.legal : []).forEach(function (n) { byName.set(norm(n), r); });
    byCode.set(r.code, r);
    var k = groupKey(r);
    names.set(k, [names.get(k), r.group, r.name].concat(r.also || []).filter(Boolean).join(' '));
    codes.set(k, [codes.get(k), r.id, r.code, r.legal].filter(Boolean).join(' '));
  });
  // The name first; one that is not in the table goes by the site's NAP id (`oop`), so an
  // operator that changes its spelling keeps its row. Only an id with operator and
  // municipality (VIA-OER-00285, VIA-MOBI-CSC-00188) gives a code: in CNT-00012 the CNT may
  // be Continente or Cantanhede, so a new name there stays apart and is reported.
  function find(name, oop) {
    if (!name) return null;
    return byName.get(norm(name)) || byCode.get((/^([A-Z]{3})-(?:MOBI-)?[A-Z]{3}-\d/.exec(oop || '') || [])[1]) || null;
  }
  globalThis.NAP_OPS = {
    table: TABLE, norm: norm, find: find,
    // The operator's name on the site; a name that is not in the table stays as it is.
    name: function (n, oop) { var r = find(n, oop); return r ? r.name : n; },
    // The filter entry: its key, its label (null = not in the table), its names, and its
    // codes and legal names (apart: a code like CSC is also a municipality's).
    group: function (n, oop) {
      var r = find(n, oop), k = r ? groupKey(r) : norm(n);
      return { key: k, label: r ? r.group || r.name : null, names: names.get(k) || '', codes: codes.get(k) || '' };
    }
  };
})();
