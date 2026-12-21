// "Procurar posto": search, filters, list of sites with one mark per socket,
// and a canvas map of the same result set. The list is the accessible view;
// the map never holds information about the sites that the list lacks (the
// "Rede elétrica" overlay is about the grid, not the sites).
'use strict';
(function () {
  var N = window.NAP, el = N.el, t = N.t;
  // Alexandre Moleiro's list of charger models (scripts/charger_models.py): the credit links it.
  var MODELS_DOC = 'https://docs.google.com/document/d/1SyhISXEaZiAPYuRLQ9dA2OtFrwysFm01Yei11qTLQLw';
  N.addStrings({
    findH1: 'Onde carregar, e se está livre agora',
    findLead: 'Todos os postos públicos de Portugal, com o estado que o operador declara, a potência, as tomadas e como se paga.',
    qLabel: 'Localidade, operador, nome ou código do posto', qPh: 'Localidade, operador ou código', near: 'Perto de mim',
    quick: 'Filtros rápidos', fFree: 'Livre agora', fFast: '50 kW+', fUltra: '150 kW+',
    fMcs: 'MCS (pesados)', fMcsTitle: 'Megawatt Charging System: a ficha dos veículos pesados elétricos (camiões e autocarros), até 3,75 MW. Mostra também os locais ainda em construção.',
    fCard: 'Cartão bancário', more: 'Mais filtros', conn: 'Tomada', op: 'Operador', region: 'Região', dcv: 'Tensão DC', any: 'Qualquer', opSearch: 'Procurar operador…', opNone: 'Nenhum operador encontrado.', selN: '{n} selecionados', active1: '1 ativo', activeN: '{n} ativos',
    dcv800: 'Para carros 800 V (mais de 500 V)', dcv400: 'Para carros 400 V (até 500 V)', dcvUnk: 'Tensão não declarada',
    dcvHelp: 'Tensão máxima dos conectores DC do posto (a do OpenStreetMap quando corrige a declarada no NAP). Acima de 500 V é onde um carro de 800 V carrega à potência máxima; um carro de 400 V carrega em qualquer um.',
    loadRetryMsg: 'Não foi possível carregar os dados. Verifica a ligação e tenta de novo.', retry: 'Tentar de novo',
    reset: 'Limpar filtros', resetN: 'Limpar ({n})', filters: 'Filtros', close: 'Fechar', fApply0: 'Ver resultados', fApply: 'Ver {n}', fApplyNone: 'Sem resultados', useArea: 'Pesquisar nesta área',
    mapSheetAria: 'Resumo do posto selecionado', seeDetail: 'Ver detalhes', closeSheet: 'Fechar resumo',
    techMeta: 'Ficha técnica e notas', view: 'Vista', vList: 'Lista', vMap: 'Mapa', showMore: 'Mostrar mais', mapH: 'Mapa dos postos', resultsH: 'Resultados', mToList: 'Ver em lista', startMap: 'Ver no mapa', startCode: 'Procurar por código', startAll: 'Ver a lista completa',
    zIn: 'Aproximar', zOut: 'Afastar', mDetail: 'Mapa detalhado', mWide: 'Expandir mapa', mLoading: 'A carregar o mapa detalhado…', mFail: 'Não foi possível abrir o mapa detalhado. Fica o mapa simples.',
    mGrid: 'Rede elétrica', grNone: 'A camada da rede elétrica ainda não está disponível. Fica o mapa detalhado.',
    grNote: 'Rede elétrica do OpenStreetMap, por tensão: está incompleta, sobretudo na média e na baixa tensão. Toca numa subestação ou numa linha para ver o que o OpenStreetMap sabe dela. Tracejado: cabo subterrâneo.',
    grLow: 'BT ou sem tensão', grLine: 'Linha elétrica', grCable: 'Cabo subterrâneo', grSub: 'Subestação', grPlant: 'Central elétrica',
    grSub_transmission: 'Subestação da rede de transporte', grSub_distribution: 'Subestação AT/MT', grSub_minor_distribution: 'Posto de transformação (MT/BT)',
    grSub_switching: 'Posto de seccionamento', grSub_traction: 'Subestação de tração', grSub_industrial: 'Subestação industrial', grSub_generation: 'Subestação de produção',
    grV: 'Tensão', grOp: 'Operador', grRef: 'Código', grRating: 'Potência instalada', grLoad: 'Ponta nos últimos 12 meses', grCons: 'Clientes', grCirc: 'Circuitos', grSrc: 'Fonte',
    grSrc_solar: 'solar', grSrc_hydro: 'hídrica', grSrc_wind: 'eólica', grSrc_biomass: 'biomassa', grSrc_biogas: 'biogás', grSrc_gas: 'gás', grSrc_waste: 'resíduos', grSrc_battery: 'baterias',
    grOsm: 'Ver no OpenStreetMap', inView: ' na vista do mapa', allRes: 'Mostrar todos os resultados',
    mapDesc: 'O mapa mostra os mesmos postos da lista. Toca num ponto para o abrir na lista; a lista tem toda a informação. Com «Juntar por local», cada local é um círculo com o número de tomadas e o estado delas à volta; aproxima para ver os postos.',
    count1: '{n} local', countN: '{n} locais', countNear: ', livres e mais perto primeiro', none: 'Nenhum posto com estes filtros. Tira um filtro ou procura outra localidade.',
    upTo: 'até', sockets: 'tomadas', freeOf: '{a} de {n} livres', km: 'a {d} km',
    geoAsk: 'A pedir a tua localização…', geoFail: 'Não foi possível obter a localização. Procura pela localidade.',
    geoNote: 'A localização fica só no teu dispositivo: não é enviada para lado nenhum.',
    dSockets: 'Tomadas', cId: 'Tomada', cPlug: 'Ficha', cKw: 'kW', cState: 'Estado', cKwh: '€/kWh', cMin: '€/min', cFlat: '€/carga', cAdhoc: 'Sem contrato',
    adhocNote: 'Sem contrato (ad hoc): o que pagas no posto sem cartão de um comercializador. Já inclui a energia. Sem IVA.',
    directNote: 'Fora da MOBI.E: o preço por kWh já inclui a energia e paga-se ao operador. Sem IVA.',
    napFeeNote: 'Preço segundo o NAP: a MOBI.E não publica tarifa para {ids}. O valor é o que o operador declara no NAP, sem IVA. Pode ser só a taxa do operador ou já o preço sem contrato, com energia: o NAP não diz qual.',
    feeNote: 'Taxa do operador (OPC), sem IVA. A energia é faturada à parte pelo teu comercializador (CEME).',
    tierFrom: 'após {m} min', tierTo: 'até {m} min', napKw: 'NAP: {kw}',
    kwOsmNote: 'Onde aparece "NAP: …", a potência mostrada é a do OpenStreetMap (lida no posto pela comunidade), que costuma estar mais certa do que a declarada pelo operador no NAP.',
    issue_tensao_placeholder: 'Tensão declarada no NAP é um valor de reserva (750 ou 600 V), não a real: {ids}.',
    issue_trifasico_sem_3p: 'Declarada trifásica no NAP com tensão e potência de monofásica: {ids}.',
    issue_tensao_em_falta: 'Tomada DC sem tensão declarada no NAP, por isso não se sabe se um carro de 800 V carrega aqui à potência máxima: {ids}.',
    issue_tensao_impossivel: 'Tensão declarada no NAP acima de 1500 V, o que nenhum carregador tem (provável erro de unidade): {ids}.',
    dOp: 'Operador', dCode: 'Código', dPay: 'Pagamento',
    dPayNone: 'sem informação da comunidade', dOsm: 'No OpenStreetMap', dHw: 'Carregador', dHws: 'Carregadores',
    dShared: 'Potência partilhada', sharedTxt: 'até {kw} kW no total por carregador: com outro carro ligado, cada um recebe menos (OpenStreetMap)',
    dOld: 'Código antigo', dWc: 'Cadeira de rodas', wc_yes: 'acessível', wc_limited: 'acesso limitado', wc_no: 'não acessível', dFixme: 'Por confirmar no OpenStreetMap', fixmeTell: '(confirmaste? diz no grupo do Telegram)',
    fWc: 'Cadeira de rodas', fWcTitle: 'Só os postos que o operador ou a comunidade confirmaram. A maioria não tem esta informação, o que não quer dizer que não seja acessível.', wcNote: 'Cadeira de rodas: o filtro só mostra postos confirmados. Sem informação não quer dizer inacessível.', dAccess: 'Acesso', dFee: 'Estacionamento pago',
    dLoc: 'Localização', locWarn: 'O NAP e o OpenStreetMap discordam na localização (a {d} km). Mostramos a do OpenStreetMap.',
    dDoubt: 'Dúvida da comunidade', directions: 'Como chegar', share: 'Partilhar', shareCopied: 'Link copiado', shareFail: 'Copia este link:', seeOsm: 'Ver no OpenStreetMap', costShort: 'Preço no ohmigo', usoTitle: 'Uso ao longo do tempo', cost: 'Quanto custa carregar aqui (ohmigo)',
    loadingSockets: 'A carregar as tomadas…',
    dModel: 'Modelo do carregador', dModels: 'Modelos dos carregadores',
    mAlone: 'Um carro sozinho: até {a}', mShared: 'com {n} carros ligados: até {a} cada',
    m400: '{kw} kW a 400 V', m800: '{kw} kW a 800 V', mTotal: '{kw} kW no total', mAc: 'mais uma tomada AC de {kw} kW', mAcOnly: '{n} × {kw} kW AC',
    m500: 'Só chega a {v} V: um carro de 800 V carrega devagar, ou precisa de converter a tensão (boost).',
    mExcl: 'só para clientes da rede', mBattery: 'com bateria de {kwh} kWh',
    mVariants: 'Conforme a versão instalada, que não sabemos qual é.',
    mSrc: 'O que cada carro recebe, segundo a lista de modelos de {who}; o modelo é o que a comunidade mapeou no OpenStreetMap. Valores do fabricante: o operador pode limitar a potência.', mSrcLink: 'Ver a lista',
    phSite: 'Foto do posto', phLoc: 'Foto do local', phLocOf: 'Foto do local {n}', phModel: 'Foto de um {m}, não deste posto', phBy: '{who}, {lic}', phTaken: 'tirada em {d}',
    phLink: 'Ver foto no {src}', phAdd: 'Tens uma foto deste posto? Envia-a no olh\'o\'posto',
    phMap: 'Ver a foto no mapa do Panoramax', phOop: 'Fotos e links permanentes deste posto no olh\'o\'posto',
    cmTitle: 'Comentários', cmNone: 'Ainda não há comentários.', cmWrite: 'Comentar no olh\'o\'posto',
    cmAll: 'Ver os {n} comentários e comentar no olh\'o\'posto', cmSrc: 'Comentários de quem usa o posto, escritos e moderados no olh\'o\'posto.',
    fbTitle: 'Avaliações e relatos', fbNone: 'Ainda não há avaliações nem relatos recentes.',
    fbStars: '{v} ★ / 5 ({n})', fbCheckins: '{pct}% sem problemas ({ok} bem, {issue} com problemas nos últimos {d} dias)',
    fbTags: 'Problemas mais reportados:', fbBtnOk: 'Carreguei bem', fbBtnIssue: 'Reportar problema', fbBtnRate: 'Avaliar no olh\'o\'posto',
    fbSrc: 'Avaliações e relatos da comunidade no olh\'o\'posto (com conta OpenStreetMap).',
    fbTag_rfid_failed: 'Cartão CEME / RFID falhou', fbTag_app_failed: 'App remota falhou',
    fbTag_adhoc_failed: 'Pagamento QR / Web falhou', fbTag_contactless_failed: 'Cartão bancário falhou',
    fbTag_unresponsive: 'Posto não responde', fbTag_low_power: 'Potência abaixo do anunciado',
    fbTag_power_sharing: 'Menos potência com outro carro', fbTag_session_cutoff: 'Corte inesperado',
    fbTag_hardware_damaged: 'Conector ou ecrã danificado', fbTag_bay_blocked: 'Lugar bloqueado / acesso difícil',
    fbTag_poor_amenities: 'Poucas ou más comodidades', fbTag_no_shelter: 'Sem cobertura',
    fbTag_poor_lighting: 'Má iluminação à noite',
    phLocOop: 'Fotos e link permanente deste local no olh\'o\'posto', phLocAdd: 'Tens uma foto deste local (a entrada, a vista geral)? Envia-a no olh\'o\'posto',
    dUg: 'Parque subterrâneo', ugTxt: 'Pode não haver rede móvel lá dentro: abre a app ou tem o cartão à mão antes de entrares.',
    ugOsm: '(OpenStreetMap)', ugNap: '(descrição do operador no NAP)',
    dChk: 'Verificado no local', chkTxt: 'pela comunidade do OpenStreetMap em {d}',
    dNb: 'Perto (até 150 m)', nb_cafe: 'café', nb_restaurant: 'restaurante', nb_fast_food: 'comida rápida', nb_toilets: 'casa de banho', nb_shop: 'loja', nb_fuel: 'bomba de combustível',
    nbMore: '{n} × {k}',
    dDown: 'Avarias', downTxt: 'avariado {p} % do tempo nos últimos {n} dias', downNone: 'sem avarias declaradas nos últimos {n} dias',
    cUnit: 'Carregador', unitShared: 'a partilhar com {ids}', unitSharedKw: 'a partilhar com {ids}: até ~{kw} kW cada',
    unitTip: 'Tomadas com a mesma letra estão no mesmo carregador (OpenStreetMap): com dois carros, a potência divide-se.',
    unitPick: 'Para mais potência, escolhe {ids}: o carregador não tem ninguém a carregar.',
    life: 'Estado do posto', lifeOp: 'Em funcionamento', lifeConstruction: 'Em construção', lifePlanned: 'Planeado', lifeDisused: 'Desativado',
    lifeHelp: 'Por omissão só aparecem postos em funcionamento. Os postos em construção ou planeados vêm do OpenStreetMap: ainda não estão no NAP, por isso não têm estado, tomadas nem preços. Um posto que o NAP publica mas que o OpenStreetMap dá como desativado ou em construção conta como tal, a não ser que o operador o dê agora como disponível ou a carregar.',
    olcNote: 'No OpenStreetMap este posto está marcado como {s}. O NAP ainda o publica: as tomadas e os preços abaixo são os que o operador declara.',
    olcLive: 'No OpenStreetMap este posto está marcado como {s}, mas o operador dá-o agora como disponível ou a carregar: o OpenStreetMap está desatualizado.',
    lcNote: 'Este posto ainda não está no NAP: o OpenStreetMap indica-o como {s}. Não há estado das tomadas nem preços, e a localização e a potência são as que a comunidade mapeou.',
    lcName: 'Posto {s}',
    postoMiss: 'Não encontrámos o posto {c}. Se entrou no NAP há pouco, aparece aqui na próxima atualização dos dados.',
    postoNew: 'O posto {c} entrou no NAP nas últimas 24 horas e ainda não está nesta pesquisa: aparece aqui na próxima atualização dos dados.',
    fGroup: 'Juntar por local', fGroupTitle: 'Os postos no mesmo sítio (um centro comercial, uma área de serviço, uma estação de carregamento) aparecem num só cartão.',
    locSa: 'Estação de carregamento', locShow: 'Ver os {n} postos', locHide: 'Esconder os postos',
    locStalls: 'mais {n} lugares de carregamento que o NAP não publica (OpenStreetMap)', locLevel: 'piso {l}',
    loOps: 'Operadores no local', loOp: 'Operador', loSites: 'Postos', loFree: 'Livres', loKw: 'Até (kW)', loFee: 'Taxa do operador', loHour: '1 h a carregar',
    loDirect: 'preço único, fora da MOBI.E (ver o posto)', loNapfee: 'sem tarifa na MOBI.E (ver o posto)', loFees: '{n} taxas diferentes',
    loHourNote: '«1 h a carregar» é só a taxa do operador, sem IVA, por uma hora ligado à potência da tomada, até {ac} kW em AC e {dc} kW em DC (é o carro que limita). A energia paga-se à parte ao teu comercializador (CEME). Com taxas ou potências diferentes entre tomadas, vai da mais barata à mais cara.',
    loNear: 'Perto daqui', loNearLoc: '{n}: {k} postos, a {m} m', loNearSite: '{n}, a {m} m', loSee: 'Ver no OpenStreetMap',
    mHere: 'Neste local:', mN: '{n} postos', mAll: 'Ver o local todo', mFree: '{a}/{n} livres', mMore: 'e mais {n}'
  }, {
    findH1: 'Where to charge, and whether it is free now',
    findLead: 'Every public charger in Portugal, with the status the operator declares, power, plugs and how to pay.',
    qLabel: 'Town, operator, name or charger code', qPh: 'Town, operator or code', near: 'Near me',
    quick: 'Quick filters', fFree: 'Free now', fFast: '50 kW+', fUltra: '150 kW+',
    fMcs: 'MCS (heavy vehicles)', fMcsTitle: 'Megawatt Charging System: the plug for heavy electric vehicles (trucks and buses), up to 3.75 MW. Also shows sites still under construction.',
    fCard: 'Bank card', more: 'More filters', conn: 'Plug', op: 'Operator', region: 'Region', dcv: 'DC voltage', any: 'Any', opSearch: 'Search operators…', opNone: 'No operator found.', selN: '{n} selected', active1: '1 active', activeN: '{n} active',
    dcv800: 'For 800 V cars (over 500 V)', dcv400: 'For 400 V cars (up to 500 V)', dcvUnk: 'Voltage not declared',
    dcvHelp: 'Maximum voltage of the site’s DC connectors (OpenStreetMap’s where it corrects the one declared on the NAP). Over 500 V is where an 800 V car charges at full power; a 400 V car charges on either.',
    loadRetryMsg: 'Could not load the data. Check your connection and try again.', retry: 'Try again',
    reset: 'Clear filters', resetN: 'Clear ({n})', filters: 'Filters', close: 'Close', fApply0: 'Show results', fApply: 'Show {n}', fApplyNone: 'No results', useArea: 'Search this area',
    mapSheetAria: 'Selected charger summary', seeDetail: 'View detail', closeSheet: 'Close summary',
    techMeta: 'Technical details and notes', view: 'View', vList: 'List', vMap: 'Map', showMore: 'Show more', mapH: 'Charger map', resultsH: 'Results', mToList: 'View as list', startMap: 'View the map', startCode: 'Search by code', startAll: 'See the full list',
    zIn: 'Zoom in', zOut: 'Zoom out', mDetail: 'Detailed map', mWide: 'Expand map', mLoading: 'Loading the detailed map…', mFail: 'Could not open the detailed map. The simple map stays.',
    mGrid: 'Power grid', grNone: 'The power grid layer is not available yet. The detailed map stays.',
    grNote: 'OpenStreetMap’s power grid, by voltage: it is incomplete, above all at medium and low voltage. Tap a substation or a line to see what OpenStreetMap knows about it. Dashed: underground cable.',
    grLow: 'LV or unknown', grLine: 'Power line', grCable: 'Underground cable', grSub: 'Substation', grPlant: 'Power plant',
    grSub_transmission: 'Transmission substation', grSub_distribution: 'HV/MV substation', grSub_minor_distribution: 'Secondary substation (MV/LV)',
    grSub_switching: 'Switching station', grSub_traction: 'Traction substation', grSub_industrial: 'Industrial substation', grSub_generation: 'Generation substation',
    grV: 'Voltage', grOp: 'Operator', grRef: 'Code', grRating: 'Installed rating', grLoad: 'Peak use, last 12 months', grCons: 'Customers', grCirc: 'Circuits', grSrc: 'Source',
    grSrc_solar: 'solar', grSrc_hydro: 'hydro', grSrc_wind: 'wind', grSrc_biomass: 'biomass', grSrc_biogas: 'biogas', grSrc_gas: 'gas', grSrc_waste: 'waste', grSrc_battery: 'battery',
    grOsm: 'View on OpenStreetMap', inView: ' in the map view', allRes: 'Show all results',
    mapDesc: 'The map shows the same chargers as the list. Tap a dot to open it in the list; the list has all the information. With "Group by location", each location is a circle with its number of sockets and their status around it; zoom in to see the chargers.',
    count1: '{n} site', countN: '{n} sites', countNear: ', free and nearest first', none: 'No chargers match these filters. Remove one or search another town.',
    upTo: 'up to', sockets: 'sockets', freeOf: '{a} of {n} free', km: '{d} km away',
    geoAsk: 'Asking for your location…', geoFail: 'Could not get your location. Search by town instead.',
    geoNote: 'Your location stays on your device: it is not sent anywhere.',
    dSockets: 'Sockets', cId: 'Socket', cPlug: 'Plug', cKw: 'kW', cState: 'Status', cKwh: '€/kWh', cMin: '€/min', cFlat: '€/session', cAdhoc: 'No contract',
    adhocNote: 'No contract (ad hoc): what you pay at the charger without a supplier card. Energy is already included. Excluding VAT.',
    directNote: 'Outside MOBI.E: the price per kWh already includes energy and is paid to the operator. Excluding VAT.',
    napFeeNote: 'Price according to the NAP: MOBI.E publishes no tariff for {ids}. The value is what the operator declares in the NAP, excluding VAT. It may be the operator fee only or already the no-contract price, with energy: the NAP does not say which.',
    feeNote: 'Operator (CPO) fee, excluding VAT. Energy is billed separately by your supplier (CEME).',
    tierFrom: 'after {m} min', tierTo: 'up to {m} min', napKw: 'NAP: {kw}',
    kwOsmNote: 'Where "NAP: …" appears, the power shown is OpenStreetMap\'s (read off the charger by the community), which is usually more accurate than what the operator declares on the NAP.',
    issue_tensao_placeholder: 'The voltage declared on the NAP is a placeholder (750 or 600 V), not the real one: {ids}.',
    issue_trifasico_sem_3p: 'Declared three-phase on the NAP with single-phase voltage and power: {ids}.',
    issue_tensao_em_falta: 'DC socket with no voltage declared on the NAP, so there is no telling whether an 800 V car charges here at full power: {ids}.',
    issue_tensao_impossivel: 'The voltage declared on the NAP is above 1500 V, which no charger has (likely a unit error): {ids}.',
    dOp: 'Operator', dCode: 'Code', dPay: 'Payment',
    dPayNone: 'no community information', dOsm: 'On OpenStreetMap', dHw: 'Charger', dHws: 'Chargers',
    dShared: 'Shared power', sharedTxt: 'up to {kw} kW in total per charger: with another car plugged in, each gets less (OpenStreetMap)',
    dOld: 'Old code', dWc: 'Wheelchair', wc_yes: 'accessible', wc_limited: 'limited access', wc_no: 'not accessible', dFixme: 'To be confirmed on OpenStreetMap', fixmeTell: '(checked it? tell the Telegram group)',
    fWc: 'Wheelchair', fWcTitle: 'Only the chargers the operator or the community confirmed. Most have no information, which does not mean they are not accessible.', wcNote: 'Wheelchair: the filter shows only confirmed chargers. No information does not mean not accessible.', dAccess: 'Access', dFee: 'Paid parking',
    dLoc: 'Location', locWarn: 'The NAP and OpenStreetMap disagree on the location ({d} km apart). We show the OpenStreetMap one.',
    dDoubt: 'Community doubt', directions: 'Directions', share: 'Share', shareCopied: 'Link copied', shareFail: 'Copy this link:', seeOsm: 'View on OpenStreetMap', costShort: 'Price on ohmigo', usoTitle: 'Use over time', cost: 'What charging here costs (ohmigo)',
    loadingSockets: 'Loading sockets…',
    dModel: 'Charger model', dModels: 'Charger models',
    mAlone: 'One car alone: up to {a}', mShared: 'with {n} cars plugged in: up to {a} each',
    m400: '{kw} kW at 400 V', m800: '{kw} kW at 800 V', mTotal: '{kw} kW in total', mAc: 'plus an AC socket of {kw} kW', mAcOnly: '{n} × {kw} kW AC',
    m500: 'Only goes up to {v} V: an 800 V car charges slowly, or needs to convert the voltage (boost).',
    mExcl: 'for the network\'s customers only', mBattery: 'with a {kwh} kWh battery',
    mVariants: 'Depending on the version installed, which we do not know.',
    mSrc: 'What each car gets, from the charger list by {who}; the model is the one the community mapped on OpenStreetMap. Manufacturer figures: the operator may cap the power.', mSrcLink: 'See the list',
    phSite: 'Photo of this site', phLoc: 'Photo of the location', phLocOf: 'Photo of the location {n}', phModel: 'Photo of a {m}, not of this charger', phBy: '{who}, {lic}', phTaken: 'taken on {d}',
    phLink: 'See photo on {src}', phAdd: 'Got a photo of this charger? Send it to olh\'o\'posto',
    phMap: 'See the photo on the Panoramax map', phOop: 'Photos and permanent links for this charger on olh\'o\'posto',
    cmTitle: 'Comments', cmNone: 'No comments yet.', cmWrite: 'Comment on olh\'o\'posto',
    cmAll: 'See all {n} comments and comment on olh\'o\'posto', cmSrc: 'Comments from people who use this charger, written and moderated on olh\'o\'posto.',
    fbTitle: 'Ratings and reports', fbNone: 'No ratings or recent reports yet.',
    fbStars: '{v} ★ / 5 ({n})', fbCheckins: '{pct}% successful ({ok} ok, {issue} with issues in the last {d} days)',
    fbTags: 'Most reported issues:', fbBtnOk: 'Charged successfully', fbBtnIssue: 'Report issue', fbBtnRate: 'Rate on olh\'o\'posto',
    fbSrc: 'Community ratings and reports on olh\'o\'posto (with an OpenStreetMap account).',
    fbTag_rfid_failed: 'RFID / CEME card failed', fbTag_app_failed: 'Remote app failed',
    fbTag_adhoc_failed: 'Ad-hoc QR / web failed', fbTag_contactless_failed: 'Bank card failed',
    fbTag_unresponsive: 'Unresponsive charger', fbTag_low_power: 'Lower power than advertised',
    fbTag_power_sharing: 'Power drop with another car', fbTag_session_cutoff: 'Unexpected session cutoff',
    fbTag_hardware_damaged: 'Damaged connector or screen', fbTag_bay_blocked: 'Bay blocked / poor access',
    fbTag_poor_amenities: 'Missing or poor amenities', fbTag_no_shelter: 'No shelter',
    fbTag_poor_lighting: 'Poor lighting at night',
    phLocOop: 'Photos and permanent link for this location on olh\'o\'posto', phLocAdd: 'Got a photo of this location (the way in, the overview)? Send it to olh\'o\'posto',
    dUg: 'Underground car park', ugTxt: 'There may be no mobile signal inside: open the app or have the card at hand before you drive in.',
    ugOsm: '(OpenStreetMap)', ugNap: '(operator\'s description on the NAP)',
    dChk: 'Checked on site', chkTxt: 'by the OpenStreetMap community on {d}',
    dNb: 'Nearby (within 150 m)', nb_cafe: 'café', nb_restaurant: 'restaurant', nb_fast_food: 'fast food', nb_toilets: 'toilets', nb_shop: 'shop', nb_fuel: 'fuel station',
    nbMore: '{n} × {k}',
    dDown: 'Out of order', downTxt: 'out of order {p} % of the time over the last {n} days', downNone: 'no faults declared over the last {n} days',
    cUnit: 'Charger', unitShared: 'sharing with {ids}', unitSharedKw: 'sharing with {ids}: up to ~{kw} kW each',
    unitTip: 'Sockets with the same letter are on the same charger (OpenStreetMap): with two cars, the power is split.',
    unitPick: 'For more power, pick {ids}: nobody is charging on that charger.',
    life: 'Charger status', lifeOp: 'In service', lifeConstruction: 'Under construction', lifePlanned: 'Planned', lifeDisused: 'Disused',
    lifeHelp: 'By default only chargers in service are listed. Chargers under construction or planned come from OpenStreetMap: they are not in the NAP yet, so they have no status, sockets or prices. A charger the NAP publishes but OpenStreetMap lists as disused or under construction counts as such, unless the operator reports it available or charging right now.',
    olcNote: 'OpenStreetMap lists this charger as {s}. The NAP still publishes it: the sockets and prices below are what the operator declares.',
    olcLive: 'OpenStreetMap lists this charger as {s}, but the operator reports it available or charging right now: OpenStreetMap is out of date.',
    lcNote: 'This charger is not in the NAP yet: OpenStreetMap lists it as {s}. There is no socket status or pricing, and the location and power are what the community mapped.',
    lcName: '{s} charger',
    postoMiss: 'We could not find charger {c}. If it joined the NAP recently, it shows up here at the next data update.',
    postoNew: 'Charger {c} joined the NAP in the last 24 hours and is not in this search yet: it shows up here at the next data update.',
    fGroup: 'Group by location', fGroupTitle: 'Chargers at the same place (a shopping centre, a service area, a charging station) show on one card.',
    locSa: 'Charging station', locShow: 'See the {n} chargers', locHide: 'Hide the chargers',
    locStalls: 'plus {n} charging bays the NAP does not publish (OpenStreetMap)', locLevel: 'level {l}',
    loOps: 'Operators here', loOp: 'Operator', loSites: 'Sites', loFree: 'Free', loKw: 'Up to (kW)', loFee: 'Operator fee', loHour: '1 h charging',
    loDirect: 'single price, outside MOBI.E (see the charger)', loNapfee: 'no MOBI.E tariff (see the charger)', loFees: '{n} different fees',
    loHourNote: '"1 h charging" is the operator fee alone, excluding VAT, for an hour plugged in at the socket\'s power, up to {ac} kW on AC and {dc} kW on DC (the car is the limit). Energy is paid separately to your supplier (CEME). Where sockets have different fees or power, it runs from the cheapest to the dearest.',
    loNear: 'Nearby', loNearLoc: '{n}: {k} sites, {m} m away', loNearSite: '{n}, {m} m away', loSee: 'View on OpenStreetMap',
    mHere: 'At this location:', mN: '{n} sites', mAll: 'See the whole location', mFree: '{a}/{n} free', mMore: 'and {n} more'
  });

  var PAGE = 30;
  var S = [], P = null, bySite = new Map(), outline = null, snapshot = '';
  var F = fresh();
  function fresh() { return { q: '', free: false, fast: false, ultra: false, mcs: false, card: false, wc: false, conn: [], op: [], region: [], dcv: [], life: ['op'], group: true }; }
  var LOCS = {}, openLoc = null;
  // Motorway stops (paragens.js): by id, and the sites by their NAP id.
  var STOPS = {}, byId = {}, SL = window.NAP_STOPS;
  var here = null, mapArea = false, sheetState = null, shown = PAGE, result = [], listed = [], openExt = null, liveRes = null, dirty = false, opGroup = {};
  // With nothing searched the list gives way to three ways in; once cards have
  // been asked for (or opened) they stay, until «Limpar filtros».
  var showAll = false;
  var $ = function (id) { return document.getElementById(id); };
  // <operator-names> scripts/operator_names.py runs this block as it is: keep it free of the DOM.
  var norm = function (s) { return String(s == null ? '' : s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); };

  // The NAP spells one operator many ways ("Atlante Infra Portugal, S.A" / "... S.A." / "Atlante"):
  // Procurar's filter has one entry per operator and shows the commonest spelling.
  // One row per operator: its NAP codes (the site id's prefix and the operatorId), the name
  // its key comes from, and every other name in use: the NAP's older and legal ones, and the
  // brand in OSM (sites under construction), which without it is an entry of its own, with
  // nothing in service. Case, accents, punctuation and legal suffixes don't matter.
  // The names are the NAP's and OSM's, matched on the same site; never the tracker's.
  var OPERATORS = [
    ['ACC ACCI', 'Acciona', 'Acciona Recarga Portugal'],
    ['ALF ALFA', 'Alfa Energia'],
    ['ATL ATLA', 'Atlante', 'Atlante Portugal', 'Atlante Infra Portugal'],
    ['AUC AUCH', 'Auchan'],
    ['BBG BBGE', 'Morenergy', 'BBG Energia'],
    ['BEL BELM', 'Blk Mobility', 'Bel Mobility'],
    ['BLU BLUE', 'Bluecharge'],
    ['BRI BRIG', 'Brightcity'],
    ['CAP CAPW', 'Capwatt Services', 'CapWatt'],
    ['CEV CEVE', 'CEVE'],
    ['CGG CARG', 'Cargga Inteligente'],
    ['CIR CIRC', 'Circuitos Energy Solutions', 'Circuitos de Inovação'],
    ['CME CMEL', 'CME'],
    ['CNT CONT', 'Continente', 'Modelo Continente Hipermercados'],
    ['CON CONM', 'ConectaMais'],
    ['CPS CEPS', 'Moeve', 'Cepsa'],
    ['CSC CSCP', 'Cascais Próxima'],
    ['DTE DTEI', 'DTE', 'DTE Instalações Especiais'],
    ['ECI ECOI', 'Ecoinside', 'Ecoinside - Soluções em Ecoeficiência e Sustentabilidade'],
    ['EDP EDPC', 'EDP Comercial', 'EDP'],
    ['EGR EVGR', 'Green Evolut'],
    ['EMA EMAC', 'EMACOM', 'EMACOM - Telecomunicações da Madeira'],
    ['EML EMEL', 'EMEL', 'EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M.'],
    ['EMT EMOB', 'Emobtec', 'Emobtec - Tec. Mobilidade Elétrica'],
    ['ENB ENBL', 'Enable Mobility Solutions'],
    ['EPK EPKS', 'Telpark'],
    ['EPO EPOC', 'EPOCH'],
    ['EVA EVAE', 'EVAZ Energy'],
    ['EVC EVCE', 'EVCE Power / Mobismart', 'EVCE'],
    ['EVI EVIO', 'EVIO', 'EVIO - Electrical Mobility'],
    ['EVP EVPW', 'EVpower', 'EV Power', 'EVpower, Charging Solutions'],
    ['EZC EZC3', 'EZ-Charg3'],
    ['EZU EZUR', 'Ezu Energia'],
    ['FAC FACT', 'FactorENERGIA', 'Factor Energia'],
    ['FCT FCTO', 'Iberdrola / bp pulse', 'Fast Charging Together', 'Charging Together'],
    ['FRI FRIO', 'Distrifrio Supermercados'],
    ['FRR FRTR', 'Frontrow'],
    ['GEN GENJ', 'Generation Journey'],
    ['GLD GOLD', 'Goldenergy', 'Gold Energy'],
    ['GLG GLPG', 'Galpgeste', 'Galp Gest'],
    // "Galp Electric" is OSM's brand for Galp Power and Galpgeste alike: without the company, the larger one.
    ['GLP GLPP', 'Galp Power', 'Galp Power OPC', 'Galp Electric'],
    ['GRC GRCA', 'GRCAPP'],
    ['GRN GREE', 'Green Charge', 'Green Charge - Mobilidade Elétrica'],
    ['GSF GASF', 'Gasfomento', 'Gasfomento - Sistemas e Instalações de Gás'],
    ['HEX HEXA', 'Hexagonal Ocean'],
    ['HGP HIGH', 'High Green Power'],
    ['HLX HELX', 'Helexia II', 'Helexia II Energy Services'],
    ['HRZ HORZ', 'Powerdot', 'Horizon Distance'],
    ['IBD IBRD', 'Iberdrola', 'Iberdrola Clientes Portugal'],
    ['IHM IHOM', 'iHome'],
    ['IMG IMAG', 'Image4all', 'Image4all - Eficiência Energética, Comunicação e Imagem'],
    ['INT BINT', 'Bluint'],
    ['IOY IONY', 'IONITY', 'IONITY GmbH'],
    ['IVP INVP', 'Intervilapraia'],
    ['KLS KLCS', 'KLC', 'KLC Serviços'],
    ['KPM KPMS', 'KPM', 'KPM Serviços de Engenheria, Unip'],
    ['LCG LOUL', 'Loulé Concelho Global', 'Loulé Concelho Global, EM'],
    ['LOG LOGI', 'uCharge', 'Logical Gravity'],
    ['LUZ LUSI', 'Lusiadaenergia', 'Luzigás'],
    ['MEO MEOE', 'MEO', 'MEO Energia', 'MEO Energia - Comercialização de Energia'],
    ['MLT MLTR', 'Galp / Mobiletric', 'Mobiletric'],
    ['MOA MOBA', 'MOBI A', 'Mobel', 'MOBI A - Mobilidade e Ambiente'],
    ['MOB MOBI', 'MOBI.E'],
    ['MOO MOON', 'MOON'],
    // One group moving from the Renewing brand to REMO: many MOT sites already carry REMO.
    ['MOT MOTA REM REMO', 'REMO / Mota-Engil', 'REMO', 'Mota-Engil Renewing', 'Mota Engil II'],
    ['NEU NEUR', 'Neureifen', 'Neureifen - Electric Mobility'],
    ['NRG NRGS', 'Original Sunenergy', 'NRG'],
    ['PAC PACO', 'PACORP'],
    ['PAR PARI', 'Parinox Energia'],
    ['PLG PLUG', 'e-Plug', 'Plug'],
    ['PQT PQTJ', 'Parques Tejo', 'Parques Tejo, E.M.'],
    ['PRI PRIO', 'Prio.E', 'Prio.E Mobility Solutions'],
    ['PRP PROP', 'Propel', 'Propel - Produtos de Petróleo'],
    ['PTE PTER', 'Petrotermica Energia'],
    ['REP REPS', 'Repsol', 'Repsol Portuguesa', 'Repso1 Portuguesa'],
    ['SAR SARE', 'Superareosa', 'Superareosa Supermercados'],
    ['SCR SCRZ', 'Município de Santa Cruz'],
    ['SDB SDBR', 'SodiBraga', 'SodiBraga - Supermercados'],
    ['SEG SEGM', 'Segma', 'SEGMA - Serviços de Engenharia Gestão e Manutenção'],
    ['SFF SFAF', 'Superfafe', 'Superfafe - Supermercados'],
    ['SGM SGMR', 'Superguimarães', 'Superguimarães - Supermercados'],
    ['SLV SILV', 'Silver Ridge', 'SR Energy', 'Silver Ridge - Asset Management'],
    ['SLX SOLX', 'SOLX'],
    ['TRK TRUE', 'WOWPLUG', 'True Kare'],
    ['TSL TSLA', 'Tesla'],
    ['VEI VEIM', 'Veimonte'],
    ['VIA VIAV', 'Via Verde', 'VVTE', 'Via Verde Transição Energética'],
    ['VIS VISA', 'Visacasa', 'Visacasa - Serviços de Assistência e Manutenção Global'],
    ['WEN WENE', 'Wenea Services', 'Wenea Services Spain S.L.'],
    ['ZUN ZUND ZUP ZUNP', 'Zunder', 'Zunder Portugal', 'Grupo Easycharger, SL']
  ];
  // Where the commonest spelling is not the name people look for.
  var OP_LABEL = { continente: 'Continente', zunder: 'Zunder', remomotaengil: 'REMO / Mota-Engil' };
  function opNorm(n) {
    return norm(n).replace(/[^a-z0-9]+/g, ' ').replace(/\b(lda|s a|sa|ltd|unipessoal|sociedade)\b/g, ' ').replace(/ /g, '');  // "HighGreenPower" = "High Green Power"
  }
  var OP_BY_NAME = new Map(), OP_BY_CODE = new Map(), OP_ALSO = new Map();
  OPERATORS.forEach(function (r) {
    var k = opNorm(r[1]);
    r[0].split(' ').forEach(function (c) { OP_BY_CODE.set(c, k); });
    r.slice(1).forEach(function (n) { OP_BY_NAME.set(opNorm(n), k); });
    OP_ALSO.set(k, r.join(' '));
  });
  // The name first; one that is not in the table goes by the site's NAP code, so an operator
  // that changes its spelling stays in its entry. Sites the NAP publishes with no operator
  // already carry the one their EVSE code gives (nap_etl.py, site_operator.py). Only an id with
  // operator and municipality (VIA-OER-00285, VIA-MOBI-CSC-00188) gives a code: in CNT-00012 the CNT may be
  // Continente or Cantanhede, so a new name there stays apart and is reported.
  function opOf(s) {
    if (!s.op) return '';
    var k = opNorm(s.op);
    return OP_BY_NAME.get(k) || OP_BY_CODE.get((/^([A-Z]{3})-(?:MOBI-)?[A-Z]{3}-\d/.exec(s.oop || '') || [])[1]) || k;
  }
  // </operator-names>
  // Words people type for an operator that the NAP name does not contain.
  var OP_WORDS = [['tesla', 'suc supercharger supercharging destination'],
                  ['continente', 'plug charge plugandcharge pnc cnt modelo'],
                  ['galp', 'galpgeste galp power'], ['edp', 'edp comercial'], ['ionity', 'ionity gmbh'], ['moeve', 'moeve cepsa']];
  function words(q) { return norm(q).replace(/&/g, ' ').split(/[^a-z0-9]+/).filter(function (w) { return w && w !== 'and' && w !== 'e'; }); }
  function lev1(a, b) {  // true when a and b differ by at most one edit
    if (a === b) return true;
    if (Math.abs(a.length - b.length) > 1) return false;
    var i = 0; while (i < a.length && i < b.length && a[i] === b[i]) i++;
    return a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i);
  }
  function opText(k, label) {
    var x = '';
    OP_WORDS.forEach(function (e) { if (k.indexOf(e[0]) >= 0) x += ' ' + e[1]; });
    return norm(label) + ' ' + x;
  }
  // Every query word must match a word of the text as a substring, or (4+ letters) within one typo.
  function opMatch(q, text) {
    var ws = words(q), tw = text.split(/[^a-z0-9]+/).filter(Boolean);
    return ws.every(function (w) {
      return text.indexOf(w) >= 0 || (w.length >= 4 && tw.some(function (x) { return lev1(w, x) || (x.length > w.length && lev1(w, x.slice(0, w.length))); }));
    });
  }
  function dist(a, b) {
    var R = 6371, r = Math.PI / 180, dLat = (b.lat - a.lat) * r, dLon = (b.lon - a.lon) * r;
    var x = Math.sin(dLat / 2) * Math.sin(dLat / 2) + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 2 * R * Math.asin(Math.sqrt(x));
  }
  function pts(s) { return bySite.get(s.ext) || []; }
  var BUSY_KM = 2;
  function freeCount(s) {
    if (!P) return s.status === 'available' ? 1 : 0;
    return pts(s).filter(function (p) { return p.status === 'available'; }).length;
  }

  // NAP site ids carry the operator's prefix (EDP-PTM-00031); sites.json keys
  // sites by the code without it (PTM-00031). Pasted ids and the Rede's links
  // must still find the site. What is left must look like a code (letters and
  // digits): PTM-00031 is already bare, and 00031 would match every *-00031.
  function bare(w) { var m = /^[a-z]{2,4}-([a-z0-9-]+)$/.exec(w); return m && /[a-z]/.test(m[1]) && /\d/.test(m[1]) ? m[1] : null; }
  // One key for a code however it is written: with or without the operator's
  // prefix (EDP-PTM-00031) or MOBI-. For the codes the community wrote on a site
  // under construction (`codes`) and the NAP site ids of the last 24 h.
  function codeKey(c) { var n = norm(c).trim().replace(/^mobi-/, ''); return bare(n) || n; }
  // A socket's EVSE id names its site too: PT*EDP*EAGD*00009*1, PT-EDP-EAGD-00009-1
  // or PTEDPEAGD000091 is site AGD-00009 (country, operator, an "E" glued to the
  // site code or as its own segment, then the socket, which may be left off).
  // The glued "E" is not always there, so both readings are tried.
  function evseSite(w) {
    var p = w.split(/[*-]/), m;
    if (p.length >= 4 && p[0] === 'pt') {
      p = p.slice(2);
      if (p[0] === 'e') p.shift();
      if (p.length > 2 && /^\d{1,2}$/.test(p[p.length - 1]) && /^\d{3,}$/.test(p[p.length - 2])) p.pop();
      if (p.length < 2) return null;
      var k = p.join('-');
      return /^e[a-z]/.test(k) ? [k.slice(1), k] : [k];
    }
    m = /^pt[a-z0-9]{3}e([a-z]{3})(\d{5})\d{0,2}$/.exec(w);
    return m ? [m[1] + '-' + m[2]] : null;
  }

  function filter() {
    var words = norm(F.q).split(/\s+/).filter(Boolean), alt = words.map(bare), evse = words.map(evseSite);
    result = S.filter(function (s) {
      if (F.fast && !(s.kw >= 50)) return false;
      if (F.ultra && !(s.kw >= 150)) return false;
      if (F.mcs && s.conns.indexOf('MCS') < 0) return false;
      if (F.card && s.pay.indexOf('Multibanco/contactless') < 0) return false;
      if (F.wc && s.wc !== 'yes' && s.wc !== 'limited') return false;
      if (F.conn.length && !F.conn.some(function (c) { return s.conns.indexOf(c) >= 0; })) return false;
      if (F.op.length && F.op.indexOf(s._g) < 0) return false;
      if (F.region.length && F.region.indexOf(s.region) < 0) return false;
      if (F.dcv.length && !F.dcv.some(function (c) { return (s.dcv || []).indexOf(c) >= 0; })) return false;
      if (F.free && !freeCount(s)) return false;
      // MCS mostra também os locais em construção: os primeiros são do OSM, ainda fora do NAP.
      if (!F.mcs && F.life.length && F.life.indexOf(life(s)) < 0) return false;
      for (var i = 0; i < words.length; i++) if (s._k.indexOf(words[i]) < 0 && !(alt[i] && s._k.indexOf(alt[i]) >= 0) &&
        !(evse[i] && evse[i].some(function (k) { return s._k.indexOf(k) >= 0; }))) return false;
      return true;
    });
    if (here) {
      // Free and nearest: a site with no free socket ranks as if it were BUSY_KM
      // further away, so a free one a little further comes first, a far one doesn't.
      result.forEach(function (s) { s._d = dist(here, s); s._r = s._d + (freeCount(s) ? 0 : BUSY_KM); });
      result.sort(function (a, b) { return a._r - b._r; });
    } else {
      // A search for a town lists that town first, not sites that merely mention it.
      var w0 = words[0], hit = function (s) { return w0 && norm(s.city).indexOf(w0) === 0 ? 0 : 1; };
      result.sort(function (a, b) {
        return hit(a) - hit(b) || (a.city === b.city ? (b.kw - a.kw) : String(a.city).localeCompare(String(b.city), 'pt'));
      });
    }
    shown = PAGE;
    render();
  }
  // OSM decides the life cycle of a site the NAP publishes ('disused' or
  // 'construction' in olc), except when the operator reports a socket
  // available or charging now: then it is in service and OSM is out of date.
  function liveOn(s) {
    var list = P ? pts(s) : [];
    if (list.length) return list.some(function (p) { return p.status === 'available' || p.status === 'charging' || p.status === 'shared'; });
    return s.status === 'available' || s.status === 'charging';
  }
  function life(s) { return s.lc || (s.olc && !liveOn(s) ? s.olc : 'op'); }
  function olcName(s) { return t(s.olc === 'construction' ? 'lifeConstruction' : 'lifeDisused').toLowerCase(); }
  // A lista segue o mapa após mover/ampliar, incluindo quando «Perto de mim» usa a área do mapa.
  function inView(s) { return s.lon >= view[0] && s.lon <= view[2] && s.lat >= view[1] && s.lat <= view[3]; }
  function byMap() { return dirty && (!here || mapArea); }
  function isPhone() { return typeof window.matchMedia === 'function' && !window.matchMedia('(min-width: 980px)').matches; }
  function filterCount() {
    var n = 0;
    if (F.q.trim()) n++;
    if (here) n++;
    ['free', 'fast', 'ultra', 'mcs', 'card', 'wc'].forEach(function (k) { if (F[k]) n++; });
    if (!F.group) n++;
    ['conn', 'op', 'region', 'dcv'].forEach(function (k) { if (F[k].length) n++; });
    if (F.life.length !== 1 || F.life[0] !== 'op') n++;
    return n;
  }
  function updateReset() {
    var b = $('reset');
    if (!b) return;
    var n = filterCount();
    // Those under «Mais filtros» show on its summary, open or closed.
    var inside = ['conn', 'op', 'region', 'dcv'].filter(function (k) { return F[k].length; }).length +
      (F.life.length !== 1 || F.life[0] !== 'op' ? 1 : 0);
    $('moreN').textContent = inside ? '(' + t(inside === 1 ? 'active1' : 'activeN', { n: N.nf(inside) }) + ')' : '';
    b.hidden = !n;
    if (n) b.textContent = t('resetN', { n: N.nf(n) });
    var c = $('fCount');
    if (c) { c.hidden = !n; c.textContent = n ? N.nf(n) : ''; }
    var cl = $('fClear');
    if (cl) { cl.disabled = !n; cl.textContent = n ? t('resetN', { n: N.nf(n) }) : t('reset'); }
  }
  // One entry per kind of price, with every component of the cheapest socket of that kind
  // (0,00 €/kWh alone would hide a fee per minute). Cheapest = what one hour costs at that
  // socket, the same yardstick as the operators table (HOUR_KW).
  function cardPriceBadges(s) {
    if (!P || s.lc) return null;
    var best = {};
    pts(s).forEach(function (p) {
      var pk = N.prices(p), cur = current(p), kw = Math.min(p.kw || HOUR_KW[cur], HOUR_KW[cur]);
      N.PRICE_KINDS.forEach(function (k) {
        var c = pk[k] && N.sessionCost(pk[k], kw, kw);
        if (c != null && (!best[k] || c < best[k].c)) best[k] = { c: c, v: pk[k] };
      });
    });
    // Every kind of price there is, each named (the operator fee and the ad-hoc price
    // matter to different drivers), side by side and never compared.
    var out = N.PRICE_KINDS.filter(function (x) { return best[x]; }).map(function (x) {
      return t('pks_' + x) + ' ' + N.priceText(best[x].v, 3);
    });
    return out.length ? out.join(' · ') : null;
  }

  function socketRow(s) {
    var list = pts(s);
    if (s.lc) return el('span', { class: 'st' }, N.status('planned', false), t('life' + (s.lc === 'planned' ? 'Planned' : 'Construction')) + (s.npts ? ' · ' + s.npts + ' ' + t('sockets') : ''));
    if (!P) return el('span', { class: 'st' }, N.status(s.status, false), s.npts + ' ' + t('sockets'));
    var free = freeCount(s);
    var row = el('span', { class: 'sockets', 'aria-hidden': 'true' }, list.slice(0, 24).map(function (p) { return N.status(p.status, false); }));
    return [row, el('b', null, t('freeOf', { a: free, n: list.length }))];
  }
  // With "Perto de mim" on, the distance sits under the power: it's what you sort by.
  function distTag(d) {
    return here && d != null ? el('small', { class: 'dist' }, N.nf(d, d < 10 ? 1 : 0) + ' km') : null;
  }
  function card(s, inLoc) {
    var open = openExt === s.ext, id = 'd-' + s.ext.replace(/[^\w-]/g, '_'), pb = cardPriceBadges(s);
    var name = s.lc && (!s.name || s.name === s.ext) ? t('lcName', { s: t('life' + (s.lc === 'planned' ? 'Planned' : 'Construction')).toLowerCase() }) : (s.name && s.name !== s.ext ? s.name : s.ext);
    var btn = el('button', { type: 'button', 'aria-expanded': String(open), 'aria-controls': id, onclick: function () { toggle(s.ext); } },
      el('span', { class: 'nm' }, name),
      el('span', { class: 'kw', title: t('upTo') }, s.kw ? N.nf(s.kw, 1) + ' kW' : '—', distTag(s._d), s.slow ? el('small', null, SL.small(STOPS[s.slow])) : null),
      el('span', { class: 'where' }, [s.city, s.op].filter(Boolean).join(', ')),
      el('span', { class: 'line' }, socketRow(s),
        s.slow ? SL.tag() : null,
        s.doubt ? el('span', { class: 'tag warn' }, t('dDoubt')) : null,
        s.loc_km ? el('span', { class: 'tag warn' }, t('dLoc')) : null),
      // Plugs, then the prices: quiet lines of text.
      s.conns.length ? el('span', { class: 'meta' }, s.conns.join(', ')) : null,
      pb ? el('span', { class: 'meta' }, pb) : null);
    var li = el('li', { class: 'site' + (open ? ' sel' : ''), 'data-ext': s.ext }, btn);
    if (open) li.appendChild(detail(s, id, inLoc));
    return li;
  }
  // A price cell; an empty one ('—') is marked so the compact phone layout can drop it.
  function prCell(lbl, v) { return el('td', { class: 'c-pr' + (v === '—' ? ' nil' : ''), 'data-lbl': lbl }, v); }
  function money(v) { return v == null || v === '' ? '—' : N.fee(v); }
  // A socket's operator fees. Points carry `fees`, the network model's MOBI.E
  // plans ({REGULAR: {flat: [..], energy: [..], time: [{eur, from, to}]},
  // AD_HOC_PAYMENT: ...}) with every per-minute tier, the same ohmigo prices
  // with.
  function plan(p) { var f = p.fees; return f ? (f.REGULAR || (f.AD_HOC_PAYMENT ? null : f[Object.keys(f)[0]])) : null; }
  function values(v) { return v && v.length ? v.map(function (x) { return N.fee(x); }).join(' / ') : '—'; }
  function tiers(v) {
    if (!v || !v.length) return '—';
    return v.slice().sort(function (a, b) { return a.from - b.from; }).map(function (x) {
      return N.fee(x.eur) + (x.from > 0 ? ' ' + t('tierFrom', { m: N.nf(x.from) }) : '') +
        (x.to != null ? ' ' + t('tierTo', { m: N.nf(x.to) }) : '');
    }).join('; ');
  }
  // The charger models at the site (sites.json `mdl`, from the network model:
  // the catalogue of charger_models.py joined to the make/model OSM maps there).
  // Per version: cars = [[n, kW at 400 V, kW at 800 V], ...]. Several versions
  // fit the sockets: show the range, and say so.
  function range(vals) {
    vals = vals.filter(function (x) { return x != null; });
    if (!vals.length) return null;
    var lo = Math.min.apply(null, vals), hi = Math.max.apply(null, vals);
    return lo === hi ? N.nf(lo) : N.nf(lo) + '–' + N.nf(hi);
  }
  function carsAt(vs, n, col) { return range(vs.map(function (v) { var c = (v.cars || []).filter(function (x) { return x[0] === n; })[0]; return c ? c[col] : null; })); }
  function modelText(m) {
    var vs = m.v || [], out = [];
    var dc = vs.filter(function (v) { return v.cars; });
    if (dc.length) {
      var at = function (n) {
        var a = carsAt(dc, n, 1), b = carsAt(dc, n, 2);
        return [a ? t('m400', { kw: a }) : null, b ? t('m800', { kw: b }) : null].filter(Boolean).join(', ');
      };
      var line = t('mAlone', { a: at(1) }), most = 1;
      dc.forEach(function (v) { v.cars.forEach(function (c) { if (c[0] > most) most = c[0]; }); });
      if (most > 1) line += '; ' + t('mShared', { n: 2, a: at(2) });
      out.push(line + '.');
      var tot = range(dc.map(function (v) { return v.totalKw; })), ac = range(dc.map(function (v) { return v.acKw; }));
      out.push([tot ? t('mTotal', { kw: tot }) : null, ac ? t('mAc', { kw: ac }) : null].filter(Boolean).join(', ') + '.');
      var maxV = Math.max.apply(null, dc.map(function (v) { return v.maxV || 0; }));
      if (maxV && maxV <= 500) out.push(t('m500', { v: maxV }));
    } else if (vs.length) {
      out.push(t('mAcOnly', { n: range(vs.map(function (v) { return v.acSockets || 1; })), kw: range(vs.map(function (v) { return v.acKw; })) }) + '.');
    }
    var extra = [];
    if (vs.some(function (v) { return v.exclusive; })) extra.push(t('mExcl'));
    var bat = range(vs.map(function (v) { return v.batteryKwh; }));
    if (bat) extra.push(t('mBattery', { kwh: bat }));
    if (extra.length) out.push(extra.join('; ') + '.');
    var text = out.join(' ');
    // Only when the versions really differ in what the text says (a range).
    if (text.indexOf('–') >= 0) text += ' ' + t('mVariants');
    return text;
  }
  // Photos: the site's own (olh'o'posto's, then OSM's: Panoramax, Commons;
  // s.ph) first, then one of each model (Commons; not this charger, and the
  // caption says so). olh'o'posto's are ours and never copied: its static links
  // on pictures.* (R2) and its Panoramax thumbnails, asked again live when a
  // detail opens (livePhotos). A photo that does not load just goes away.
  function figure(p, caption) {
    var cap = [caption, t('phBy', { who: p.credit || '?', lic: p.license || '?' })];
    if (p.taken) cap.push(t('phTaken', { d: p.taken }));
    // No cookies and no referrer on the image request, as the privacy page
    // says: anonymous CORS (both olh'o'posto hosts answer it).
    var img = el('img', { src: p.src, alt: caption, loading: 'lazy', decoding: 'async', crossorigin: 'anonymous', referrerpolicy: 'no-referrer',
      onerror: function () { var f = img.parentNode; if (f && f.parentNode) f.parentNode.removeChild(f); } });
    // Links come from sites.json and the live JSON: only https ones (https()).
    var page = https(p.page);
    return el('figure', { class: 'photo' }, img,
      el('figcaption', { class: 'small muted' }, cap.join(' · ') + ' ', page ? el('a', { href: page, rel: 'noopener noreferrer', target: '_blank' }, '↗') : null));
  }
  // olh'o'posto (OOP) is the community photo site for these same chargers: its
  // station page has the photos and their static links, and its main photo is
  // on its own Panoramax, where the map shows it in place.
  var OOP = 'https://olhaoposto.ocarroeletrico.com';
  function ext(href, text) { return el('a', { href: href, rel: 'noopener noreferrer', target: '_blank' }, text); }
  function photos(s) {
    var figs = [], links = [], more = [], maps = {};
    (s.ph || []).forEach(function (p) {
      if (isOurs(p)) figs.push(figure(p, t('phSite')));
      else if (https(p.page)) links.push(ext(p.page, t('phLink', { src: p.credit || 'Mapillary' })));
      // One link per photo on the map (the same photo can be the station's and a socket's).
      var pic = p.src && OOP_MAP.test(p.map || '') && (/[?&]pic=([^&]+)/.exec(p.map) || [])[1];
      if (pic && !maps[pic]) {
        maps[pic] = true;
        more.push(ext(/[?&]map=/.test(p.map) ? p.map : p.map + '&map=19/' + s.lat + '/' + s.lon, t('phMap')));
      }
    });
    var oopPage = s.oop ? OOP + (N.lang() === 'en' ? '/en/stations/' : '/postos/') + encodeURIComponent(s.oop) : null;
    // No photo of the site itself: ask for one on olh'o'posto's upload page,
    // with the site picked (?posto=); once approved, it shows here at once.
    // A site under construction has a page on olh'o'posto (`oop`, its OSM id)
    // but no static links until it is in the NAP; a planned one has neither.
    var ask = !(s.ph || []).some(isOurs) && (!s.lc || !!s.oop);
    if (oopPage && !ask && !s.lc) more.push(ext(oopPage, t('phOop')));
    (s.mdl || []).forEach(function (m) { if (m.ph && m.ph.src) figs.push(figure(m.ph, t('phModel', { m: m.n }))); });
    var box = el('div', { class: 'photos' }, figs);
    if (links.length) box.appendChild(el('p', { class: 'small' }, links));
    more.forEach(function (a) { box.appendChild(el('p', { class: 'small' }, a)); });
    if (ask) box.appendChild(el('p', { class: 'small' }, ext(OOP + (N.lang() === 'en' ? '/en/upload' : '/enviar') + (s.oop ? '?posto=' + encodeURIComponent(s.oop) : ''), t('phAdd'))));
    return box;
  }
  // olh'o'posto's photos, live: its station and location JSON (CORS *, kept 5
  // minutes there and purged when a photo changes), so a photo approved there
  // shows here without waiting for the next data refresh. One request per
  // station or location and page view; sites.json's copy shows meanwhile, and
  // stays on any error.
  var OOP_IMG = /^https:\/\/(pictures|panoramax)\.ocarroeletrico\.com\//;
  var OOP_MAP = /^https:\/\/panoramax\.ocarroeletrico\.com\/viewer\?/;
  var oopLive = {};
  function oopJson(path) {
    if (!oopLive[path]) oopLive[path] = N.fetchJson(OOP + '/api/v1/' + path).catch(function () { return null; });
    return oopLive[path];
  }
  function lic(code) { return code === 'CC-BY-SA-4.0' ? 'CC BY-SA 4.0' : code; }
  // Only images from our two hosts, only https links: anything else is dropped,
  // from the live JSON and from sites.json alike.
  function https(u) { return typeof u === 'string' && /^https:\/\//.test(u) ? u : undefined; }
  function isOurs(p) { return OOP_IMG.test(p.src || ''); }
  function ours(list) { return list.filter(isOurs); }
  // The static link with ?v=: a new main photo is a new URL for the browser.
  function oopMain(p) {
    var v = String(p.photoId || '').slice(0, 8);
    return { src: String(p.sizes.thumb.url || '') + (v ? '?v=' + encodeURIComponent(v) : ''), credit: p.credit, license: lic(p.license),
      page: https(p.creditPage || p.page), map: https(p.panoramax) };
  }
  function oopOther(p) { return { src: p.thumb, credit: p.credit, license: lic(p.license), page: https(p.page) }; }
  function stationLive(r) {
    if (!r) return null;
    // A socket's photo is often the station's main photo too: once.
    var out = [], seen = {};
    var main = function (p) {
      var k = p.photoId || p.panoramax || p.sizes.thumb.url;
      if (!seen[k]) { seen[k] = true; out.push(oopMain(p)); }
    };
    if (r.photo && r.photo.sizes) main(r.photo);
    (r.points || []).forEach(function (pt) { if (pt.photo && pt.photo.sizes) main(pt.photo); });
    // A rating plate is not a photo of the site: it stays on olh'o'posto.
    (r.photos || []).forEach(function (p) { if (p.kind !== 'plate' && p.thumb) out.push(oopOther(p)); });
    return ours(out);
  }
  function locationLive(r) {
    if (!r) return null;
    var one = function (x) {
      return [].concat(
        x.photo && x.photo.sizes ? [oopMain(x.photo)] : [],
        (x.photos || []).filter(function (p) { return p.kind !== 'plate' && p.thumb; }).map(oopOther)
      );
    };
    return ours([].concat(one(r), [].concat.apply([], (r.stationAreas || []).map(one))));
  }
  // A box drawn now from sites.json, drawn again with the live photos.
  function liveBox(draw, path, pick) {
    var box = el('div', null, draw(null));
    oopJson(path).then(function (r) {
      var live = pick(r);
      if (!live) return;
      while (box.firstChild) box.removeChild(box.firstChild);
      N.add(box, [draw(live)]);
    });
    return box;
  }
  function sitePhotos(s) {
    if (!s.oop) return photos(s);
    return liveBox(function (live) {
      if (!live) return photos(s);
      // The live list replaces what it has (same image, any ?v=); the rest
      // stays, an OSM panoramax= on our server included. A photo removed or
      // hidden on olh'o'posto answers 404 there and its figure goes away.
      var bare = function (u) { return String(u || '').split('?')[0]; };
      var have = {};
      live.forEach(function (p) { have[bare(p.src)] = true; });
      var rest = (s.ph || []).filter(function (p) { return !have[bare(p.src)]; });
      return photos(Object.assign({}, s, { ph: live.concat(rest) }));
    }, 'stations/' + encodeURIComponent(s.oop), stationLive);
  }

  // Ratings and structured issue reports: kept and submitted on olh'o'posto
  // (OSM account, no cookies on this site). Reads the public CORS JSON API and
  // deep-links straight into olh'o'posto's modal (?avaliar=ok|issue|rate).
  function feedback(s) {
    var base = OOP + (N.lang() === 'en' ? '/en/stations/' : '/postos/') + encodeURIComponent(s.oop);
    var box = el('div', { class: 'feedback', hidden: true });
    N.fetchJson(OOP + '/api/v1/stations/' + encodeURIComponent(s.oop) + '/feedback').then(function (r) {
      if (!r || typeof r !== 'object') { if (box.parentNode) box.parentNode.removeChild(box); return; }
      var st = r.stars || {}, ch = r.checkins || {}, tags = Array.isArray(r.top_tags) ? r.top_tags : [];
      var ok = Number(ch.ok) || 0, issue = Number(ch.issue) || 0, total = ok + issue;
      var count = Number(st.count) || 0, avg = st.average != null ? Number(st.average) : null;
      var days = Number(r.window_days) || 90;
      var parts = [el('h4', null, t('fbTitle'))];
      if (count > 0 && avg != null) {
        parts.push(el('p', { class: 'fb-score' }, t('fbStars', { v: N.nf(avg, 1), n: N.nf(count) })));
      }
      if (total > 0) {
        var pct = Math.round((ok / total) * 100);
        parts.push(el('p', { class: 'small' }, t('fbCheckins', { pct: pct, ok: N.nf(ok), issue: N.nf(issue), d: days })));
      }
      if (tags.length) {
        parts.push(el('p', { class: 'small muted' }, t('fbTags')));
        parts.push(el('ul', { class: 'fb-tags' }, tags.slice(0, 5).map(function (x) {
          var key = 'fbTag_' + String(x.tag || '');
          var label = t(key);
          if (label === key) label = String(x.tag || '');
          return el('li', { class: 'fb-tag' }, label + ' (' + N.nf(Number(x.count) || 0) + ')');
        })));
      }
      if (count === 0 && total === 0) {
        parts.push(el('p', { class: 'small muted' }, t('fbNone')));
      }
      parts.push(el('div', { class: 'fb-actions' },
        el('a', { class: 'btn fb-btn', href: base + '?avaliar=ok#avaliacoes', target: '_blank', rel: 'noopener noreferrer' }, t('fbBtnOk')),
        el('a', { class: 'btn fb-btn', href: base + '?avaliar=issue#avaliacoes', target: '_blank', rel: 'noopener noreferrer' }, t('fbBtnIssue')),
        el('a', { class: 'btn fb-btn', href: base + '?avaliar=rate#avaliacoes', target: '_blank', rel: 'noopener noreferrer' }, t('fbBtnRate'))));
      parts.push(el('p', { class: 'small muted' }, t('fbSrc')));
      N.add(box, parts);
      box.hidden = false;
    }).catch(function () { if (box.parentNode) box.parentNode.removeChild(box); });
    return box;
  }

  // Comments: written and moderated on olh'o'posto, which keeps the accounts;
  // here only the latest three (its public API, CORS *, cached 5 min there).
  // Plain text: el() makes text nodes, CSS keeps the line breaks. Any error,
  // or olh'o'posto not knowing the site, and the section goes away.
  var COMMENTS_SHOWN = 3;
  function comments(s) {
    var page = OOP + (N.lang() === 'en' ? '/en/stations/' : '/postos/') + encodeURIComponent(s.oop) + '#comentarios';
    var box = el('div', { class: 'comments', hidden: true });
    N.fetchJson(OOP + '/api/v1/stations/' + encodeURIComponent(s.oop) + '/comments?limit=' + COMMENTS_SHOWN).then(function (r) {
      var list = (r && r.results) || [], n = Number(r && r.count) || 0;
      var day = function (iso) { return new Date(iso).toLocaleDateString(N.lang() === 'pt' ? 'pt-PT' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric' }); };
      N.add(box, [
        el('h4', null, t('cmTitle') + (n ? ' (' + N.nf(n) + ')' : '')),
        list.length ? el('ol', { class: 'comment-list' }, list.slice(0, COMMENTS_SHOWN).map(function (c) {
          return el('li', null,
            el('p', { class: 'small muted' }, String(c.author || '?') + ' · ' + day(c.created_at)),
            el('p', { class: 'comment-text', lang: '' }, String(c.text || '')));
        })) : null,
        el('p', { class: 'small' }, ext(page, n > COMMENTS_SHOWN ? t('cmAll', { n: N.nf(n) }) : t('cmWrite'))),
      ]);
      // No comments yet: just the link, no heading.
      if (!list.length) { var h = box.querySelector('h4'); if (h) h.remove(); box.classList.add('comments-empty'); }
      box.hidden = false;
    }).catch(function () { if (box.parentNode) box.parentNode.removeChild(box); });
    return box;
  }
  // A location's own photos (olh'o'posto's «Local»: the way in, the overview;
  // sites.json locs[k].ph, then live), main first.
  function locPhotos(k) {
    var L = LOCS[k];
    return ours((L && L.ph) || []);
  }
  // `named`: shown in a site's detail, so the caption says which location,
  // and nothing at all when the location has no photo.
  function locPhotoBox(k, named) {
    var L = LOCS[k], cap = named ? t('phLocOf', { n: locName(L) }) : t('phLoc');
    var page = OOP + (N.lang() === 'en' ? '/en/locations/' : '/locais/') + encodeURIComponent(k);
    return liveBox(function (live) {
      var list = live || locPhotos(k);
      if (named && !list.length) return null;
      var box = el('div', { class: 'photos' }, list.map(function (p) { return figure(p, cap); }));
      box.appendChild(el('p', { class: 'small' }, ext(page, t(list.length ? 'phLocOop' : 'phLocAdd'))));
      return box;
    }, 'locations/' + encodeURIComponent(k), locationLive);
  }
  // Underground, checked on site, nearby, history (sites.json ug/chk/nb/hd/hn).
  function nearbyText(nb) {
    return nb.map(function (x) {
      var k = t('nb_' + x.type);
      return (x.n > 1 ? t('nbMore', { n: x.n, k: k }) : k) + ' (' + (x.name ? x.name + ', ' : '') + x.m + ' m)';
    }).join(', ');
  }
  // Sockets on the same charger (points.json `u`, from OSM's posts): with
  // another car on it, each gets the model's two-car figure. Live status
  // decides which charger is free right now.
  function unitLetter(u) { return String.fromCharCode(65 + (u % 26)); }
  function twoCarKw(s, p) {
    var m = s.mdl && p.mi != null ? s.mdl[p.mi] : null;
    if (!m) return null;
    var two = (m.v || []).map(function (v) { var c = (v.cars || []).filter(function (x) { return x[0] === 2; })[0]; return c ? Math.max(c[1] || 0, c[2] || 0) : null; }).filter(function (x) { return x; });
    return two.length ? Math.min.apply(null, two) : null;
  }
  // "Paragem lenta" (paragens.js): needs the sockets and the list of stops.
  function slowBox(s) {
    var st = s.slow && P && STOPS[s.slow];
    return st ? SL.box(st, STOPS, { site: function (i) { return byId[i]; }, pts: pts, live: N.isLive(liveRes), now: Date.now() }, openPosto) : null;
  }
  function detail(s, id, inLoc) {
    var d = el('div', { class: 'detail', id: id });
    var slow = slowBox(s);
    if (slow) d.appendChild(slow.node);
    if (!inLoc) locMates(d, s);
    var ll = s.lat + ',' + s.lon;
    d.appendChild(el('div', { class: 'actions actions-top' },
      el('a', { class: 'btn' + (slow && !slow.stay ? '' : ' primary'), href: 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(ll), rel: 'noopener noreferrer', target: '_blank' }, t('directions')),
      shareBtn(sharePath(s), s.name || s.ext, d)));
    // The secondary ways out, as one quiet row of links.
    d.appendChild(el('p', { class: 'linkrow small' },
      el('button', { class: 'linkbtn', type: 'button', onclick: function () { detailedAt(s); } }, t('mDetail')),
      s.lc ? null : el('a', { href: 'https://ohmigo.ocarroeletrico.com/', rel: 'noopener', target: '_blank' }, t('costShort')),
      el('a', { href: osmHref(s), rel: 'noopener noreferrer', target: '_blank' }, 'OpenStreetMap')));
    // Explanations go into the folded technical notes, not between the sockets and the rest.
    var notes = [];

    if (s.olc) d.appendChild(el('p', { class: 'muted small' }, t(liveOn(s) ? 'olcLive' : 'olcNote', { s: olcName(s) })));
    if (s.lc) d.appendChild(el('p', { class: 'muted small' }, t('lcNote', { s: t('life' + (s.lc === 'planned' ? 'Planned' : 'Construction')).toLowerCase() })));
    else if (!P) d.appendChild(el('p', { class: 'muted small' }, t('loadingSockets')));
    else {
      var mobie = false, osmKw = false, issues = {}, napFee = [], direct = false;
      var list = pts(s).slice().sort(function (a, b) { return N.sockId(a).localeCompare(N.sockId(b), undefined, { numeric: true }); }), kinds = list.map(function (p) { return N.prices(p); });
      var anyAdhoc = kinds.some(function (k) { return k.adhoc; });
      var anyUnit = list.some(function (p) { return p.u != null; });
      var byUnit = {};
      list.forEach(function (p) { if (p.u != null) (byUnit[p.u] = byUnit[p.u] || []).push(p); });
      var sharedNow = function (p) {
        return p.u == null ? [] : byUnit[p.u].filter(function (q) { return q !== p && q.status === 'charging'; });
      };
      var unitNote = function (p) {
        var mates = sharedNow(p);
        if (!mates.length) return null;
        var kw = p.status === 'available' ? twoCarKw(s, p) : null, ids = mates.map(N.sockId).join(', ');
        return el('small', { class: 'muted' }, ' (' + (kw ? t('unitSharedKw', { ids: ids, kw: N.nf(kw) }) : t('unitShared', { ids: ids })) + ')');
      };
      var rows = list.map(function (p, i) {
        var pk = kinds[i], nf = pk.napfee;
        if (nf) napFee.push(N.sockId(p));
        if (pk.direct) direct = true;
        var only = p.regime === 'sem_ceme' && p.nap != null;
        if (pk.opc) mobie = true;
        var fp = plan(p);
        if (p.kw_src === 'osm') osmKw = true;
        (p.issues || []).forEach(function (k) { (issues[k] = issues[k] || []).push(N.sockId(p)); });
        return el('tr', null,
          el('th', { scope: 'row', class: 'l' }, el('code', null, N.sockId(p))),
          el('td', { class: 'l c-plug', 'data-lbl': t('cPlug') }, String(p.connectors || '—').split('|').join(', ')),
          el('td', { class: 'c-kw', 'data-lbl': t('cKw') }, p.kw ? N.nf(p.kw, 1) + ' kW' : '—', p.kw_src === 'osm' ? el('small', { class: 'muted' }, ' (' + t('napKw', { kw: p.nap_kw == null ? '—' : N.nf(p.nap_kw, 1) }) + ')') : null),
          anyUnit ? el('td', { class: 'c-unit', 'data-lbl': t('cUnit') }, p.u != null ? unitLetter(p.u) : '—') : null,
          el('td', { class: 'l c-st', 'data-lbl': t('cState') }, N.status(p.status), p.status === 'available' ? unitNote(p) : null),
          prCell(t('cKwh'), only ? N.fee(p.nap) : nf ? money(nf.kwh) : values(fp && fp.energy)),
          prCell(t('cMin'), nf ? money(nf.min) : tiers(fp && fp.time)),
          prCell(t('cFlat'), nf ? money(nf.flat) : values(fp && fp.flat)),
          anyAdhoc ? prCell(t('cAdhoc'), pk.adhoc ? N.priceText(pk.adhoc, 3) : '—') : null);
      });
      d.appendChild(el('div', { class: 'sock-scope scroll', tabindex: '0', role: 'group', 'aria-label': t('dSockets') },
        el('table', { class: 'sock-table' }, el('caption', null, t('dSockets')),
          el('thead', null, el('tr', null, ['cId', 'cPlug', 'cKw'].concat(anyUnit ? ['cUnit'] : [], ['cState', 'cKwh', 'cMin', 'cFlat'], anyAdhoc ? ['cAdhoc'] : []).map(function (k) {
            return el('th', { scope: 'col', class: k === 'cId' || k === 'cPlug' || k === 'cState' ? 'l' : null }, t(k)); }))),
          el('tbody', null, rows))));
      if (anyUnit) {
        d.appendChild(el('p', { class: 'small muted' }, t('unitTip')));
        var busyUnit = Object.keys(byUnit).some(function (u) { return byUnit[u].some(function (q) { return q.status === 'charging'; }); });
        var freeUnits = Object.keys(byUnit).filter(function (u) { return byUnit[u].every(function (q) { return q.status === 'available'; }); });
        if (busyUnit && freeUnits.length) d.appendChild(el('p', { class: 'small' }, t('unitPick', { ids: freeUnits.map(function (u) { return unitLetter(+u) + ' (' + byUnit[u].map(N.sockId).join(', ') + ')'; }).join('; ') })));
      }
      if (mobie) notes.push(t('feeNote'));
      if (anyAdhoc) notes.push(t('adhocNote'));
      if (direct) notes.push(t('directNote'));
      if (napFee.length) notes.push(t('napFeeNote', { ids: napFee.join(', ') }));
      if (osmKw) notes.push(t('kwOsmNote'));
      Object.keys(issues).forEach(function (k) { notes.push(t('issue_' + k, { ids: issues[k].join(', ') })); });
    }

    if (P && !s.lc && s.en && window.NAP_ENERGY) { var enb = window.NAP_ENERGY.block(s, pts(s)); if (enb) d.appendChild(enb); }
    if (P && !s.lc && window.NAP_USO) { var uso = window.NAP_USO.section(s, pts(s)); if (uso) d.appendChild(foldUso(uso, s.ext)); }
    if (!s.lc || s.ph || s.oop) d.appendChild(sitePhotos(s));
    if (!inLoc && locOf(s)) d.appendChild(locPhotoBox(locOf(s), true));
    if (s.oop && !s.lc) d.appendChild(feedback(s));
    if (s.oop && !s.lc) d.appendChild(comments(s));

    var dl = el('dl', null,
      el('dt', null, t('dOp')), el('dd', null, s.op || '—'),
      el('dt', null, t('dCode')), el('dd', null, el('code', null, s.ext)),
      el('dt', null, t('dPay')), el('dd', null, s.lc ? '—' : s.pay.length ? s.pay.map(function (p) { return t('pay_' + p); }).join(', ') : t('dPayNone')));
    if (s.osm_op || s.osm_access || s.osm_fee) {
      N.add(dl, [el('dt', null, t('dOsm')), el('dd', null, [s.osm_op, s.osm_access ? t('dAccess') + ': ' + s.osm_access : null,
        s.osm_fee ? t('dFee') + ': ' + s.osm_fee : null].filter(Boolean).join('; '))]);
    }
    if (s.hw) N.add(dl, [el('dt', null, t(s.hw.length > 1 ? 'dHws' : 'dHw')), el('dd', null, s.hw.join(', ') + ' (OpenStreetMap)')]);
    (s.mdl || []).forEach(function (m, i) {
      N.add(dl, [el('dt', null, i ? '' : t(s.mdl.length > 1 ? 'dModels' : 'dModel')), el('dd', null, el('b', null, m.n), ': ' + modelText(m))]);
    });
    if (s.shared) N.add(dl, [el('dt', null, t('dShared')), el('dd', null, t('sharedTxt', { kw: N.nf(s.shared) }))]);
    if (s.wc) N.add(dl, [el('dt', null, t('dWc')), el('dd', null, t('wc_' + s.wc))]);
    if (s.ug) N.add(dl, [el('dt', null, t('dUg')), el('dd', null, t('ugTxt') + ' ' + t(s.ug === 'nap' ? 'ugNap' : 'ugOsm'))]);
    if (s.nb) N.add(dl, [el('dt', null, t('dNb')), el('dd', null, nearbyText(s.nb) + ' (OpenStreetMap)')]);
    if (s.hd != null) N.add(dl, [el('dt', null, t('dDown')), el('dd', null, t(s.hd > 0 ? 'downTxt' : 'downNone', { p: N.nf(s.hd, 1), n: s.hn }))]);
    if (s.chk) N.add(dl, [el('dt', null, t('dChk')), el('dd', null, t('chkTxt', { d: s.chk }))]);
    if (s.old) N.add(dl, [el('dt', null, t('dOld')), el('dd', null, s.old.join(', ') + (s.oldop ? ' (' + s.oldop + ')' : ''))]);
    if (s.fixme) N.add(dl, [el('dt', null, t('dFixme')), el('dd', null, s.fixme.join('; ') + ' ',
      el('a', { href: 'https://t.me/chatpostoscarregamento', rel: 'noopener noreferrer', target: '_blank' }, t('fixmeTell')))]);
    if (s.doubt) N.add(dl, [el('dt', null, t('dDoubt')), el('dd', null, s.doubt)]);
    if (s.loc_km) N.add(dl, [el('dt', null, t('dLoc')), el('dd', null, t('locWarn', { d: N.nf(s.loc_km, s.loc_km < 10 ? 1 : 0) }))]);
    d.appendChild(el('details', { class: 'detail-meta' },
      el('summary', null, t('techMeta')),
      notes.map(function (n) { return el('p', { class: 'small muted' }, n); }),
      dl,
      s.mdl ? el('p', { class: 'small muted' }, t('mSrc', { who: 'Alexandre Moleiro' }), ' ',
        el('a', { href: MODELS_DOC, rel: 'noopener noreferrer', target: '_blank' }, t('mSrcLink'))) : null));
    return d;
  }
  // The same /posto-<id>.html link as the address bar (syncOpen), for whoever
  // looks for a button: the phone's share sheet when there is one, else the
  // clipboard, else the link shown to copy by hand.
  // "Uso ao longo do tempo" is folded: the charts are there for whoever wants them.
  // Open or closed survives the detail being redrawn (live status, language).
  var usoOpen = {};
  function foldUso(uso, key) {
    var f = el('details', { class: 'fold-uso' }, el('summary', null, t('usoTitle')), uso);
    if (usoOpen[key]) f.open = true;
    f.addEventListener('toggle', function () { usoOpen[key] = f.open; });
    return f;
  }
  function shareBtn(path, title, d) {
    if (!path) return null;
    var url = location.origin + path;
    var b = el('button', { class: 'btn', type: 'button', onclick: function () {
      if (navigator.share) { navigator.share({ title: title, url: url }).catch(function () {}); return; }
      var showUrl = function () { if (!d.querySelector('.share-url')) d.appendChild(el('p', { class: 'small share-url' }, t('shareFail') + ' ', el('code', null, url))); };
      if (!navigator.clipboard) { showUrl(); return; }
      navigator.clipboard.writeText(url).then(function () {
        b.textContent = t('shareCopied');
        setTimeout(function () { b.textContent = t('share'); }, 2000);
      }, showUrl);
    } }, t('share'));
    return b;
  }
  // The OSM element the site is matched to (its tags, history, who mapped it);
  // without a match, a marker at the coordinates.
  function osmHref(s) {
    var at = '#map=19/' + s.lat + '/' + s.lon;
    if (/^(node|way|relation)\/\d+$/.test(s.osm_ref || '')) return 'https://www.openstreetmap.org/' + s.osm_ref + at;
    return 'https://www.openstreetmap.org/?mlat=' + s.lat + '&mlon=' + s.lon + '#map=18/' + s.lat + '/' + s.lon;
  }
  // While a site is open the address bar shows its /posto-<id>.html page
  // (scripts/share_pages.py), so copying it or the browser's own share gives a
  // link preview with the site's name and photo. It sits at the root: every
  // relative path of the app still resolves the same.
  var HOME = location.pathname || '/';
  var SHARE_ID = /^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$/;
  function sharePath(s) { return s && s.oop && SHARE_ID.test(s.oop) ? '/posto-' + s.oop + '.html' : null; }
  // A location open (and none of its sites) has /local-<id>.html, the same way.
  function locPath(k) { return k && LOCS[k] && SHARE_ID.test(k) ? '/local-' + k + '.html' : null; }
  function syncOpen() {
    var s = openExt ? S.filter(function (x) { return x.ext === openExt; })[0] : null;
    var path = openExt ? sharePath(s) : locPath(openLoc), now = location.pathname || '/';
    if (!path && now === HOME) return;
    var p = new URLSearchParams(location.search);
    if (path) { p.delete('posto'); p.delete('local'); p.delete('q'); } else if (F.q.trim()) p.set('q', F.q.trim());
    var q = p.toString(), url = (path || HOME) + (q ? '?' + q : '') + location.hash;
    if (url !== now + location.search + location.hash) { try { history.replaceState(null, '', url); } catch (e) {} }
  }
  // A tap on a card redraws the whole list: a card opened above it closes and the
  // page shrinks over it. Keep the tapped card's top where it was on the screen.
  function keepAt(sel, draw) {
    var q = function () { return document.querySelector(sel); };
    var a = q(), y = a && a.getBoundingClientRect().top;
    draw();
    var b = a && q();
    if (b) { var d = b.getBoundingClientRect().top - y; if (Math.abs(d) > 1) window.scrollBy(0, d); }
  }
  function cssId(v) { return window.CSS && CSS.escape ? CSS.escape(v) : v; }
  function toggle(ext, scroll) {
    openExt = openExt === ext ? null : ext;
    if (openExt) {
      // Inside a location card: open the card, and page down to it.
      var its = items(listed), i = its.findIndex(function (x) { return x.loc ? x.sites.some(function (s) { return s.ext === ext; }) : x.ext === ext; });
      if (i >= 0 && its[i].loc) openLoc = its[i].loc;
      if (i >= shown) shown = i + 1;
    }
    if (!scroll) keepAt('.site[data-ext="' + cssId(ext) + '"]', render); else render();
    var li = openExt && document.querySelector('.site[data-ext="' + cssId(openExt) + '"]');
    if (li) { var b = li.querySelector('button'); b.focus({ preventScroll: !scroll }); if (scroll) li.scrollIntoView({ block: 'start' }); }
  }
  // "Juntar por local": the sites of one location (station_areas.py: its
  // station area) become one card, where the first of them is in the result.
  // A location with a single site left after the filters stays a site card.
  function locOf(s) { var k = s.sa; return k && LOCS[k] ? k : null; }
  function items(list) {
    if (!F.group) return list;
    var out = [], at = {};
    list.forEach(function (s) {
      var k = locOf(s);
      if (!k) { out.push(s); return; }
      if (at[k] == null) { at[k] = out.length; out.push({ loc: k, sites: [] }); }
      out[at[k]].sites.push(s);
    });
    return out.map(function (x) { return x.loc && x.sites.length < 2 ? x.sites[0] : x; });
  }
  // A location without a name goes by its city.
  function locName(L) { return L.n || [L.a, L.c].filter(Boolean).join(', ') || t('locSa'); }
  function zoneRow(list) {
    var ps = [].concat.apply([], list.map(pts));
    if (!P) return el('span', { class: 'st' }, list.reduce(function (n, s) { return n + (s.npts || 0); }, 0) + ' ' + t('sockets'));
    var free = ps.filter(function (p) { return p.status === 'available'; }).length;
    return [el('span', { class: 'sockets', 'aria-hidden': 'true' }, ps.slice(0, 24).map(function (p) { return N.status(p.status, false); })),
      el('b', null, t('freeOf', { a: free, n: ps.length }))];
  }
  function inLocCard(s) { return card(s, true); }
  // A site opened on its own (a search by its code, ?posto=, /posto-….html)
  // names its location and lists the location's sites as one row of buttons, to
  // jump between them, plus the whole location's card. Built from every site,
  // not from the result: the search that opened this site hides the others.
  var MATES_MAX = 12;
  function locMates(d, s) {
    var k = locOf(s), L = k && LOCS[k];
    if (!L) return;
    var all = S.filter(function (y) { return locOf(y) === k; })
      .sort(function (a, b) { return a.ext.localeCompare(b.ext, undefined, { numeric: true }); });
    if (all.length < 2) return;
    var at = all.indexOf(s), from = Math.max(0, Math.min(at - Math.floor(MATES_MAX / 2), all.length - MATES_MAX));
    var some = all.slice(from, from + MATES_MAX), rest = all.length - some.length;
    d.appendChild(el('div', { class: 'mates' },
      el('p', null, el('b', null, t('mHere')), ' ' + locName(L) + ' (' + t('mN', { n: all.length }) + ')'),
      el('ul', { class: 'chips' }, some.map(function (y) {
        var list = P ? pts(y) : [], me = y === s;
        return el('li', null, el('button', { type: 'button', class: 'btn mate', 'aria-current': me ? 'true' : null,
          onclick: me ? null : function () { openPosto(y); } },
          y.ext, list.length ? el('small', null, t('mFree', { a: freeCount(y), n: list.length })) : null));
      }).concat(rest ? [el('li', { class: 'muted small' }, t('mMore', { n: rest }))] : [])),
      el('button', { type: 'button', class: 'btn', onclick: function () {
        F.q = ''; $('q').value = ''; filter(); showLoc(k);
      } }, t('mAll'))));
  }
  // Open one site alone, as ?posto= does: its code in the search box, and its
  // life cycle joins the filter. A filter that would still hide it (free only,
  // fast, an operator) is cleared, or the jump would land on nothing.
  function openPosto(hit) {
    var lc = life(hit);
    if (F.life.length && F.life.indexOf(lc) < 0) { F.life = F.life.concat([lc]); options(); }
    F.q = hit.ext; $('q').value = hit.ext; filter();
    if (result.indexOf(hit) < 0) {
      var g = F.group; F = fresh(); F.group = g; F.q = hit.ext;
      if (F.life.indexOf(lc) < 0) F.life.push(lc);
      document.querySelectorAll('[data-f]').forEach(function (b) { b.setAttribute('aria-pressed', String(!!F[b.getAttribute('data-f')])); });
      options(); filter();
    }
    if (!inView(hit)) dirty = false;
    openExt = null; toggle(hit.ext, true);
  }
  // One location's card, as ?local= opens it: the map frames the location and
  // the list follows it, so the card is near the top.
  function showLoc(k) {
    if (!F.group) { F.group = true; var gb = document.querySelector('[data-f="group"]'); if (gb) gb.setAttribute('aria-pressed', 'true'); filter(); }
    var mem = S.filter(function (s) { return locOf(s) === k; });
    if (mem.length) {
      var lo = mem.map(function (s) { return s.lon; }), la = mem.map(function (s) { return s.lat; }), pad = 0.006;
      view = [Math.min.apply(null, lo) - pad, Math.min.apply(null, la) - pad, Math.max.apply(null, lo) + pad, Math.max.apply(null, la) + pad];
      dirty = true;
    }
    pickLoc(k);
  }
  function locCard(x) {
    var L = LOCS[x.loc], open = openLoc === x.loc, id = 'l-' + x.loc.replace(/[^\w-]/g, '_');
    var kw = Math.max.apply(null, x.sites.map(function (s) { return s.kw || 0; }));
    var ops = Array.from(new Set(x.sites.map(function (s) { return s.op; }).filter(Boolean)));
    var d0 = here ? Math.min.apply(null, x.sites.map(function (s) { return s._d; })) : null;
    var btn = el('button', { type: 'button', 'aria-expanded': String(open), 'aria-controls': id, onclick: function () { openLoc = open ? null : x.loc; keepAt('.site.loc[data-loc="' + cssId(x.loc) + '"]', render); } },
      el('span', { class: 'nm' }, locName(L)),
      el('span', { class: 'kw', title: t('upTo') }, kw ? N.nf(kw, 1) + ' kW' : '—', distTag(d0)),
      el('span', { class: 'where' }, [L.n ? L.c : null, ops.join(' · ')].filter(Boolean).join(', ')),
      el('span', { class: 'line zone' }, zoneRow(x.sites)),
      el('span', { class: 'line' }, x.sites.every(function (s) { return s.slow; }) ? SL.tag() : null,
        el('span', { class: 'more' }, t(open ? 'locHide' : 'locShow', { n: x.sites.length }))));
    var li = el('li', { class: 'site loc' + (open ? ' sel' : ''), 'data-loc': x.loc }, btn);
    if (open) {
      var d = el('div', { class: 'detail', id: id });
      var ll = L.lat + ',' + L.lon;
      // Directions first: the reason most people open a location.
      d.appendChild(el('div', { class: 'actions actions-top' },
        el('a', { class: 'btn primary', href: 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(ll), rel: 'noopener noreferrer', target: '_blank' }, t('directions')),
        /^(node|way|relation)\/\d+$/.test(L.osm || '') ? el('a', { class: 'btn', href: 'https://www.openstreetmap.org/' + L.osm, rel: 'noopener noreferrer', target: '_blank' }, t('loSee')) : null,
        shareBtn(locPath(x.loc), locName(L), d)));
      locOps(d, x);
      d.appendChild(locPhotoBox(x.loc, false));
      d.appendChild(el('ul', { class: 'sites' }, x.sites.map(inLocCard)));
      if (L.st) d.appendChild(el('p', { class: 'small muted' }, t('locStalls', { n: L.st })));
      if (P && window.NAP_USO) { var uso = window.NAP_USO.locSection(x.loc, x.sites, pts); if (uso) d.appendChild(uso); }
      locNear(d, x, L);
      li.appendChild(d);
    }
    return li;
  }
  // The operators of a location, one row per operator and current: what each
  // runs there and what its fee costs. Only the operator fee (N.prices `opc`)
  // goes in the fee columns; a single price outside MOBI.E or a NAP-only value is
  // another kind of price (price_kinds.py) and is named, never priced beside it.
  var HOUR_KW = { AC: 11, DC: 50 };
  function current(p) { return /CCS|CHAdeMO|MCS/i.test(p.connectors || '') ? 'DC' : 'AC'; }
  function locOps(d, x) {
    var rows = {}, order = [];
    x.sites.forEach(function (s) {
      if (s.lc) return;   // planned or being built: no sockets to count yet
      var list = P ? pts(s) : [];
      var add = function (cur) {
        var k = (s.op || '—') + '|' + cur;
        if (!rows[k]) { rows[k] = { op: s.op || '—', cur: cur, sites: {}, n: 0, free: 0, kw: 0, fees: {}, hour: [], direct: 0, napfee: 0 }; order.push(k); }
        return rows[k];
      };
      if (!list.length) { var r0 = add(s.conns.some(function (c) { return /CCS|CHAdeMO|MCS/i.test(c); }) ? 'DC' : 'AC'); r0.sites[s.ext] = 1; r0.n += s.npts || 0; r0.kw = Math.max(r0.kw, s.kw || 0); return; }
      list.forEach(function (p) {
        var r = add(current(p)), pk = N.prices(p);
        r.sites[s.ext] = 1; r.n++; if (p.status === 'available') r.free++;
        r.kw = Math.max(r.kw, p.kw || 0);
        if (pk.opc) {
          r.fees[N.priceText(pk.opc, 3)] = 1;
          var kw = Math.min(p.kw || HOUR_KW[r.cur], HOUR_KW[r.cur]), c = N.sessionCost(pk.opc, kw, kw);
          if (c != null) r.hour.push(c);
        } else if (pk.direct) r.direct++;
        else if (pk.napfee) r.napfee++;
      });
    });
    if (!order.length) return;
    order.sort(function (a, b) { return rows[b].kw - rows[a].kw || rows[b].n - rows[a].n; });
    var body = order.map(function (k) {
      var r = rows[k], fees = Object.keys(r.fees), hr = r.hour;
      var fee = fees.length === 1 ? fees[0] : fees.length ? t('loFees', { n: fees.length }) : r.direct ? t('loDirect') : r.napfee ? t('loNapfee') : '—';
      var lo = hr.length ? Math.min.apply(null, hr) : null, hi = hr.length ? Math.max.apply(null, hr) : null;
      return el('tr', null, el('td', { class: 'l' }, r.op, el('small', { class: 'muted' }, ' ' + r.cur)),
        el('td', null, N.nf(Object.keys(r.sites).length)),
        el('td', null, P ? r.free + '/' + r.n : N.nf(r.n)),
        el('td', null, r.kw ? N.nf(r.kw, 1) : '—'),
        el('td', { class: 'l' }, fee),
        el('td', null, lo == null ? '—' : lo === hi ? N.eur(lo) + ' €' : N.eur(lo) + '–' + N.eur(hi) + ' €'));
    });
    d.appendChild(el('div', { class: 'scroll', tabindex: '0', role: 'group', 'aria-label': t('loOps') },
      el('table', null, el('caption', null, t('loOps')),
        el('thead', null, el('tr', null, ['loOp', 'loSites', 'loFree', 'loKw', 'loFee', 'loHour'].map(function (k) {
          return el('th', { scope: 'col', class: k === 'loOp' || k === 'loFee' ? 'l' : null }, t(k)); }))),
        el('tbody', null, body))));
    if (order.some(function (k) { return rows[k].hour.length; })) d.appendChild(el('p', { class: 'small muted' }, t('loHourNote', { ac: HOUR_KW.AC, dc: HOUR_KW.DC })));
  }
  // Other locations and sites of the result within a kilometre, nearest first.
  // Picking one moves the map to it and lets the list follow the map, so its
  // card is near the top, never thousands of cards down a country-wide list.
  var NEAR_M = 1000;
  function locNear(d, x, L) {
    var mine = {};
    x.sites.forEach(function (s) { mine[s.ext] = 1; });
    var near = items(result).map(function (y) {
      if (y.loc === x.loc || (!y.loc && mine[y.ext])) return null;
      var Y = y.loc ? LOCS[y.loc] : y, m = Math.round(1000 * dist(L, Y));
      return m <= NEAR_M ? { y: y, Y: Y, m: m } : null;
    }).filter(Boolean).sort(function (a, b) { return a.m - b.m; }).slice(0, 6);
    if (!near.length) return;
    d.appendChild(el('h3', { class: 'zh' }, t('loNear')));
    d.appendChild(el('ul', { class: 'near' }, near.map(function (n) {
      var y = n.y, label = y.loc ? t('loNearLoc', { n: locName(n.Y), k: y.sites.length, m: N.nf(n.m) })
        : t('loNearSite', { n: [y.name && y.name !== y.ext ? y.name : y.ext, y.op].filter(Boolean).join(', '), m: N.nf(n.m) });
      return el('li', null, el('button', { class: 'linkbtn', type: 'button', onclick: function () {
        var w = (view[2] - view[0]) / 2, h = (view[3] - view[1]) / 2;
        view = [n.Y.lon - w, n.Y.lat - h, n.Y.lon + w, n.Y.lat + h]; dirty = true;
        if (y.loc) pickLoc(y.loc); else { openLoc = null; toggle(y.ext, true); }
      } }, label));
    })));
  }
  function hideSheet() {
    sheetState = null;
    var box = $('mapSheet');
    if (box) { N.clear(box); box.hidden = true; }
  }
  function showSiteSheet(s) {
    var box = $('mapSheet');
    if (!box || !s) return;
    sheetState = { kind: 'site', id: s.ext };
    openExt = s.ext; openLoc = null;
    syncOpen();
    drawMap();
    if (gl) glSync();
    var title = s.name && s.name !== s.ext ? s.name : s.ext;
    var sub = [s.ext, s.city, s.op].filter(Boolean).join(' · ') + (here && s._d != null ? ' (' + t('km', { d: N.nf(s._d, s._d < 10 ? 1 : 0) }) + ')' : '');
    var ll = s.lat + ',' + s.lon;
    N.clear(box).appendChild(el('div', { class: 'mapsheet-head' },
      el('div', null, el('h3', null, title), el('p', { class: 'small muted' }, sub)),
      el('button', { type: 'button', class: 'btn sm mapsheet-close', 'aria-label': t('closeSheet'), onclick: hideSheet }, '×')));
    box.appendChild(el('div', { class: 'mapsheet-meta' },
      socketRow(s),
      el('b', null, s.kw ? N.nf(s.kw, 1) + ' kW' : '—')));
    if (s.slow) box.appendChild(el('p', { class: 'slowline' }, SL.tag(), ' ', t('slSheet')));
    var pb = cardPriceBadges(s);
    if (pb) box.appendChild(el('p', { class: 'small muted' }, pb));
    box.appendChild(el('div', { class: 'actions' },
      el('button', { type: 'button', class: 'btn primary', onclick: function () { hideSheet(); openExt = null; setView('list', true); toggle(s.ext, true); } }, t('seeDetail')),
      el('a', { class: 'btn', href: 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(ll), rel: 'noopener noreferrer', target: '_blank' }, t('directions'))));
    box.hidden = false;
  }
  function showLocSheet(k) {
    var box = $('mapSheet'), L = LOCS[k];
    if (!box || !L) return;
    var sites = listed.filter(function (s) { return locOf(s) === k; });
    if (sites.length <= 1) { if (sites[0]) showSiteSheet(sites[0]); else hideSheet(); return; }
    sheetState = { kind: 'loc', id: k };
    openExt = null; openLoc = k;
    syncOpen();
    drawMap();
    if (gl) glSync();
    var cnt = locCounts(sites), free = cnt.by.available || 0;
    N.clear(box).appendChild(el('div', { class: 'mapsheet-head' },
      el('div', null, el('h3', null, locName(L)), el('p', { class: 'small muted' }, t('mN', { n: sites.length }) + ' · ' + t('mFree', { a: N.nf(free), n: N.nf(cnt.n) }))),
      el('button', { type: 'button', class: 'btn sm mapsheet-close', 'aria-label': t('closeSheet'), onclick: hideSheet }, '×')));
    box.appendChild(el('div', { class: 'actions' },
      el('button', { type: 'button', class: 'btn primary', onclick: function () {
        hideSheet();
        setView('list', true);
        showLoc(k);
      } }, t('seeDetail'))));
    box.hidden = false;
  }
  function syncSheet() {
    if (!sheetState) return;
    if (!isPhone() || $('mapbox').hidden) { hideSheet(); return; }
    // The sheet is rebuilt: the keyboard stays on the control it was on.
    var ctls = function () { return Array.from($('mapSheet').querySelectorAll('button, a')); }, at = ctls().indexOf(document.activeElement);
    if (sheetState.kind === 'site') {
      var hit = listed.find(function (s) { return s.ext === sheetState.id; });
      if (hit) showSiteSheet(hit); else hideSheet();
    } else if (sheetState.kind === 'loc') {
      var hasLoc = listed.some(function (s) { return locOf(s) === sheetState.id; });
      if (hasLoc) showLocSheet(sheetState.id); else hideSheet();
    }
    var same = at < 0 ? null : ctls()[at];
    if (same) same.focus({ preventScroll: true });
  }
  // The count on screen follows every keystroke; a screen reader hears it from
  // #countSay, and only once the typing stops (or at Enter / leaving the box).
  var sayT, sayAgain = false;
  function sayCount(now) {
    clearTimeout(sayT);
    sayT = setTimeout(function () {
      var say = $('countSay'), text = $('count').textContent;
      var again = sayAgain;
      sayAgain = false;
      if (say.textContent !== text) say.textContent = text;
      // A new search with the same count is still an answer: blank, then restore.
      else if (again) { say.textContent = ''; sayT = setTimeout(function () { say.textContent = text; }, 100); }
    }, now ? 0 : 1200);
  }
  function render() {
    listed = byMap() ? result.filter(inView) : result;
    var n = listed.length;
    $('count').textContent = n ? t(n === 1 ? 'count1' : 'countN', { n: N.nf(n) }) + (byMap() ? t('inView') : '') + (here ? t('countNear') : '') : t('none');
    sayCount(document.activeElement !== $('q'));
    $('allRes').hidden = !byMap();
    $('emptyReset').hidden = n > 0 || !filterCount();
    if ($('fApply')) $('fApply').textContent = n ? t('fApply', { n: t(n === 1 ? 'count1' : 'countN', { n: N.nf(n) }) }) : t('fApplyNone');
    if ($('useArea')) $('useArea').hidden = !(dirty && here && !mapArea);
    updateReset();
    if (openExt || openLoc || dirty) showAll = true;
    var start = !showAll && !filterCount();
    $('start').hidden = !start; $('sites').hidden = start;
    var ul = N.clear($('sites')), its = items(listed);
    // An open location stays listed when the list is redone (live status, filters).
    if (openLoc) { var oi = its.findIndex(function (x) { return x.loc === openLoc; }); if (oi >= shown && oi < shown + 3 * PAGE) shown = oi + 1; }
    its.slice(0, shown).forEach(function (x) { ul.appendChild(x.loc ? locCard(x) : card(x)); });
    $('moreBtn').hidden = start || shown >= its.length;
    drawMap();
    syncSheet();
    syncOpen();
  }
  var vt;
  function viewMoved() {
    dirty = true;
    clearTimeout(vt);
    vt = setTimeout(function () {
      if (here && !mapArea) {
        if ($('useArea')) $('useArea').hidden = false;
        drawMap();
        return;
      }
      shown = PAGE;
      openExt = openExt && result.some(function (s) { return s.ext === openExt && inView(s); }) ? openExt : null;
      render();
    }, 150);
  }

  // ---- map ----
  var VIEWS = { mainland: [-9.75, 36.85, -6.0, 42.25], madeira: [-17.4, 32.35, -16.15, 33.2], azores: [-31.5, 36.8, -24.8, 39.85] };
  var view = VIEWS.mainland.slice();
  function colors() {
    var cs = getComputedStyle(document.documentElement), o = {};
    N.STATUSES.forEach(function (s) { o[s] = cs.getPropertyValue('--s-' + s).trim(); });
    o.land = cs.getPropertyValue('--card').trim(); o.line = cs.getPropertyValue('--muted').trim(); o.sel = cs.getPropertyValue('--ink').trim(); o.fg = cs.getPropertyValue('--fg').trim(); o.slow = cs.getPropertyValue('--slow').trim();
    return o;
  }
  function proj(cv) {
    var k = Math.cos(((view[1] + view[3]) / 2) * Math.PI / 180);
    var w = (view[2] - view[0]) * k, h = view[3] - view[1], sc = Math.min(cv.width / w, cv.height / h);
    var ox = (cv.width - w * sc) / 2, oy = (cv.height - h * sc) / 2;
    return { x: function (lon) { return ox + (lon - view[0]) * k * sc; }, y: function (lat) { return oy + (view[3] - lat) * sc; }, sc: sc, k: k };
  }
  // A slow motorway stop: the hourglass of its tag, with its status in the corner.
  var HOURGLASS = new Path2D(SL.GLASS);
  function slowMark(g, x, y, R, st, c) {
    var b = R * 0.42, d = R * 0.78;
    glass(g, x, y, R, c);
    g.fillStyle = c.land; g.beginPath(); g.arc(x + d, y + d, b + 2, 0, 6.3); g.fill();
    mark(g, x + d, y + d, b, st, c);
  }
  function glass(g, x, y, R, c) {
    var k = R * 1.1 / 24;
    g.fillStyle = c.land; g.beginPath(); g.arc(x, y, R + 1.5, 0, 6.3); g.fill();
    g.fillStyle = c.slow; g.beginPath(); g.arc(x, y, R, 0, 6.3); g.fill();
    g.save(); g.translate(x - 12 * k, y - 12 * k); g.scale(k, k); g.lineWidth = 2.6; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = c.land; g.stroke(HOURGLASS); g.restore();
  }
  function mark(g, x, y, r, st, c) {
    g.fillStyle = c[st] || c.unknown; g.strokeStyle = c[st] || c.unknown; g.beginPath();
    if (st === 'charging' || st === 'shared') g.rect(x - r, y - r, 2 * r, 2 * r);
    else if (st === 'outOfOrder' || st === 'inoperative') { g.moveTo(x, y - r * 1.2); g.lineTo(x + r * 1.2, y + r); g.lineTo(x - r * 1.2, y + r); g.closePath(); }
    else g.arc(x, y, r, 0, 6.3);
    if (st === 'unknown' || st === 'planned') { g.lineWidth = 2; g.stroke(); } else g.fill();
  }
  // Location markers ("Juntar por local"): a location with two or more sites in
  // the result is one circle, its number the sockets and its ring their status
  // (the legend's colours, each arc as long as its share), until zooming in sets
  // its sites apart: LOC_SPLIT canvas px from the location's point on the simple
  // map, LOC_Z on the detailed one (mapa.mjs). Tapping one opens its card.
  var LOC_SPLIT = 56, marks = [];
  function groups() { return F.group ? items(result).filter(function (x) { return x.loc; }) : []; }
  function known(st) { return N.STATUSES.indexOf(st) >= 0 ? st : 'unknown'; }
  function locCounts(sites) {
    var by = {}, n = 0;
    sites.forEach(function (s) {
      var list = P && !s.lc ? pts(s) : [];
      if (list.length) list.forEach(function (p) { var k = known(p.status); by[k] = (by[k] || 0) + 1; n++; });
      else { var k = s.lc ? 'planned' : known(s.status), m = s.npts || 1; by[k] = (by[k] || 0) + m; n += m; }
    });
    return { n: n, by: by, slow: sites.every(function (s) { return s.slow; }) };
  }
  function locMark(g, x, y, R, cnt, c, fam) {
    var a = -Math.PI / 2, w = Math.max(3, R * 0.3);
    g.save();
    g.fillStyle = c.land; g.beginPath(); g.arc(x, y, R, 0, 6.3); g.fill();
    g.lineWidth = w;
    N.STATUSES.forEach(function (st) {
      var k = cnt.by[st]; if (!k) return;
      var b = a + 2 * Math.PI * k / cnt.n;
      g.strokeStyle = c[st] || c.unknown; g.beginPath(); g.arc(x, y, R - w / 2, a, b); g.stroke(); a = b;
    });
    var txt = cnt.n > 999 ? '999+' : String(cnt.n);
    g.fillStyle = c.fg; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.font = '800 ' + Math.round(R * (txt.length > 2 ? 0.62 : 0.85)) + 'px ' + fam;
    g.fillText(txt, x, y + R * 0.06);
    g.restore();
    if (cnt.slow) glass(g, x + R * 0.64, y - R * 0.64, R * 0.4, c);
  }
  // The detailed map's image for a marker: its id is everything it shows.
  function locImg(cnt) {
    return 'loc|' + (dark() ? 'd' : 'l') + '|' + cnt.n + '|' + N.STATUSES.filter(function (st) { return cnt.by[st]; }).map(function (st) { return st + ':' + cnt.by[st]; }).join(',') + (cnt.slow ? '|slow' : '');
  }
  function locIcon(id, px) {
    var f = id.split('|'), cnt = { n: +f[2], by: {}, slow: f[4] === 'slow' };
    (f[3] || '').split(',').forEach(function (kv) { var q = kv.split(':'); if (q[1]) cnt.by[q[0]] = +q[1]; });
    var cv = document.createElement('canvas'), g;
    cv.width = cv.height = px; g = cv.getContext('2d');
    var c = colors();
    g.fillStyle = c.sel; g.beginPath(); g.arc(px / 2, px / 2, px / 2 - 1, 0, 6.3); g.fill();
    locMark(g, px / 2, px / 2, px / 2 - 3, cnt, c, getComputedStyle(document.body).fontFamily);
    return g.getImageData(0, 0, px, px);
  }
  function pickLoc(k) {
    if (isPhone() && !$('mapbox').hidden) { showLocSheet(k); return; }
    openExt = null; openLoc = k; setView('list');
    var its = items(listed), i = its.findIndex(function (x) { return x.loc === k; });
    // The list follows the view: with one of its sites left in it, that site is a plain card.
    if (i < 0) { var one = listed.filter(function (s) { return locOf(s) === k; })[0]; if (one) toggle(one.ext, true); return; }
    if (i >= shown) shown = i + 1;
    render();
    var li = document.querySelector('.site.loc[data-loc="' + (window.CSS && CSS.escape ? CSS.escape(k) : k) + '"]');
    if (li) { li.querySelector('button').focus({ preventScroll: true }); li.scrollIntoView({ block: 'start' }); }
  }
  // Reference layer: OSM roads and place names from site/data/basemap.json (same origin, loaded
  // only when the map is first drawn). Roads thicken in as you zoom; names are placed greedily so
  // they never overlap, most important first (cities, then towns, villages, suburbs).
  var basemap = null, baseLoading = false;
  var ROAD_AT = [6.5, 3.2, 1.3], ROAD_W = [2.6, 2.1, 1.5];   // [class]: visible below this many degrees of latitude
  var PLACE_AT = [6.5, 2.4, 0.7, 0.22], PLACE_PX = [24, 21, 18, 17];
  function loadBasemap() {
    baseLoading = true;
    N.load('basemap').then(function (b) {
      var roads = b.roads.map(function (r) {
        var f = r[1], x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
        for (var i = 0; i < f.length; i += 2) { x0 = Math.min(x0, f[i]); x1 = Math.max(x1, f[i]); y0 = Math.min(y0, f[i + 1]); y1 = Math.max(y1, f[i + 1]); }
        return { c: r[0], f: f, b: [x0, y0, x1, y1] };
      });
      basemap = { roads: roads, places: b.places }; drawMap();
    }).catch(function () { baseLoading = false; basemap = { roads: [], places: [] }; });
  }
  function drawBase(g, c, p, cv) {
    var span = view[3] - view[1], i;
    g.save(); g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = c.line; g.globalAlpha = 0.85;
    for (var cl = 2; cl >= 0; cl--) {
      if (span > ROAD_AT[cl]) continue;
      g.lineWidth = ROAD_W[cl]; g.beginPath();
      basemap.roads.forEach(function (r) {
        if (r.c !== cl || r.b[2] < view[0] || r.b[0] > view[2] || r.b[3] < view[1] || r.b[1] > view[3]) return;
        for (var j = 0; j < r.f.length; j += 2) { if (j) g.lineTo(p.x(r.f[j]), p.y(r.f[j + 1])); else g.moveTo(p.x(r.f[0]), p.y(r.f[1])); }
      });
      g.stroke();
    }
    g.restore();
    var fam = getComputedStyle(document.body).fontFamily, placed = [], n = 0;
    g.save(); g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = c.land; g.lineWidth = 5;
    for (i = 0; i < basemap.places.length && n < 140; i++) {
      var q = basemap.places[i], k = q[3];
      if (span > PLACE_AT[k] || q[1] < view[0] || q[1] > view[2] || q[2] < view[1] || q[2] > view[3]) continue;
      var x = p.x(q[1]), y = p.y(q[2]);
      g.font = (k < 2 ? '700 ' : '600 ') + PLACE_PX[k] + 'px ' + fam;
      var w = g.measureText(q[0]).width + 10, h = PLACE_PX[k] + 2, bx = x - 4, by = y - h / 2;
      if (placed.some(function (o) { return bx < o[0] + o[2] && bx + w > o[0] && by < o[1] + o[3] && by + h > o[1]; })) continue;
      placed.push([bx, by, w, h]); n++;
      g.fillStyle = c.fg; g.globalAlpha = 0.75; g.beginPath(); g.arc(x, y, k < 2 ? 3.5 : 2.5, 0, 6.3); g.fill();
      g.globalAlpha = 0.9; g.strokeText(q[0], x + 7, y); g.fillText(q[0], x + 7, y);
    }
    g.restore();
    g.save(); g.font = '600 14px ' + fam; g.textAlign = 'right'; g.textBaseline = 'bottom'; g.fillStyle = c.line; g.strokeStyle = c.land; g.lineWidth = 4; g.lineJoin = 'round';
    g.strokeText('© OpenStreetMap', cv.width - 8, cv.height - 6); g.fillText('© OpenStreetMap', cv.width - 8, cv.height - 6);
    g.restore();
  }
  function drawMap() {
    if (gl) { glSync(); return; }
    var cv = $('map');
    if (!cv || $('mapbox').hidden && !window.matchMedia('(min-width: 980px)').matches) return;
    var g = cv.getContext('2d'), c = colors(), p = proj(cv);
    g.clearRect(0, 0, cv.width, cv.height);
    if (outline) {
      g.fillStyle = c.land; g.strokeStyle = c.line; g.lineWidth = 1.5;
      Object.keys(outline).forEach(function (rg) { (outline[rg] || []).forEach(function (ring) {
        g.beginPath(); ring.forEach(function (q, i) { if (i) g.lineTo(p.x(q[0]), p.y(q[1])); else g.moveTo(p.x(q[0]), p.y(q[1])); });
        g.closePath(); g.fill(); g.globalAlpha = 0.4; g.stroke(); g.globalAlpha = 1; }); });
    }
    if (!basemap && !baseLoading) loadBasemap();
    if (basemap) drawBase(g, c, p, cv);
    var r = Math.max(3.5, Math.min(9, p.sc / 260)), R = Math.round(Math.max(15, r * 2.4)), Rs = Math.max(9, r * 1.9), slow = [];
    var sel = null, inLoc = {}, locs = [], fam = getComputedStyle(document.body).fontFamily;
    marks = [];
    groups().forEach(function (x) {
      var L = LOCS[x.loc], lx = p.x(L.lon), ly = p.y(L.lat);
      if (x.sites.some(function (s) { var dx = p.x(s.lon) - lx, dy = p.y(s.lat) - ly; return dx * dx + dy * dy > LOC_SPLIT * LOC_SPLIT; })) return;
      // A marker off the view hides nothing: its sites near the edge stay dots.
      if (L.lon < view[0] || L.lon > view[2] || L.lat < view[1] || L.lat > view[3]) return;
      x.sites.forEach(function (s) { inLoc[s.ext] = true; });
      locs.push({ x: lx, y: ly, loc: x.loc, R: R, cnt: locCounts(x.sites), on: openLoc === x.loc || x.sites.some(function (s) { return s.ext === openExt; }) });
    });
    result.forEach(function (s) {
      if (inLoc[s.ext] || s.lon < view[0] || s.lon > view[2] || s.lat < view[1] || s.lat > view[3]) return;
      marks.push({ x: p.x(s.lon), y: p.y(s.lat), ext: s.ext, R: s.slow ? Rs : r });
      if (s.ext === openExt) { sel = s; return; }
      if (s.slow) slow.push(s); else mark(g, p.x(s.lon), p.y(s.lat), r, s.status, c);
    });
    slow.forEach(function (s) { slowMark(g, p.x(s.lon), p.y(s.lat), Rs, s.status, c); });
    locs.forEach(function (m) {
      if (m.on) { g.lineWidth = 4; g.strokeStyle = c.sel; g.beginPath(); g.arc(m.x, m.y, m.R + 6, 0, 6.3); g.stroke(); }
      locMark(g, m.x, m.y, m.R, m.cnt, c, fam); marks.push(m);
    });
    if (sel) { g.lineWidth = 4; g.strokeStyle = c.sel; g.beginPath(); g.arc(p.x(sel.lon), p.y(sel.lat), (sel.slow ? Rs + 2 : r) + 7, 0, 6.3); g.stroke();
      if (sel.slow) slowMark(g, p.x(sel.lon), p.y(sel.lat), Rs + 2, sel.status, c); else mark(g, p.x(sel.lon), p.y(sel.lat), r + 2, sel.status, c); }
    if (here) { g.fillStyle = c.sel; g.beginPath(); g.arc(p.x(here.lon), p.y(here.lat), 7, 0, 6.3); g.fill(); g.lineWidth = 3; g.strokeStyle = c.land; g.stroke(); }
  }
  // "Mapa detalhado" (mapa.mjs): streets from our own basemap, loaded only on
  // demand (MapLibre is ~1.7 MB). It takes over the canvas's place, shows the
  // same result set and drives the same `view`, so the list follows it too.
  var gl = null, glBusy = false, glView = null, glLast = null;
  function dark() {
    var th = document.documentElement.getAttribute('data-theme');
    return th ? th === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
  }
  function glIcon(id, px) {
    var cv = document.createElement('canvas'), g, c = colors(), halo = {}, st = id.replace('+slow', '');
    if (st !== id) px = Math.round(px * 1.5);
    cv.width = cv.height = px; g = cv.getContext('2d');
    if (st !== id) { slowMark(g, px / 2, px / 2, px * 0.34, st, c); return g.getImageData(0, 0, px, px); }
    Object.keys(c).forEach(function (k) { halo[k] = c.land; });
    mark(g, px / 2, px / 2, px * 0.38, st === 'unknown' || st === 'planned' ? 'available' : st, halo);
    mark(g, px / 2, px / 2, px * 0.28, st, c);
    return g.getImageData(0, 0, px, px);
  }
  function glSync() {
    // Panning re-renders the list, not the sites: only new data is sent to the map.
    var key = [result, result.length, openExt, here && here.lat, here && here.lon, liveRes, F.group, P];
    if (!glLast || key.some(function (v, i) { return v !== glLast[i]; })) {
      glLast = key; gl.update({ sites: result, groups: glGroups(), selected: openExt, here: here });
    }
    // `view` moved by something else (a region, "Perto de mim", a reset): follow it.
    if (glView && view.join() !== glView.join()) { glView = view.slice(); gl.fit(view); }
  }
  function glGroups() {
    return groups().map(function (x) {
      var L = LOCS[x.loc];
      return { key: x.loc, lon: L.lon, lat: L.lat, img: locImg(locCounts(x.sites)), exts: x.sites.map(function (s) { return s.ext; }) };
    });
  }
  function glShow(on) {
    $('map').hidden = on; $('mapgl').hidden = !on;
    $('mDetail').setAttribute('aria-pressed', String(on));
  }
  // "Rede elétrica": OSM's power grid over the detailed map (mapa.mjs). It only
  // exists there, so pressing it on the simple map opens the detailed one with it on.
  var grid = false, gridKv = null;
  function tk(k, d) { var s = t(k); return s === k ? d : s; }
  function gridShow(on) {
    grid = on;
    $('mGrid').setAttribute('aria-pressed', String(on));
    var box = N.clear($('gridLegend'));
    box.hidden = !(on && gridKv);
    if (box.hidden) return;
    var ul = el('ul', { class: 'legend' });
    gridKv.forEach(function (b) {
      var sw = el('span', { class: 'gridsw', 'aria-hidden': 'true' });
      sw.style.backgroundColor = b[1];
      ul.appendChild(el('li', null, sw, b[2] || t('grLow')));
    });
    box.appendChild(ul);
    box.appendChild(el('p', { class: 'small muted' }, t('grNote')));
  }
  // No power tiles published: the button stays off for good, and the note sits
  // above the map (under it, a phone never sees why nothing happened).
  function gridMissing() {
    gridShow(false);
    $('mGrid').disabled = true; $('mGrid').title = t('grNone');
    var note = $('mapNote'); note.textContent = t('grNone'); note.hidden = false;
  }
  // A power feature's popup. OSM text, so text nodes only (el()).
  function gridInfo(p) {
    var kind = p.k === 'substation' ? tk('grSub_' + p.sub, t('grSub')) : p.k === 'plant' ? t('grPlant') : p.k === 'cable' ? t('grCable') : t('grLine');
    var codes = [p.ref, p.nat_ref].filter(function (c, i, a) { return c && a.indexOf(c) === i; }).join(' · ');
    var dl = el('dl');
    [[t('grV'), p.v], [t('grOp'), p.op], [t('grRef'), codes], [t('grRating'), p.rating], [t('grLoad'), p.load],
      [t('grCons'), p.cons], [t('grCirc'), p.circ], [t('grSrc'), p.src && tk('grSrc_' + p.src, p.src)]].forEach(function (r) {
      if (r[1] != null && r[1] !== '') { dl.appendChild(el('dt', null, r[0])); dl.appendChild(el('dd', null, String(r[1]))); }
    });
    var m = /^([nwr])(\d+)$/.exec(p.id || ''), type = m && { n: 'node', w: 'way', r: 'relation' }[m[1]];
    return el('div', { class: 'gridinfo' },
      el('b', null, p.name || kind), p.name ? el('div', { class: 'small' }, kind) : null, dl,
      m ? el('a', { href: 'https://www.openstreetmap.org/' + type + '/' + m[2], rel: 'noopener noreferrer', target: '_blank' }, t('grOsm')) : null);
  }
  function detailedOpen(at) {
    if (gl || glBusy) return;
    glBusy = true; glShow(true);
    var note = $('mapNote'); note.textContent = t('mLoading'); note.hidden = false;
    var statuses = N.STATUSES;
    import('./mapa.mjs').then(function (m) {
      gridKv = m.POWER_KV;
      return m.open({
        box: $('mapgl'), bounds: at ? undefined : view, center: at ? [at.lon, at.lat] : undefined, zoom: at ? 17 : undefined,
        lang: N.lang(), dark: dark(), ink: colors().sel, statuses: statuses.concat(statuses.map(function (x) { return x + '+slow'; })), icon: glIcon,
        statusOf: function (s) { return (statuses.indexOf(s.status) >= 0 ? s.status : 'unknown') + (s.slow ? '+slow' : ''); },
        sites: result, groups: glGroups(), locIcon: locIcon, selected: openExt, here: here,
        onPick: function (ext) {
          if (isPhone() && !$('mapbox').hidden) {
            var hit = listed.find(function (s) { return s.ext === ext; }) || result.find(function (s) { return s.ext === ext; });
            if (hit) { showSiteSheet(hit); return; }
          }
          openExt = null; setView('list'); toggle(ext, true);
        },
        onPickLoc: pickLoc,
        onMove: function (b) { view = b.slice(); glView = b.slice(); viewMoved(); },
        power: grid, powerInfo: gridInfo
      });
    }).then(function (ctl) {
      gl = ctl; glBusy = false; glView = view.slice(); note.hidden = true;
      // grid may have been pressed (on or off) while the map loaded: apply it now.
      var ok = ctl.power(grid);
      if (grid && !ok) gridMissing(); else gridShow(grid);
    }).catch(function () {
      glBusy = false; glShow(false); gridShow(false); note.textContent = t('mFail'); drawMap();
    });
  }
  function detailedClose() {
    if (!gl) return;
    gridShow(false);
    view = gl.bounds(); gl.remove(); gl = null; glView = null; glLast = null;
    N.clear($('mapgl')); glShow(false); fitCanvas(); drawMap(); viewMoved();
  }
  // From a site's detail: the map, on that site, at street level.
  function detailedAt(s) {
    openExt = s.ext; setView('map');
    // On a phone the map is its own view, under the search: bring it up.
    if (!window.matchMedia('(min-width: 980px)').matches) $('mapbox').scrollIntoView({ block: 'start' });
    if (gl) { gl.fly([s.lon, s.lat], 17); glSync(); } else detailedOpen(s);
  }
  // «Expandir mapa»: the canvas bitmap follows its box (at 2x, as the default 880x1173 does for
  // ~440 CSS px, so dots and labels keep their size) and `view` grows to fill the new shape,
  // around the same centre: drawMap only draws inside `view`, and the list counts what is in it.
  function fitCanvas() {
    var cv = $('map'), b = cv.getBoundingClientRect(), wide = $('mapbox').parentNode.classList.contains('wide');
    if (!b.width) return;
    var w = wide ? Math.round(b.width * 2) : 880, h = wide ? Math.round(b.height * 2) : 1173;
    if (cv.width === w && cv.height === h) return;
    cv.width = w; cv.height = h;
    var p = proj(cv), ox = (w - (view[2] - view[0]) * p.k * p.sc) / 2, oy = (h - (view[3] - view[1]) * p.sc) / 2;
    view = [view[0] - ox / (p.k * p.sc), view[1] - oy / p.sc, view[2] + ox / (p.k * p.sc), view[3] + oy / p.sc];
    // Only a list already following the map re-filters: a resize is not the user moving the map.
    drawMap(); if (dirty) viewMoved();
  }
  function setWide(on) {
    $('mapbox').parentNode.classList.toggle('wide', on);
    $('mWide').setAttribute('aria-pressed', String(on));
    if (gl) gl.resize(); else fitCanvas();
  }
  function zoom(f, cx, cy, to) {
    var w = view[2] - view[0], h = view[3] - view[1];
    cx = cx == null ? view[0] + w / 2 : cx; cy = cy == null ? view[1] + h / 2 : cy;
    var nw = Math.min(12, Math.max(0.02, w * f)), nh = nw * h / w, rx = (cx - view[0]) / w, ry = (cy - view[1]) / h;
    view = [cx - nw * rx, cy - nh * ry, cx + nw * (1 - rx), cy + nh * (1 - ry)];
    if (to) {
      var cv = $('map'), p = proj(cv);
      var dlon = cx - (view[0] + (to.x - (cv.width - (view[2] - view[0]) * p.k * p.sc) / 2) / (p.k * p.sc));
      var dlat = cy - (view[3] - (to.y - (cv.height - (view[3] - view[1]) * p.sc) / 2) / p.sc);
      view = [view[0] + dlon, view[1] + dlat, view[2] + dlon, view[3] + dlat];
    }
    drawMap(); viewMoved();
  }
  function initMap() {
    // Drag, pinch, wheel and tap.
    var cv = $('map'), fingers = {}, drag = null, start = null, moved = false, raf = 0;
    var at = function (e) { var b = cv.getBoundingClientRect(); return { x: (e.clientX - b.left) * cv.width / b.width, y: (e.clientY - b.top) * cv.height / b.height }; };
    var geo = function (q) {
      var p = proj(cv);
      return [view[0] + (q.x - (cv.width - (view[2] - view[0]) * p.k * p.sc) / 2) / (p.k * p.sc),
        view[3] - (q.y - (cv.height - (view[3] - view[1]) * p.sc) / 2) / p.sc];
    };
    var draw = function () { if (!raf) raf = requestAnimationFrame(function () { raf = 0; drawMap(); }); };
    cv.addEventListener('pointerdown', function (e) {
      try { cv.setPointerCapture(e.pointerId); } catch (_) {}
      fingers[e.pointerId] = at(e);
      if (Object.keys(fingers).length === 1) { drag = start = fingers[e.pointerId]; moved = false; }
      else { drag = start = null; moved = true; }
    });
    cv.addEventListener('pointermove', function (e) {
      var q = at(e), a = fingers[e.pointerId];
      if (!a) return;
      var ids = Object.keys(fingers);
      if (ids.length > 1) {
        // Pinch: zoom around the old midpoint and move that point to the new midpoint.
        var other = fingers[ids.filter(function (k) { return +k !== e.pointerId; })[0]];
        var m0 = { x: (a.x + other.x) / 2, y: (a.y + other.y) / 2 };
        var m1 = { x: (q.x + other.x) / 2, y: (q.y + other.y) / 2 };
        var d0 = Math.hypot(a.x - other.x, a.y - other.y), d1 = Math.hypot(q.x - other.x, q.y - other.y);
        fingers[e.pointerId] = q;
        if (d0 > 0 && d1 > 0) { var c = geo(m0); zoom(d0 / d1, c[0], c[1], m1); }
        return;
      }
      if (!drag) { drag = q; fingers[e.pointerId] = q; return; }
      var p = proj(cv), dx = (q.x - drag.x) / (p.sc * p.k), dy = (q.y - drag.y) / p.sc;
      if (start && Math.abs(q.x - start.x) + Math.abs(q.y - start.y) > 6) moved = true;
      view = [view[0] - dx, view[1] + dy, view[2] - dx, view[3] + dy]; drag = q; fingers[e.pointerId] = q;
      draw();
    });
    var end = function (e, tap) {
      var q = at(e);
      delete fingers[e.pointerId];
      var rest = Object.keys(fingers);
      drag = rest.length === 1 ? fingers[rest[0]] : null;
      if (rest.length) return;
      start = null;
      if (raf) { cancelAnimationFrame(raf); raf = 0; drawMap(); }
      if (moved) { viewMoved(); return; }
      if (!tap) return;
      // The nearest mark drawn: a site within 26 px, a location marker within its ring.
      var best = null, bd = Infinity;
      marks.forEach(function (m) { var dx = m.x - q.x, dy = m.y - q.y, d = dx * dx + dy * dy, lim = m.loc ? m.R + 8 : 26; if (d < lim * lim && d < bd) { bd = d; best = m; } });
      if (best && best.loc) pickLoc(best.loc);
      else if (best) {
        if (isPhone() && !$('mapbox').hidden) {
          var hit = listed.find(function (s) { return s.ext === best.ext; }) || result.find(function (s) { return s.ext === best.ext; });
          if (hit) showSiteSheet(hit);
        } else { openExt = null; setView('list'); toggle(best.ext, true); }
      }
    };
    cv.addEventListener('pointerup', function (e) { end(e, true); });
    cv.addEventListener('pointercancel', function (e) { end(e, false); });
    cv.addEventListener('wheel', function (e) {
      e.preventDefault(); var q = geo(at(e));
      zoom(e.deltaY > 0 ? 1.25 : 0.8, q[0], q[1]);
    }, { passive: false });
    $('zIn').addEventListener('click', function () { if (gl) gl.zoomBy(1); else zoom(0.6); });
    $('zOut').addEventListener('click', function () { if (gl) gl.zoomBy(-1); else zoom(1.6); });
    $('mDetail').addEventListener('click', function () { if (gl) detailedClose(); else detailedOpen(null); });
    $('mGrid').addEventListener('click', function () {
      if (grid) { gridShow(false); if (gl) gl.power(false); return; }
      if (gl) { if (gl.power(true)) gridShow(true); else gridMissing(); return; }
      gridShow(true); detailedOpen(null);
    });
    $('mWide').addEventListener('click', function () { setWide($('mWide').getAttribute('aria-pressed') !== 'true'); });
    var rt; window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { if (!gl) fitCanvas(); }, 150); });
    document.querySelectorAll('[data-region]').forEach(function (b) { b.addEventListener('click', function () { view = VIEWS[b.getAttribute('data-region')].slice(); drawMap(); viewMoved(); }); });
    // A theme switch redraws the location markers' images too: their id names the theme.
    var restyle = function () { if (gl) { gl.theme(dark(), N.lang()); glLast = null; glSync(); } else drawMap(); };
    new MutationObserver(restyle).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme', 'data-vision'] });
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', restyle);
  }
  function setView(v, silent) {
    var map = v === 'map', wasMap = !$('mapbox').hidden, had = document.activeElement;
    if (!map) hideSheet();
    $('mapbox').hidden = !map; $('results').hidden = map;
    $('vMap').setAttribute('aria-pressed', String(map)); $('vList').setAttribute('aria-pressed', String(!map));
    // Phones show only the button for the other view: move focus to it if it was on the one now hidden.
    if ((had === $('vMap') || had === $('vList')) && !had.getClientRects().length) (map ? $('vList') : $('vMap')).focus();
    if (map) drawMap();
    else if (!silent && wasMap) {
      if (openExt) {
        var its = items(listed), i = its.findIndex(function (x) { return x.loc ? x.sites.some(function (s) { return s.ext === openExt; }) : x.ext === openExt; });
        if (i >= 0 && its[i].loc) openLoc = its[i].loc;
        if (i >= shown) shown = i + 1;
      } else if (openLoc) {
        var li = items(listed).findIndex(function (x) { return x.loc === openLoc; });
        if (li >= shown) shown = li + 1;
      }
      render();
    }
  }
  function legend() {
    var ul = N.clear($('legend'));
    ['available', 'charging', 'shared', 'outOfOrder', 'inoperative', 'unknown', 'planned'].forEach(function (s) { ul.appendChild(el('li', null, N.status(s))); });
    if (S.some(function (s) { return s.slow; })) ul.appendChild(el('li', null, el('span', { class: 'slowkey', 'aria-hidden': 'true' }, SL.icon(14)), t('slowTag') + ': ' + t('slKey')));
  }

  // Multi-select: a <details> holding one checkbox per value; F[key] is the list of checked values.
  function multi(id, key, vals, search) {
    var box = $(id), body = box.querySelector('.msbody'), n = box.querySelector('.msn');
    if (search) {
      var si = box.querySelector('.mssearch'), none = box.querySelector('.msnone');
      if (!si) {
        si = el('input', { type: 'search', class: 'mssearch', autocomplete: 'off' });
        none = el('p', { class: 'small muted msnone', hidden: '' });
        body.parentNode.insertBefore(si, body); body.parentNode.appendChild(none);
        si.addEventListener('input', function () {
          var hits = 0;
          Array.prototype.forEach.call(body.children, function (l) {
            var ok = !si.value.trim() || opMatch(si.value, l.getAttribute('data-k')); l.hidden = !ok; if (ok) hits++;
          });
          none.hidden = hits > 0;
        });
      }
      si.setAttribute('placeholder', t('opSearch')); si.setAttribute('aria-label', t('opSearch'));
      none.textContent = t('opNone'); si.value = ''; none.hidden = true;
    }
    var keep = F[key].filter(function (v) { return vals.some(function (x) { return x[0] === v; }); });
    F[key] = keep;
    N.clear(body);
    vals.forEach(function (x) {
      var cb = el('input', { type: 'checkbox', value: x[0] });
      cb.checked = keep.indexOf(x[0]) >= 0;
      cb.addEventListener('change', function () {
        F[key] = Array.prototype.map.call(body.querySelectorAll('input:checked'), function (i) { return i.value; });
        n.textContent = F[key].length ? '(' + t('selN', { n: F[key].length }) + ')' : '';
        filter();
      });
      body.appendChild(el('label', { class: 'chk', 'data-k': search ? opText(x[0], x[2]) : '' }, cb, ' ', x[1]));
    });
    n.textContent = keep.length ? '(' + t('selN', { n: keep.length }) + ')' : '';
  }
  function options() {
    var uniq = function (a) { return Array.from(new Set(a)).filter(Boolean).sort(function (x, y) { return String(x).localeCompare(String(y), 'pt'); }); };
    var pair = function (v) { return [v, v]; };
    multi('fConn', 'conn', uniq([].concat.apply([], S.map(function (s) { return s.conns; }))).map(pair));
    // O chip MCS só aparece quando há algum local com MCS (incluindo os em construção).
    $('fMcsLi').hidden = !S.some(function (s) { return s.conns.indexOf('MCS') >= 0; });
    // One entry per operator group; the label is the commonest spelling in the data, and
    // the search box finds it by any of them.
    var cnt = {}, spell = {};
    S.forEach(function (s) { var k = s._g, n = s.op || OP_LABEL[k]; if (!k || !n) return; (cnt[k] = cnt[k] || {})[n] = (cnt[k][n] || 0) + 1; });
    opGroup = {};
    Object.keys(cnt).forEach(function (k) {
      var names = Object.keys(cnt[k]).sort(function (a, b) { return cnt[k][b] - cnt[k][a] || a.length - b.length; });
      spell[k] = names.concat(OP_LABEL[k] || [], OP_ALSO.get(k) || []).join(' ');
      opGroup[k] = OP_LABEL[k] || names[0].replace(/\s+/g, ' ').trim();
    });
    multi('fOp', 'op', Object.keys(opGroup).sort(function (a, b) { return opGroup[a].localeCompare(opGroup[b], 'pt'); }).map(function (k) { return [k, opGroup[k], spell[k]]; }), true);
    multi('fRegion', 'region', uniq(S.map(function (s) { return s.region; })).map(function (v) { return [v, t('rg_' + v)]; }));
    multi('fDcv', 'dcv', [['800', t('dcv800')], ['400', t('dcv400')], ['unk', t('dcvUnk')]]);
    multi('fLife', 'life', [['op', t('lifeOp')], ['construction', t('lifeConstruction')], ['planned', t('lifePlanned')], ['disused', t('lifeDisused')]]);
  }

  function initChipsFade() {
    var wrap = $('chipsWrap'), list = wrap && wrap.querySelector('.chips');
    if (!wrap || !list || typeof IntersectionObserver !== 'function') return;
    var itemsList = Array.prototype.filter.call(list.children, function (li) { return !li.hidden; });
    if (itemsList.length < 2) return;
    var first = itemsList[0], last = itemsList[itemsList.length - 1];
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (ent) {
        if (ent.target === first) wrap.classList.toggle('more-start', ent.intersectionRatio < 1);
        if (ent.target === last) wrap.classList.toggle('more-end', ent.intersectionRatio < 1);
      });
    }, { root: list, threshold: 1, rootMargin: '1px' });
    io.observe(first);
    io.observe(last);
  }
  function init() {
    N.initChrome();
    legend();
    initMap();
    initChipsFade();
    var qs = new URLSearchParams(location.search), q0 = qs.get('q');
    // ?posto= opens one site: its NAP code (AMD-00051) or NAP site id (EZC-AMD-00051),
    // as olh'o'posto links here. Unknown, it is just a search.
    var posto = (qs.get('posto') || '').trim().slice(0, 64);
    // ?local= opens one location's card (EST-…), as /local-<id>.html sends.
    var local = posto ? '' : (qs.get('local') || '').trim().slice(0, 64);
    if (posto) q0 = posto;
    if (q0) { F.q = q0; $('q').value = q0; }
    $('search').addEventListener('submit', function (e) { e.preventDefault(); });
    // Once the box is edited, the address follows it: ?posto= (or an old ?q=)
    // would otherwise stay and reopen the first site on reload or share.
    function syncUrl(q) {
      var p = new URLSearchParams(location.search);
      p.delete('posto'); p.delete('local');
      if (q.trim()) p.set('q', q.trim()); else p.delete('q');
      var s = p.toString();
      try { history.replaceState(null, '', HOME + (s ? '?' + s : '') + location.hash); } catch (e) {}
    }
    var timer = 0;
    function applyQuery() { clearTimeout(timer); timer = 0; F.q = $('q').value; sayAgain = true; syncUrl(F.q); filter(); }
    function typed() { if (timer) applyQuery(); if (S.length) { sayAgain = true; sayCount(true); } }
    // Leaving the box does not apply a pending query: redrawing the list here would
    // remove the card being pressed. The timer applies it right after.
    function left() { if (!timer && S.length) sayCount(true); }
    $('q').addEventListener('input', function () { $('postoMiss').hidden = true; clearTimeout(timer); clearTimeout(sayT); timer = setTimeout(applyQuery, 180); });
    $('q').addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.isComposing) typed(); });
    $('q').addEventListener('blur', left);
    document.querySelectorAll('[data-f]').forEach(function (b) {
      b.addEventListener('click', function () { var k = b.getAttribute('data-f'); F[k] = !F[k]; b.setAttribute('aria-pressed', String(F[k])); filter(); });
    });
    if ($('useArea')) $('useArea').addEventListener('click', function () { mapArea = true; $('useArea').hidden = true; shown = PAGE; render(); });
    $('allRes').addEventListener('click', function () { dirty = false; mapArea = false; if ($('useArea')) $('useArea').hidden = true; shown = PAGE; render(); });
    $('reset').addEventListener('click', function () {
      F = fresh(); here = null; mapArea = false; dirty = false; showAll = false; openExt = openLoc = null; view = VIEWS.mainland.slice(); $('postoMiss').hidden = true;
      hideSheet();
      if ($('useArea')) $('useArea').hidden = true;
      if ($('geoStatus')) { $('geoStatus').hidden = true; $('geoStatus').textContent = ''; }
      $('q').value = ''; syncUrl(''); options();
      document.querySelectorAll('[data-f]').forEach(function (b) { b.setAttribute('aria-pressed', String(!!F[b.getAttribute('data-f')])); });
      $('near').setAttribute('aria-pressed', 'false'); filter();
      // The detailed map follows with a camera fit, which reports itself as a move: not one of the user's.
      clearTimeout(vt); dirty = false;
    });
    $('startNear').addEventListener('click', function () { $('near').click(); });
    $('startMap').addEventListener('click', function () { setView('map'); $('mapbox').scrollIntoView({ block: 'start' }); $('mToList').focus({ preventScroll: true }); });
    $('startCode').addEventListener('click', function () { $('q').scrollIntoView({ block: 'center' }); $('q').focus({ preventScroll: true }); });
    $('startAll').addEventListener('click', function () { showAll = true; render(); var first = document.querySelector('#sites button'); if (first) first.focus(); });
    $('emptyReset').addEventListener('click', function () { $('reset').click(); $('q').focus(); });
    $('near').addEventListener('click', function () {
      var gs = $('geoStatus');
      if (here) {
        here = null; mapArea = false;
        $('near').setAttribute('aria-pressed', 'false');
        if ($('useArea')) $('useArea').hidden = true;
        if (gs) { gs.hidden = true; gs.textContent = ''; }
        filter(); return;
      }
      if (!navigator.geolocation) { if (gs) { gs.textContent = t('geoFail'); gs.hidden = false; } return; }
      if (gs) { gs.textContent = t('geoAsk'); gs.hidden = false; }
      navigator.geolocation.getCurrentPosition(function (pos) {
        here = { lat: pos.coords.latitude, lon: pos.coords.longitude }; mapArea = false;
        $('near').setAttribute('aria-pressed', 'true');
        if (gs) { gs.textContent = t('geoNote'); gs.hidden = false; }
        var w = 0.35; view = [here.lon - w, here.lat - w, here.lon + w, here.lat + w]; filter();
      }, function () { if (gs) { gs.textContent = t('geoFail'); gs.hidden = false; } }, { enableHighAccuracy: false, timeout: 10000, maximumAge: 300000 });
    });
    $('moreBtn').addEventListener('click', function () { shown += PAGE; render(); });
    // Filters live in a bottom sheet (a modal <dialog>): the results update behind it
    // as you pick, and the footer says how many you'll see.
    var sheet = $('fSheet');
    $('fClear').addEventListener('click', function () { $('reset').click(); });
    if (sheet) {
      // Without showModal (old browsers) the sheet opens in the page, and still closes.
      var modal = typeof sheet.showModal === 'function';
      var closeSheet = function () { if (modal) sheet.close(); else sheet.removeAttribute('open'); };
      $('fOpen').addEventListener('click', function () { if (modal) sheet.showModal(); else sheet.setAttribute('open', ''); });
      $('fClose').addEventListener('click', closeSheet);
      // "Ver N" shows the list even with no filter on (the start state hides it).
      $('fApply').addEventListener('click', function () { closeSheet(); showAll = true; render(); });
      sheet.addEventListener('click', function (e) { if (e.target === sheet) closeSheet(); });
    }
    $('vList').addEventListener('click', function () { if (!$('mapbox').hidden) showAll = true; setView('list'); });
    // The marks on the map answer only to a pointer: the keyboard goes on to the list.
    $('mToList').addEventListener('click', function () {
      showAll = true;
      setView('list'); render();
      var first = (openExt && document.querySelector('#sites .site[data-ext="' + cssId(openExt) + '"] button')) || document.querySelector('#sites .site.sel button') || document.querySelector('#sites button');
      (first || $('resultsH')).focus();
    });
    $('vMap').addEventListener('click', function () { setView('map'); });
    N.onLang(function () { if (gl) gl.theme(dark(), N.lang()); gridShow(grid); if (S.length) { options(); legend(); render(); if (P) N.liveNote($('live'), liveRes, snapshot); } });

    // Search stays off until there is data: typing before it would answer «none».
    function searchOn(on) {
      Array.prototype.forEach.call($('search').querySelectorAll('#q, #near, [data-f], #reset'), function (x) { x.disabled = !on; });
    }
    var linked = false;  // ?posto= / ?local= open once, not again on a retry
    function loadData() {
    return N.load('sites').then(function (d) {
      S = d.sites; LOCS = d.locs || {};
      S.forEach(function (s) { if (s.oop) byId[s.oop] = s; });
      legend();
      // A location's name finds its sites, also the ones named only by their code.
      var ln = function (k) { var L = k && LOCS[k]; return L ? [L.n, L.en, L.a].filter(Boolean).join(' ') : ''; };
      S.forEach(function (s) { s._g = opOf(s); s._k = norm([s.name, s.ext, s.city, s.op || s._g, s.osm_op, ln(s.sa)].concat(s.hw || [], s.old || [], s.codes || []).join(' ')); });
      searchOn(true);
      options(); filter();
      if (linked) {
        // Nothing to reopen: the filters are as the person left them.
      } else if (posto) {
        // A NAP site first; then a site under construction whose name or ref on
        // OSM carries the code (ALM-00114/155), still outside the NAP. Its state
        // joins the filter, or the list would hide what the link asked for.
        var key = codeKey(posto);
        var hit = S.filter(function (s) { return s.ext === posto || s.oop === posto || norm(s.ext) === bare(norm(posto)); })[0] ||
          S.filter(function (s) { return (s.codes || []).some(function (c) { return codeKey(c) === key; }); })[0];
        if (hit) openPosto(hit);
        else missing(posto, key);
      } else if (local && LOCS[local]) showLoc(local);
      linked = true;
      N.load('outline').then(function (o) { outline = o.outline; drawMap(); });
      return Promise.all([N.load('points'), N.load('stats')]);
    }).then(function (r) {
      P = r[0].points; snapshot = r[1].snapshot;
      ((r[1].motorway || {}).stops || []).forEach(function (x) { STOPS[x.id] = x; });
      index();
      filter();
      return N.fetchLive(P);
    }).then(function (res) {
      liveRes = res;
      if (res && !res.stale) { index(); S.forEach(siteStatus); filter(); }
      N.liveNote($('live'), res, snapshot);
    }).catch(function () {
      // Without the sites there is no list; with them, only sockets and live status are missing.
      if (!S.length) $('count').textContent = '';
      $('live').hidden = true;
      $('loadErr').hidden = false;
    });
    }
    searchOn(false);
    $('retry').addEventListener('click', function () {
      var b = $('retry');
      b.disabled = true;
      $('live').textContent = t('loading'); $('live').hidden = false;
      $('loadErr').hidden = true;
      if (!S.length) $('count').textContent = t('loading');
      loadData().then(function () {
        b.disabled = false;
        // Failed again: the card is back, and so is the keyboard.
        if (!$('loadErr').hidden) b.focus(); else if (document.activeElement === document.body) $('q').focus();
      });
    });
    loadData();
  }
  // ?posto= that matches nothing says so, and says why when the site joined the
  // NAP in the last 24 h (changes.json is hourly, this search is not).
  function missing(posto, key) {
    var box = $('postoMiss');
    if (!box) return;
    var say = function (k) { box.textContent = t(k, { c: posto }); box.hidden = false; };
    say('postoMiss');
    N.load('changes').then(function (c) {
      if ((c.sites_added || []).some(function (x) { return codeKey(x.site) === key; })) say('postoNew');
    }).catch(function () {});
  }
  function index() { bySite = new Map(); P.forEach(function (p) { var a = bySite.get(p.site_external_id); if (a) a.push(p); else bySite.set(p.site_external_id, [p]); }); }
  // Same rule as the pipeline: a site shows its most common socket status.
  function siteStatus(s) {
    var m = {}, best = null; pts(s).forEach(function (p) { m[p.status] = (m[p.status] || 0) + 1; });
    for (var k in m) if (best === null || m[k] > m[best]) best = k;
    if (best) s.status = best;
  }
  init();
})();
