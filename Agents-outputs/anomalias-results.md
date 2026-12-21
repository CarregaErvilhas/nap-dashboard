# Anomalias — dados multi-fonte (2026-12-21, snapshot 2026-12-21T03:00:03.754Z)

Gerado deterministicamente por `scripts/opc_anomalies.py` a partir das fontes ativas: `nap, hardware, caop, dynamic, archive`. Totais: **9024 sites**, **20096 pontos distintos** (20139 conectores), **92 OPCs**, **1621 entidades impossíveis** e **9616 suspeitas**. Evidência completa em [anomalias-evidence.csv](./anomalias-evidence.csv) e [anomalias-details.md](./anomalias-details.md).

## Resumo por OPC

| OPC (id — nome) | sites | pontos | impossíveis | suspeitos | categorias |
|---|---|---|---|---|---|
| ATLA — Atlante | 606 | 1396 | 417 | 962 | ohm_over, mode_connector, dc_800v_class, dc_placeholder_v, ohm_under, plug_cap_dc (+8) |
| CONT — Modelo Continente Hipermercados, S.A. | 564 | 1218 | 412 | 923 | ohm_over, vi_nonpositive, dc_800v_class, outside_pt, ohm_under, dc_missing_v (+4) |
| EPKS — Telpark | 44 | 441 | 375 | 453 | ohm_over, dup_connector, dc_800v_class, ohm_under, counts_mismatch, usage_missing |
| REPS — REPSOL Portuguesa Lda | 235 | 608 | 192 | 439 | ohm_over, mode_connector, dc_800v_class, dc_placeholder_v, ohm_under, caop_concelho (+5) |
| TRUE — WOWPLUG | 796 | 1593 | 64 | 109 | ohm_over, dc_800v_class, ohm_under, caop_concelho, prolonged_outage, usage_missing (+1) |
| HORZ — Powerdot, S.A | 813 | 2232 | 36 | 692 | ohm_over, voltage_impossible, dc_800v_class, dc_placeholder_v, ohm_under, caop_concelho (+4) |
| HEXA — HEXAGONAL OCEAN, LDA | 38 | 76 | 34 | 2 | ohm_over, name_fragmentation |
| EMEL — EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. | 94 | 206 | 32 | 42 | ohm_over, caop_concelho, prolonged_outage, name_fragmentation, usage_missing |
| GLPP — Galp Power OPC | 1665 | 3554 | 13 | 1369 | ohm_over, mode_connector, dup_connector, dc_800v_class, caop_district, ohm_under (+8) |
| EDPC — EDP Comercial | 1686 | 3539 | 13 | 1009 | ohm_over, dc_800v_class, caop_district, ohm_under, fake_3p, caop_concelho (+3) |
| TSLA — Tesla | 11 | 219 | 8 | 443 | mode_connector, plug_cap_ac, ohm_under, usage_missing, postcode_format, metadata_missing (+1) |
| CEPS — Moeve | 38 | 77 | 4 | 83 | ohm_over, voltage_impossible, dc_800v_class, dc_placeholder_v, caop_district, ohm_under (+4) |
| ACCI — ACCIONA | 16 | 30 | 4 | 37 | ohm_over, dc_800v_class, ohm_under, prolonged_outage, name_fragmentation, usage_missing (+2) |
| NRGS — Original Sunenergy, Lda | 7 | 16 | 3 | 3 | ohm_over, ohm_under, dc_voltage_diff |
| ECOI — Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda | 63 | 157 | 2 | 58 | ohm_over, dc_800v_class, ohm_under, fake_3p, caop_concelho, prolonged_outage (+3) |
| MLTR — Galp \| Mobiletric | 108 | 222 | 2 | 50 | ohm_over, ohm_under, caop_concelho, prolonged_outage, name_fragmentation, dc_voltage_diff |
| GOLD — Gold Energy | 11 | 20 | 2 | 6 | ohm_over, prolonged_outage, name_fragmentation, usage_missing |
| ALFA — Alfa Energia | 13 | 25 | 2 | 3 | dup_connector, ohm_under, prolonged_outage |
| EVGR — Green Evolut, LDA | 6 | 10 | 2 | 0 | dup_connector |
| FCTO — Iberdrola \| BP Pulse | 352 | 823 | 1 | 1410 | mode_connector, plug_cap_ac, ohm_under, plug_cap_dc, prolonged_outage, emi3_suffix (+2) |
| KLCS — KLC | 93 | 114 | 1 | 32 | ohm_over, ohm_under, fake_3p, caop_concelho, prolonged_outage, emi3_suffix (+1) |
| EVIO — EVIO - Electrical Mobility | 20 | 31 | 1 | 26 | ohm_over, dc_800v_class, ohm_under, fake_3p, usage_missing, dc_voltage_diff |
| PARI — Parinox Energia | 7 | 8 | 1 | 4 | ohm_over, dc_800v_class, ohm_under |
| PRIO — Prio.E Mobility Solutions, Lda | 163 | 296 | 0 | 261 | dc_800v_class, dc_placeholder_v, ohm_under, caop_concelho, prolonged_outage, usage_missing (+1) |
| MOTA — Mota-Engil Renewing | 218 | 398 | 0 | 250 | dc_800v_class, ohm_under, caop_concelho, prolonged_outage, usage_missing, dc_voltage_diff |
| HELX — Helexia II Energy Services, Lda. | 242 | 465 | 0 | 225 | dc_800v_class, ohm_under, prolonged_outage, usage_missing, dc_voltage_diff |
| GLPG — Galpgeste | 116 | 298 | 0 | 143 | dc_800v_class, ohm_under, prolonged_outage, dc_voltage_diff |
| DTEI — DTE, Instalacoes Especiais | 87 | 205 | 0 | 93 | dc_800v_class, dc_placeholder_v, ohm_under, prolonged_outage, usage_missing, dc_voltage_diff |
| IBRD — Iberdrola Clientes Portugal, Unipessoal, Lda | 197 | 392 | 0 | 51 | dc_800v_class, ohm_under, prolonged_outage, usage_missing |
| IONY — IONITY GmbH | 20 | 112 | 0 | 49 | postcode_format, dc_voltage_diff |
| REMO — REMO | 17 | 40 | 0 | 42 | dc_800v_class, ohm_under, caop_concelho, usage_missing |
| ENBL — Enable Mobility Solutions, S.A. | 28 | 61 | 0 | 34 | dc_800v_class, dc_placeholder_v, ohm_under, usage_missing |
| MOON — MOON | 22 | 41 | 0 | 31 | dc_800v_class, ohm_under, prolonged_outage, dc_voltage_diff |
| ZUNP — Zunder Portugal | 13 | 25 | 0 | 25 | prolonged_outage, usage_missing |
| EVCE — EVCE POWER, LDA. / MOBISMART | 53 | 93 | 0 | 23 | dc_800v_class, ohm_under, fake_3p, prolonged_outage, dc_voltage_diff |
| VIAV — Via Verde Transição Energética, S.A. | 12 | 29 | 0 | 21 | ohm_under, name_fragmentation, usage_missing |
| SEGM — SEGMA - Serviços de Engenharia Gestão e Manutenção Lda | 73 | 134 | 0 | 17 | prolonged_outage, name_fragmentation |
| HIGH — HighGreenPower | 39 | 40 | 0 | 16 | prolonged_outage, name_fragmentation, postcode_format |
| LOUL — Loulé Concelho Global, EM | 33 | 70 | 0 | 16 | ohm_under, prolonged_outage, name_fragmentation, dc_voltage_diff |
| LOGI — uCharge | 26 | 35 | 0 | 13 | dc_800v_class, ohm_under, prolonged_outage |
| VEIM — Veimonte Lda | 20 | 35 | 0 | 12 | dc_800v_class, ohm_under, prolonged_outage, dc_voltage_diff |
| EVPW — EVpower, Charging Solutions Lda | 22 | 46 | 0 | 10 | dc_800v_class, prolonged_outage |
| GREE — GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA | 16 | 17 | 0 | 10 | prolonged_outage, name_fragmentation |
| CMEL — CME | 22 | 23 | 0 | 8 | dc_800v_class, prolonged_outage, usage_missing |
| LUSI — LUSIADAENERGIA, S.A. | 16 | 28 | 0 | 8 | ohm_under, usage_missing |
| PLUG — e-Plug, Lda | 31 | 62 | 0 | 8 | prolonged_outage |
| CAPW — Capwatt Services | 14 | 74 | 0 | 6 | name_fragmentation |
| CIRC — Circuitos Energy Solutions, Lda. | 12 | 22 | 0 | 6 | ohm_under, fake_3p, name_fragmentation |
| EMAC — EMACOM - Telecomunicações da Madeira, Unipessoal, Lda | 25 | 45 | 0 | 6 | dc_800v_class, ohm_under, dc_voltage_diff |
| FRTR — FRONTROW, LDA | 5 | 8 | 0 | 6 | ohm_under, caop_concelho, prolonged_outage |
| IHOM — iHome Lda | 6 | 10 | 0 | 6 | ohm_under, dc_voltage_diff |
| PTER — PETROTERMICA ENERGIA, S.A. | 2 | 4 | 0 | 6 | ohm_under, dc_voltage_diff |
| GENJ — Generation Journey Lda | 21 | 41 | 0 | 5 | ohm_under, prolonged_outage, name_fragmentation |
| MOBI — MOBIE | 6 | 11 | 0 | 5 | prolonged_outage, usage_missing |
| AUCH — Auchan | 3 | 3 | 0 | 3 | prolonged_outage |
| CARG — Cargga Inteligente | 6 | 12 | 0 | 3 | prolonged_outage |
| FACT — FactorENERGIA | 38 | 76 | 0 | 3 | prolonged_outage |
| WENE — WENEA SERVICES SPAIN S.L. | 2 | 4 | 0 | 3 | ohm_under, prolonged_outage |
| BBGE — Morenergy | 4 | 6 | 0 | 2 | prolonged_outage, name_fragmentation |
| BINT — Bluint | 2 | 4 | 0 | 2 | caop_concelho |
| BRIG — Brightcity S.A. | 2 | 4 | 0 | 2 | ohm_under |
| CSCP — Cascais Proxima | 8 | 16 | 0 | 2 | name_fragmentation |
| EPOC — EPOCH | 2 | 5 | 0 | 2 | prolonged_outage |
| INVP — Intervilapraia | 1 | 3 | 0 | 2 | dc_800v_class, dc_voltage_diff |
| MOBA — MOBI A - Mobilidade e Ambiente, Lda | 5 | 10 | 0 | 2 | prolonged_outage |
| PQTJ — Parques Tejo, E.M. | 2 | 2 | 0 | 2 | usage_missing |
| SARE — Superareosa Supermercados, Lda | 1 | 3 | 0 | 2 | dc_800v_class, dc_voltage_diff |
| SCRZ — Município de Santa Cruz | 3 | 3 | 0 | 2 | prolonged_outage |
| SDBR — SodiBraga - Supermercados Lda | 2 | 6 | 0 | 2 | dc_800v_class |
| SFAF — Superfafe- supermercados,lda | 2 | 6 | 0 | 2 | ohm_under |
| SGMR — Superguimarães - Supermercados,lda | 2 | 6 | 0 | 2 | ohm_under |
| VISA — VISACASA - SERVIÇOS DE ASSISTÊNCIA E MANUTENÇÃO GLOBAL S.A. | 6 | 14 | 0 | 2 | dc_800v_class |
| ZUND — Zunder | 1 | 2 | 0 | 2 | ohm_under |
| BELM — Blk Mobility, LDA | 7 | 17 | 0 | 1 | prolonged_outage |
| EZC3 — EZ - CHARG3, Lda | 15 | 15 | 0 | 1 | prolonged_outage |
| EZUR — Ezu Energia | 2 | 4 | 0 | 1 | dc_800v_class |
| GRCA — GRCAPP | 1 | 2 | 0 | 1 | prolonged_outage |
| IMAG — Image4all - Eficiência Energética, Comunicação e Imagem | 5 | 9 | 0 | 1 | prolonged_outage |
| NEUR — Neureifen - Electric Mobility, Lda | 4 | 8 | 0 | 1 | prolonged_outage |
| SOLX — SOLX | 4 | 8 | 0 | 1 | prolonged_outage |
| BLUE — Bluecharge, Lda | 5 | 10 | 0 | 0 |  |
| CEVE — CEVE | 4 | 10 | 0 | 0 |  |
| CONM — ConectaMais, Lda | 3 | 6 | 0 | 0 |  |
| EMOB — Emobtec - Tec. Mobilidade Elétrica, unipessoal Lda | 2 | 4 | 0 | 0 |  |
| EVAE — EVAZ Energy | 4 | 9 | 0 | 0 |  |
| FRIO — Distrifrio Supermercados, Lda | 1 | 2 | 0 | 0 |  |
| GASF — GASFOMENTO - Sistemas e Instalações de Gás, S.A. | 5 | 16 | 0 | 0 |  |
| KPMS — KPM Serviços de Engenheria, Unip Lda | 1 | 3 | 0 | 0 |  |
| MEOE — MEO Energia - Comercialização de Energia, SA | 1 | 2 | 0 | 0 |  |
| PACO — PACORP, LDA | 1 | 1 | 0 | 0 |  |
| PROP — PROPEL - PRODUTOS DE PETRÓLEO, LDA | 2 | 6 | 0 | 0 |  |
| SILV — Silver Ridge - Asset Management | 2 | 4 | 0 | 0 |  |

<a id="indice"></a>

## Índice

- [ATLA — Atlante (606 sites, 1396 pontos)](#opc-ATLA) · 2 CRÍTICO, 2 ALTO, 6 MÉDIO, 4 BAIXO
- [CONT — Modelo Continente Hipermercados, S.A. (564 sites, 1218 pontos)](#opc-CONT) · 2 CRÍTICO, 2 ALTO, 3 MÉDIO, 3 BAIXO
- [EPKS — Telpark (44 sites, 441 pontos)](#opc-EPKS) · 2 CRÍTICO, 1 ALTO, 2 MÉDIO, 1 BAIXO
- [REPS — REPSOL Portuguesa Lda (235 sites, 608 pontos)](#opc-REPS) · 2 CRÍTICO, 2 ALTO, 4 MÉDIO, 3 BAIXO
- [TRUE — WOWPLUG (796 sites, 1593 pontos)](#opc-TRUE) · 1 CRÍTICO, 1 ALTO, 3 MÉDIO, 2 BAIXO
- [HORZ — Powerdot, S.A (813 sites, 2232 pontos)](#opc-HORZ) · 2 CRÍTICO, 2 ALTO, 3 MÉDIO, 3 BAIXO
- [HEXA — HEXAGONAL OCEAN, LDA (38 sites, 76 pontos)](#opc-HEXA) · 1 CRÍTICO, 1 BAIXO
- [EMEL — EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. (94 sites, 206 pontos)](#opc-EMEL) · 1 CRÍTICO, 2 MÉDIO, 2 BAIXO
- [GLPP — Galp Power OPC (1665 sites, 3554 pontos)](#opc-GLPP) · 3 CRÍTICO, 2 ALTO, 5 MÉDIO, 4 BAIXO
- [EDPC — EDP Comercial (1686 sites, 3539 pontos)](#opc-EDPC) · 1 CRÍTICO, 2 ALTO, 4 MÉDIO, 2 BAIXO
- [TSLA — Tesla (11 sites, 219 pontos)](#opc-TSLA) · 2 CRÍTICO, 1 MÉDIO, 4 BAIXO
- [CEPS — Moeve (38 sites, 77 pontos)](#opc-CEPS) · 2 CRÍTICO, 3 ALTO, 3 MÉDIO, 2 BAIXO
- [ACCI — ACCIONA (16 sites, 30 pontos)](#opc-ACCI) · 1 CRÍTICO, 1 ALTO, 2 MÉDIO, 4 BAIXO
- [NRGS — Original Sunenergy, Lda (7 sites, 16 pontos)](#opc-NRGS) · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO
- [ECOI — Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda (63 sites, 157 pontos)](#opc-ECOI) · 1 CRÍTICO, 1 ALTO, 4 MÉDIO, 3 BAIXO
- [MLTR — Galp | Mobiletric (108 sites, 222 pontos)](#opc-MLTR) · 1 CRÍTICO, 3 MÉDIO, 2 BAIXO
- [GOLD — Gold Energy (11 sites, 20 pontos)](#opc-GOLD) · 1 CRÍTICO, 1 MÉDIO, 2 BAIXO
- [ALFA — Alfa Energia (13 sites, 25 pontos)](#opc-ALFA) · 1 CRÍTICO, 2 MÉDIO
- [EVGR — Green Evolut, LDA (6 sites, 10 pontos)](#opc-EVGR) · 1 CRÍTICO
- [FCTO — Iberdrola | BP Pulse (352 sites, 823 pontos)](#opc-FCTO) · 2 CRÍTICO, 4 MÉDIO, 2 BAIXO
- [KLCS — KLC (93 sites, 114 pontos)](#opc-KLCS) · 1 CRÍTICO, 5 MÉDIO, 1 BAIXO
- [EVIO — EVIO - Electrical Mobility (20 sites, 31 pontos)](#opc-EVIO) · 1 CRÍTICO, 1 ALTO, 2 MÉDIO, 2 BAIXO
- [PARI — Parinox Energia (7 sites, 8 pontos)](#opc-PARI) · 1 CRÍTICO, 1 ALTO, 1 MÉDIO
- [PRIO — Prio.E Mobility Solutions, Lda (163 sites, 296 pontos)](#opc-PRIO) · 2 ALTO, 3 MÉDIO, 2 BAIXO
- [MOTA — Mota-Engil Renewing (218 sites, 398 pontos)](#opc-MOTA) · 1 ALTO, 3 MÉDIO, 2 BAIXO
- [HELX — Helexia II Energy Services, Lda. (242 sites, 465 pontos)](#opc-HELX) · 1 ALTO, 2 MÉDIO, 2 BAIXO
- [GLPG — Galpgeste (116 sites, 298 pontos)](#opc-GLPG) · 1 ALTO, 2 MÉDIO, 1 BAIXO
- [DTEI — DTE, Instalacoes Especiais (87 sites, 205 pontos)](#opc-DTEI) · 2 ALTO, 2 MÉDIO, 2 BAIXO
- [IBRD — Iberdrola Clientes Portugal, Unipessoal, Lda (197 sites, 392 pontos)](#opc-IBRD) · 1 ALTO, 2 MÉDIO, 1 BAIXO
- [IONY — IONITY GmbH (20 sites, 112 pontos)](#opc-IONY) · 2 BAIXO
- [REMO — REMO (17 sites, 40 pontos)](#opc-REMO) · 1 ALTO, 2 MÉDIO, 1 BAIXO
- [ENBL — Enable Mobility Solutions, S.A. (28 sites, 61 pontos)](#opc-ENBL) · 2 ALTO, 1 MÉDIO, 1 BAIXO
- [MOON — MOON (22 sites, 41 pontos)](#opc-MOON) · 1 ALTO, 2 MÉDIO, 1 BAIXO
- [ZUNP — Zunder Portugal (13 sites, 25 pontos)](#opc-ZUNP) · 1 MÉDIO, 1 BAIXO
- [EVCE — EVCE POWER, LDA. / MOBISMART (53 sites, 93 pontos)](#opc-EVCE) · 1 ALTO, 3 MÉDIO, 1 BAIXO
- [VIAV — Via Verde Transição Energética, S.A. (12 sites, 29 pontos)](#opc-VIAV) · 1 MÉDIO, 2 BAIXO
- [SEGM — SEGMA - Serviços de Engenharia Gestão e Manutenção Lda (73 sites, 134 pontos)](#opc-SEGM) · 1 MÉDIO, 1 BAIXO
- [HIGH — HighGreenPower (39 sites, 40 pontos)](#opc-HIGH) · 1 MÉDIO, 2 BAIXO
- [LOUL — Loulé Concelho Global, EM (33 sites, 70 pontos)](#opc-LOUL) · 2 MÉDIO, 2 BAIXO
- [LOGI — uCharge (26 sites, 35 pontos)](#opc-LOGI) · 1 ALTO, 2 MÉDIO
- [VEIM — Veimonte Lda (20 sites, 35 pontos)](#opc-VEIM) · 1 ALTO, 2 MÉDIO, 1 BAIXO
- [EVPW — EVpower, Charging Solutions Lda (22 sites, 46 pontos)](#opc-EVPW) · 1 ALTO, 1 MÉDIO
- [GREE — GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA (16 sites, 17 pontos)](#opc-GREE) · 1 MÉDIO, 1 BAIXO
- [CMEL — CME (22 sites, 23 pontos)](#opc-CMEL) · 1 ALTO, 1 MÉDIO, 1 BAIXO
- [LUSI — LUSIADAENERGIA, S.A. (16 sites, 28 pontos)](#opc-LUSI) · 1 MÉDIO, 1 BAIXO
- [PLUG — e-Plug, Lda (31 sites, 62 pontos)](#opc-PLUG) · 1 MÉDIO
- [CAPW — Capwatt Services (14 sites, 74 pontos)](#opc-CAPW) · 1 BAIXO
- [CIRC — Circuitos Energy Solutions, Lda. (12 sites, 22 pontos)](#opc-CIRC) · 2 MÉDIO, 1 BAIXO
- [EMAC — EMACOM - Telecomunicações da Madeira, Unipessoal, Lda (25 sites, 45 pontos)](#opc-EMAC) · 1 ALTO, 1 MÉDIO, 1 BAIXO
- [FRTR — FRONTROW, LDA (5 sites, 8 pontos)](#opc-FRTR) · 3 MÉDIO
- [IHOM — iHome Lda (6 sites, 10 pontos)](#opc-IHOM) · 1 MÉDIO, 1 BAIXO
- [PTER — PETROTERMICA ENERGIA, S.A. (2 sites, 4 pontos)](#opc-PTER) · 1 MÉDIO, 1 BAIXO
- [GENJ — Generation Journey Lda (21 sites, 41 pontos)](#opc-GENJ) · 2 MÉDIO, 1 BAIXO
- [MOBI — MOBIE (6 sites, 11 pontos)](#opc-MOBI) · 1 MÉDIO, 1 BAIXO
- [AUCH — Auchan (3 sites, 3 pontos)](#opc-AUCH) · 1 MÉDIO
- [CARG — Cargga Inteligente (6 sites, 12 pontos)](#opc-CARG) · 1 MÉDIO
- [FACT — FactorENERGIA (38 sites, 76 pontos)](#opc-FACT) · 1 MÉDIO
- [WENE — WENEA SERVICES SPAIN S.L. (2 sites, 4 pontos)](#opc-WENE) · 2 MÉDIO
- [BBGE — Morenergy (4 sites, 6 pontos)](#opc-BBGE) · 1 MÉDIO, 1 BAIXO
- [BINT — Bluint (2 sites, 4 pontos)](#opc-BINT) · 1 MÉDIO
- [BRIG — Brightcity S.A. (2 sites, 4 pontos)](#opc-BRIG) · 1 MÉDIO
- [CSCP — Cascais Proxima (8 sites, 16 pontos)](#opc-CSCP) · 1 BAIXO
- [EPOC — EPOCH (2 sites, 5 pontos)](#opc-EPOC) · 1 MÉDIO
- [INVP — Intervilapraia (1 sites, 3 pontos)](#opc-INVP) · 1 ALTO, 1 BAIXO
- [MOBA — MOBI A - Mobilidade e Ambiente, Lda (5 sites, 10 pontos)](#opc-MOBA) · 1 MÉDIO
- [PQTJ — Parques Tejo, E.M. (2 sites, 2 pontos)](#opc-PQTJ) · 1 BAIXO
- [SARE — Superareosa Supermercados, Lda (1 sites, 3 pontos)](#opc-SARE) · 1 ALTO, 1 BAIXO
- [SCRZ — Município de Santa Cruz (3 sites, 3 pontos)](#opc-SCRZ) · 1 MÉDIO
- [SDBR — SodiBraga - Supermercados Lda (2 sites, 6 pontos)](#opc-SDBR) · 1 ALTO
- [SFAF — Superfafe- supermercados,lda (2 sites, 6 pontos)](#opc-SFAF) · 1 MÉDIO
- [SGMR — Superguimarães - Supermercados,lda (2 sites, 6 pontos)](#opc-SGMR) · 1 MÉDIO
- [VISA — VISACASA - SERVIÇOS DE ASSISTÊNCIA E MANUTENÇÃO GLOBAL S.A. (6 sites, 14 pontos)](#opc-VISA) · 1 ALTO
- [ZUND — Zunder (1 sites, 2 pontos)](#opc-ZUND) · 1 MÉDIO
- [BELM — Blk Mobility, LDA (7 sites, 17 pontos)](#opc-BELM) · 1 MÉDIO
- [EZC3 — EZ - CHARG3, Lda (15 sites, 15 pontos)](#opc-EZC3) · 1 MÉDIO
- [EZUR — Ezu Energia (2 sites, 4 pontos)](#opc-EZUR) · 1 ALTO
- [GRCA — GRCAPP (1 sites, 2 pontos)](#opc-GRCA) · 1 MÉDIO
- [IMAG — Image4all - Eficiência Energética, Comunicação e Imagem (5 sites, 9 pontos)](#opc-IMAG) · 1 MÉDIO
- [NEUR — Neureifen - Electric Mobility, Lda (4 sites, 8 pontos)](#opc-NEUR) · 1 MÉDIO
- [SOLX — SOLX (4 sites, 8 pontos)](#opc-SOLX) · 1 MÉDIO

<a id="opc-ATLA"></a>

<details open>
<summary><b>ATLA — Atlante (606 sites, 1396 pontos)</b> · 2 CRÍTICO, 2 ALTO, 6 MÉDIO, 4 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 417 de 1396 (29.9%). Exemplos: `PT*ATL*ECSC*00518*1`, `PT*ATL*ECSC*00518*2`, `PT*ATL*EALR*80001*1`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00518` | `PT*ATL*ECSC*00518*1` | iec62196T2 mode2AC1p: 230 V / 10 A / 7,40 kW (ratio 3,22) |
| `CSC-00518` | `PT*ATL*ECSC*00518*2` | iec62196T2 mode2AC1p: 230 V / 10 A / 7,40 kW (ratio 3,22) |
| `ALR-80001` | `PT*ATL*EALR*80001*1` | iec62196T2 mode3AC3p: 230 V / 10 A / 8 kW (ratio 2,01) |
| `ALR-80001` | `PT*ATL*EALR*80001*2` | iec62196T2 mode3AC3p: 230 V / 10 A / 8 kW (ratio 2,01) |
| `CSC-00511` | `PT*ATL*ECSC*00511*1` | iec62196T2 mode3AC3p: 230 V / 10 A / 7,40 kW (ratio 1,86) |
| `CSC-00511` | `PT*ATL*ECSC*00511*2` | iec62196T2 mode3AC3p: 230 V / 10 A / 7,40 kW (ratio 1,86) |
| `CSC-00519` | `PT*ATL*ECSC*00519*1` | iec62196T2 mode3AC3p: 230 V / 10 A / 7,40 kW (ratio 1,86) |
| `CSC-00519` | `PT*ATL*ECSC*00519*2` | iec62196T2 mode3AC3p: 230 V / 10 A / 7,40 kW (ratio 1,86) |
| … | … | +409 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

### [CRÍTICO] Conector incompatível com o modo de carga (AC/DC)
- **Regra (`mode_connector`, `nap`):** Tomada só-AC em `mode4DC`/`ccs` ou só-DC em `mode1`/`mode2`/`mode3`
- **Afetados:** 2 de 1396 (0.1%). Exemplos: `PT*ATL*ECBR*00090*3`, `PT*ATL*EPRT*00225*3`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00090` | `PT*ATL*ECBR*00090*3` | iec62196T2 em mode4DC |
| `PRT-00225` | `PT*ATL*EPRT*00225*3` | iec62196T2 em mode4DC |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 75 de 1396 (5.4%). Exemplos: `ALM-00092-01`, `ALM-00092-02`, `AMD-00095-01`

| site | tomada | detalhe |
|---|---|---|
| `ALM-00092` | `ALM-00092-01` | OSM 1000 V |
| `ALM-00092` | `ALM-00092-02` | OSM 1000 V |
| `AMD-00095` | `AMD-00095-01` | OSM 500 V |
| `AMD-00095` | `AMD-00095-02` | OSM 500 V |
| `AMD-00096` | `AMD-00096-01` | OSM 500 V |
| `AMD-00096` | `AMD-00096-02` | OSM 500 V |
| `ARC-00006` | `ARC-00006-01` | OSM 500 V |
| `BGC-00028` | `BGC-00028-01` | OSM 750 V; Volt-E ST36STAT (750 V) |
| … | … | +67 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

### [ALTO] Tensão predefinida (750 V / 600 V) em conector DC
- **Regra (`dc_placeholder_v`, `nap`):** Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)
- **Afetados:** 27 de 1396 (1.9%). Exemplos: `PT*ATL*EAMD*00095*1`, `PT*ATL*EAMD*00095*2`, `PT*ATL*EAMD*00096*1`

| site | tomada | detalhe |
|---|---|---|
| `AMD-00095` | `PT*ATL*EAMD*00095*1` | chademo: 750 V |
| `AMD-00095` | `PT*ATL*EAMD*00095*2` | iec62196T2COMBO: 750 V |
| `AMD-00096` | `PT*ATL*EAMD*00096*1` | chademo: 750 V |
| `AMD-00096` | `PT*ATL*EAMD*00096*2` | iec62196T2COMBO: 750 V |
| `AMD-00104` | `PT*ATL*EAMD*00104*1` | iec62196T2COMBO: 750 V |
| `ARC-00006` | `PT*ATL*EARC*00006*1` | chademo: 750 V |
| `ARC-00006` | `PT*ATL*EARC*00006*2` | iec62196T2COMBO: 750 V |
| `BGC-00017` | `PT*ATL*EBGC*00017*1` | iec62196T2COMBO: 600 V |
| … | … | +19 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 186 de 1396 (13.3%). Exemplos: `PT*ATL*EACH*00042*1`, `PT*ATL*EACH*00042*2`, `PT*ATL*EOBD*00026*1`

| site | tomada | detalhe |
|---|---|---|
| `ACH-00042` | `PT*ATL*EACH*00042*1` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 40 kW (ratio 0,13) |
| `ACH-00042` | `PT*ATL*EACH*00042*2` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 40 kW (ratio 0,13) |
| `OBD-00026` | `PT*ATL*EOBD*00026*1` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 50 kW (ratio 0,17) |
| `OBD-00026` | `PT*ATL*EOBD*00026*2` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 50 kW (ratio 0,17) |
| `CSC-00569` | `PT*ATL*ECSC*00569*1` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 55 kW (ratio 0,18) |
| `CSC-00569` | `PT*ATL*ECSC*00569*2` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 55 kW (ratio 0,18) |
| `CVD-00006` | `PT*ATL*ECVD*00006*1` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 55 kW (ratio 0,18) |
| `CVD-00006` | `PT*ATL*ECVD*00006*2` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 55 kW (ratio 0,18) |
| … | … | +178 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

### [MÉDIO] Teto de potência da tomada DC excedido
- **Regra (`plug_cap_dc`, `nap`):** Potência declarada acima do limite da família de tomada DC
- **Afetados:** 8 de 1396 (0.6%). Exemplos: `PT*ATL*EPBL*00043*1`, `PT*ATL*EPBL*00043*2`, `PT*ATL*EPBL*00044*1`

| site | tomada | detalhe |
|---|---|---|
| `PBL-00043` | `PT*ATL*EPBL*00043*1` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `PBL-00043` | `PT*ATL*EPBL*00043*2` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `PBL-00044` | `PT*ATL*EPBL*00044*1` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `PBL-00044` | `PT*ATL*EPBL*00044*2` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `PBL-00045` | `PT*ATL*EPBL*00045*1` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `PBL-00045` | `PT*ATL*EPBL*00045*2` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `PBL-00046` | `PT*ATL*EPBL*00046*1` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `PBL-00046` | `PT*ATL*EPBL*00046*2` | iec62196T2COMBO: 600 kW > teto DC 500 kW |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 6 de 1396 (0.4%). Exemplos: `PT*ATL*EALR*80001*1`, `PT*ATL*EALR*80001*2`, `PT*ATL*ECSC*00511*1`

| site | tomada | detalhe |
|---|---|---|
| `ALR-80001` | `PT*ATL*EALR*80001*1` | 8 kW a 230 V em mode3AC3p |
| `ALR-80001` | `PT*ATL*EALR*80001*2` | 8 kW a 230 V em mode3AC3p |
| `CSC-00511` | `PT*ATL*ECSC*00511*1` | 7,40 kW a 230 V em mode3AC3p |
| `CSC-00511` | `PT*ATL*ECSC*00511*2` | 7,40 kW a 230 V em mode3AC3p |
| `CSC-00519` | `PT*ATL*ECSC*00519*1` | 7,40 kW a 230 V em mode3AC3p |
| `CSC-00519` | `PT*ATL*ECSC*00519*2` | 7,40 kW a 230 V em mode3AC3p |

### [MÉDIO] Formato `socket` em carregamento DC
- **Regra (`format_mode`, `nap`):** `connector_format = socket` em `mode4DC` ou `ccs`
- **Afetados:** 2 de 1396 (0.1%). Exemplos: `PT*ATL*EPRT*00228*2`, `PT*ATL*ESNS*00014*1`

| site | tomada | detalhe |
|---|---|---|
| `PRT-00228` | `PT*ATL*EPRT*00228*2` | socket em mode4DC |
| `SNS-00014` | `PT*ATL*ESNS*00014*1` | socket em mode4DC |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 606 (0.2%). Exemplos: `LSB-00661`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00661` | `` | Lisboa -> Amadora (6.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 20 de 606 (3.3%). Exemplos: `ABT-00030`, `ABT-00034`, `ALM-80024`

| site | tomada | detalhe |
|---|---|---|
| `ABT-00030` | `` | 100,0% avariado em 24.76 dias |
| `ABT-00034` | `` | 100,0% avariado em 24.76 dias |
| `ALM-80024` | `` | 100,0% avariado em 24.76 dias |
| `ASL-80003` | `` | 100,0% avariado em 24.76 dias |
| `BRB-00003` | `` | 100,0% avariado em 24.76 dias |
| `ETZ-00023` | `` | 100,0% avariado em 24.76 dias |
| `LRS-80005` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00661` | `` | 100,0% avariado em 24.76 dias |
| … | … | +12 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 126 de 606 (20.8%). Exemplos: `ABT-00034`, `ACH-00023`, `ACH-00024`

| site | tomada | detalhe |
|---|---|---|
| `ABT-00034` | `` | «Atlante Infra Portugal S.A.» (modal: «Atlante») |
| `ACH-00023` | `` | «Atlante Infra Portugal, S.A» (modal: «Atlante») |
| `ACH-00024` | `` | «Atlante Infra Portugal, S.A» (modal: «Atlante») |
| `ACH-00029` | `` | «Atlante Infra Portugal, S.A» (modal: «Atlante») |
| `ACH-00033` | `` | «Atlante Infra Portugal, S.A» (modal: «Atlante») |
| `AJT-00011` | `` | «Atlante Infra Portugal, S.A» (modal: «Atlante») |
| `AMD-00104` | `` | «Atlante Infra Portugal S.a.» (modal: «Atlante») |
| `AMT-00042` | `` | «Atlante Infra Portugal, S.A» (modal: «Atlante») |
| … | … | +118 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 53 de 1396 (3.8%). Exemplos: `PT*ATL*EAMD*00123*1`, `PT*ATL*EAMD*00123*2`, `PT*ATL*ECBR*00174*1`

| site | tomada | detalhe |
|---|---|---|
| `AMD-00123` | `PT*ATL*EAMD*00123*1` | iec62196T2COMBO: usage_type vazio |
| `AMD-00123` | `PT*ATL*EAMD*00123*2` | iec62196T2COMBO: usage_type vazio |
| `CBR-00174` | `PT*ATL*ECBR*00174*1` | iec62196T2COMBO: usage_type vazio |
| `CBR-00174` | `PT*ATL*ECBR*00174*2` | iec62196T2COMBO: usage_type vazio |
| `CLD-00051` | `PT*ATL*ECLD*00051*1` | iec62196T2COMBO: usage_type vazio |
| `CLD-00051` | `PT*ATL*ECLD*00051*2` | iec62196T2COMBO: usage_type vazio |
| `CSC-00572` | `PT*ATL*ECSC*00572*1` | iec62196T2COMBO: usage_type vazio |
| `CSC-00572` | `PT*ATL*ECSC*00572*2` | iec62196T2COMBO: usage_type vazio |
| … | … | +45 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

### [BAIXO] Código postal fora do formato CP7 ou cidade em falta
- **Regra (`postcode_format`, `nap`):** `city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`
- **Afetados:** 1 de 606 (0.2%). Exemplos: `ALQ-00017`

| site | tomada | detalhe |
|---|---|---|
| `ALQ-00017` | `` | city=Alenquer postcode=2580 |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 537 de 1396 (38.5%). Exemplos: `ABF-00109-01`, `ABF-00109-02`, `ACB-00015-01`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00109` | `ABF-00109-01` | OSM 500 V |
| `ABF-00109` | `ABF-00109-02` | OSM 500 V |
| `ACB-00015` | `ACB-00015-01` | OSM 500 V |
| `ACB-00015` | `ACB-00015-02` | OSM 500 V |
| `ACH-00026` | `ACH-00026-01` | OSM 500 V |
| `ACH-00026` | `ACH-00026-02` | OSM 500 V |
| `ACH-00027` | `ACH-00027-01` | OSM 500 V |
| `ACH-00027` | `ACH-00027-02` | OSM 500 V |
| … | … | +529 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |

[↑ índice](#indice)

</details>

<a id="opc-CONT"></a>

<details open>
<summary><b>CONT — Modelo Continente Hipermercados, S.A. (564 sites, 1218 pontos)</b> · 2 CRÍTICO, 2 ALTO, 3 MÉDIO, 3 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 352 de 1218 (28.9%). Exemplos: `PT*CNT*E0001PL0011*1`, `PT*CNT*E0001PL0011*2`, `PT*CNT*E0001PL0012*1`

| site | tomada | detalhe |
|---|---|---|
| `0001PL0011` | `PT*CNT*E0001PL0011*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `0001PL0011` | `PT*CNT*E0001PL0011*2` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `0001PL0012` | `PT*CNT*E0001PL0012*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `0001PL0012` | `PT*CNT*E0001PL0012*2` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `0001PL0014` | `PT*CNT*E0001PL0014*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `0001PL0014` | `PT*CNT*E0001PL0014*2` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `0002PL0003` | `PT*CNT*E0002PL0003*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `0002PL0003` | `PT*CNT*E0002PL0003*2` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| … | … | +344 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [CRÍTICO] Tensão, corrente ou potência zero ou negativa
- **Regra (`vi_nonpositive`, `nap`):** `voltage <= 0`, `max_current <= 0` ou `max_power_w <= 0`
- **Afetados:** 60 de 1218 (4.9%). Exemplos: `PT*CNT*E0001PR0013*1`, `PT*CNT*E0001PR0013*2`, `PT*CNT*E0002PR0020*1`

| site | tomada | detalhe |
|---|---|---|
| `0001PR0013` | `PT*CNT*E0001PR0013*1` | V=0.0 I=0.0 P=120000.0 |
| `0001PR0013` | `PT*CNT*E0001PR0013*2` | V=0.0 I=0.0 P=120000.0 |
| `0002PR0020` | `PT*CNT*E0002PR0020*1` | V=0.0 I=0.0 P=120000.0 |
| `0002PR0020` | `PT*CNT*E0002PR0020*2` | V=0.0 I=0.0 P=120000.0 |
| `0004PR0004` | `PT*CNT*E0004PR0004*1` | V=0.0 I=0.0 P=120000.0 |
| `0004PR0004` | `PT*CNT*E0004PR0004*2` | V=0.0 I=0.0 P=120000.0 |
| `0004PR0005` | `PT*CNT*E0004PR0005*1` | V=0.0 I=0.0 P=120000.0 |
| `0004PR0005` | `PT*CNT*E0004PR0005*2` | V=0.0 I=0.0 P=120000.0 |
| … | … | +52 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 247 de 1218 (20.3%). Exemplos: `0001PR0035.01`, `0001PR0035.02`, `0001PR0036.01`

| site | tomada | detalhe |
|---|---|---|
| `0001PR0035` | `0001PR0035.01` | OSM 1000 V |
| `0001PR0035` | `0001PR0035.02` | OSM 1000 V |
| `0001PR0036` | `0001PR0036.01` | OSM 1000 V |
| `0001PR0036` | `0001PR0036.02` | OSM 1000 V |
| `0001PR0037` | `0001PR0037.01` | OSM 1000 V |
| `0001PR0037` | `0001PR0037.02` | OSM 1000 V |
| `0001PR0038` | `0001PR0038.01` | OSM 1000 V |
| `0001PR0038` | `0001PR0038.02` | OSM 1000 V |
| … | … | +239 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [ALTO] Coordenadas fora dos limites de Portugal
- **Regra (`outside_pt`, `caop`):** Latitude/longitude fora dos retângulos do Continente, dos Açores e da Madeira
- **Afetados:** 1 de 564 (0.2%). Exemplos: `E071PL0001`

| site | tomada | detalhe |
|---|---|---|
| `E071PL0001` | `` | lat=32.325184 lon=-64.713554 |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 290 de 1218 (23.8%). Exemplos: `PT*CNT*E1704PR0002*1`, `PT*CNT*E1704PR0003*1`, `PT*CNT*E0211PR0002*1`

| site | tomada | detalhe |
|---|---|---|
| `1704PR0002` | `PT*CNT*E1704PR0002*1` | iec62196T2COMBO mode4DC: 1000 V / 133 A / 40 kW (ratio 0,30) |
| `1704PR0003` | `PT*CNT*E1704PR0003*1` | iec62196T2COMBO mode4DC: 1000 V / 133 A / 40 kW (ratio 0,30) |
| `0211PR0002` | `PT*CNT*E0211PR0002*1` | iec62196T2COMBO mode4DC: 1000 V / 350 A / 120 kW (ratio 0,34) |
| `0211PR0002` | `PT*CNT*E0211PR0002*2` | iec62196T2COMBO mode4DC: 1000 V / 350 A / 120 kW (ratio 0,34) |
| `0279PR0002` | `PT*CNT*E0279PR0002*1` | iec62196T2COMBO mode4DC: 1000 V / 350 A / 120 kW (ratio 0,34) |
| `0279PR0002` | `PT*CNT*E0279PR0002*2` | iec62196T2COMBO mode4DC: 1000 V / 350 A / 120 kW (ratio 0,34) |
| `0280PR0002` | `PT*CNT*E0280PR0002*1` | iec62196T2COMBO mode4DC: 1000 V / 350 A / 120 kW (ratio 0,34) |
| `0280PR0002` | `PT*CNT*E0280PR0002*2` | iec62196T2COMBO mode4DC: 1000 V / 350 A / 120 kW (ratio 0,34) |
| … | … | +282 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [MÉDIO] Conector DC sem tensão declarada
- **Regra (`dc_missing_v`, `nap`):** Conector DC sem `voltage` numérico positivo
- **Afetados:** 60 de 1218 (4.9%). Exemplos: `PT*CNT*E0001PR0013*1`, `PT*CNT*E0001PR0013*2`, `PT*CNT*E0002PR0020*1`

| site | tomada | detalhe |
|---|---|---|
| `0001PR0013` | `PT*CNT*E0001PR0013*1` | iec62196T2COMBO: sem tensão |
| `0001PR0013` | `PT*CNT*E0001PR0013*2` | iec62196T2COMBO: sem tensão |
| `0002PR0020` | `PT*CNT*E0002PR0020*1` | iec62196T2COMBO: sem tensão |
| `0002PR0020` | `PT*CNT*E0002PR0020*2` | iec62196T2COMBO: sem tensão |
| `0004PR0004` | `PT*CNT*E0004PR0004*1` | iec62196T2COMBO: sem tensão |
| `0004PR0004` | `PT*CNT*E0004PR0004*2` | iec62196T2COMBO: sem tensão |
| `0004PR0005` | `PT*CNT*E0004PR0005*1` | iec62196T2COMBO: sem tensão |
| `0004PR0005` | `PT*CNT*E0004PR0005*2` | iec62196T2COMBO: sem tensão |
| … | … | +52 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 23 de 564 (4.1%). Exemplos: `0001PR0030`, `0218PR0003`, `0255PR0002`

| site | tomada | detalhe |
|---|---|---|
| `0001PR0030` | `` | 100,0% avariado em 24.76 dias |
| `0218PR0003` | `` | 100,0% avariado em 24.76 dias |
| `0255PR0002` | `` | 100,0% avariado em 24.76 dias |
| `0256PL0001` | `` | 100,0% avariado em 24.76 dias |
| `0494PR0001` | `` | 100,0% avariado em 24.76 dias |
| `0494PR0002` | `` | 100,0% avariado em 24.76 dias |
| `0494PR0003` | `` | 100,0% avariado em 24.76 dias |
| `A0098PL0001` | `` | 100,0% avariado em 24.76 dias |
| … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [BAIXO] Site sem `operator_id` declarado no NAP
- **Regra (`missing_operator`, `nap`):** `operator_id` vazio ou nulo no NAP (também quando o site o deduz pelo EVSE)
- **Afetados:** 165 de 564 (29.3%). Exemplos: `0001PL0014`, `0001PR0009`, `0001PR0010`

| site | tomada | detalhe |
|---|---|---|
| `0001PL0014` | `` | 0001PL0014 |
| `0001PR0009` | `` | 0001PR0009 |
| `0001PR0010` | `` | 0001PR0010 |
| `0001PR0035` | `` | 0001PR0035 |
| `0001PR0036` | `` | 0001PR0036 |
| `0001PR0037` | `` | 0001PR0037 |
| `0001PR0038` | `` | 0001PR0038 |
| `0001PR0039` | `` | 0001PR0039 |
| … | … | +157 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 157 de 1218 (12.9%). Exemplos: `PT*CNT*E0001PR0035*1`, `PT*CNT*E0001PR0035*2`, `PT*CNT*E0001PR0036*1`

| site | tomada | detalhe |
|---|---|---|
| `0001PR0035` | `PT*CNT*E0001PR0035*1` | iec62196T2COMBO: usage_type vazio |
| `0001PR0035` | `PT*CNT*E0001PR0035*2` | iec62196T2COMBO: usage_type vazio |
| `0001PR0036` | `PT*CNT*E0001PR0036*1` | iec62196T2COMBO: usage_type vazio |
| `0001PR0036` | `PT*CNT*E0001PR0036*2` | iec62196T2COMBO: usage_type vazio |
| `0001PR0037` | `PT*CNT*E0001PR0037*1` | iec62196T2COMBO: usage_type vazio |
| `0001PR0037` | `PT*CNT*E0001PR0037*2` | iec62196T2COMBO: usage_type vazio |
| `0001PR0038` | `PT*CNT*E0001PR0038*1` | iec62196T2COMBO: usage_type vazio |
| `0001PR0038` | `PT*CNT*E0001PR0038*2` | iec62196T2COMBO: usage_type vazio |
| … | … | +149 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

### [BAIXO] Código postal fora do formato CP7 ou cidade em falta
- **Regra (`postcode_format`, `nap`):** `city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`
- **Afetados:** 35 de 564 (6.2%). Exemplos: `0001PL0014`, `0232PL0002`, `0232PR0003`

| site | tomada | detalhe |
|---|---|---|
| `0001PL0014` | `` | city=— postcode=— |
| `0232PL0002` | `` | city=— postcode=2725-537 |
| `0232PR0003` | `` | city=— postcode=2725-537 |
| `0246PR0003` | `` | city=— postcode=2710-140 |
| `0250PR0002` | `` | city=— postcode=— |
| `0261PL0001` | `` | city=— postcode=— |
| `0261PR0002` | `` | city=— postcode=— |
| `0375PR0002` | `` | city=Leiria postcode=— |
| … | … | +27 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |

[↑ índice](#indice)

</details>

<a id="opc-EPKS"></a>

<details open>
<summary><b>EPKS — Telpark (44 sites, 441 pontos)</b> · 2 CRÍTICO, 1 ALTO, 2 MÉDIO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 373 de 442 (84.4%). Exemplos: `PT*EPK*ELSB00918*2`, `PT*EPK*ELSB00917*2`, `PT*EPK*ELSB00918*1`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01482` | `PT*EPK*ELSB00918*2` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| `LSB-01482` | `PT*EPK*ELSB00917*2` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| `LSB-01482` | `PT*EPK*ELSB00918*1` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| `LSB-01482` | `PT*EPK*ELSB00919*2` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| `LSB-01482` | `PT*EPK*ELSB00916*2` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| `LSB-01482` | `PT*EPK*ELSB00919*1` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| `LSB-01482` | `PT*EPK*ELSB00916*1` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| `LSB-01482` | `PT*EPK*ELSB00917*1` | iec62196T2COMBO mode4DC: 400 V / 144 A / 100 kW (ratio 1,74) |
| … | … | +365 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EPKS)) |

### [CRÍTICO] Conector duplicado no mesmo ponto
- **Regra (`dup_connector`, `nap`):** Chave `(site_id, point_id, connector_type)` repetida
- **Afetados:** 1 de 442 (0.2%). Exemplos: `PT*EPK*ELALF002*1`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01476` | `PT*EPK*ELALF002*1` | iec62196T2COMBO repetido 2x no ponto |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 10 de 441 (2.3%). Exemplos: `4BEA03A0-2E2D-478C-803E-A9DC57426666`, `83CF5F97-F4A1-4FAD-AC09-8E374B559F3A`, `08930350-7946-4048-AD20-A5C5770681FE`

| site | tomada | detalhe |
|---|---|---|
| `AVR-00111` | `4BEA03A0-2E2D-478C-803E-A9DC57426666` | OSM 1000 V; Power Electronics NB 60 (1000 V) |
| `AVR-00111` | `83CF5F97-F4A1-4FAD-AC09-8E374B559F3A` | OSM 1000 V; Power Electronics NB 60 (1000 V) |
| `LSB-01482` | `08930350-7946-4048-AD20-A5C5770681FE` | OSM 1000 V; Alpitronic HYC_300 + Power Electronics NBw30 (1000 V) |
| `LSB-01482` | `38B59398-023C-4D04-B5CC-3F1F7BC6D5D2` | OSM 1000 V; Alpitronic HYC_300 + Power Electronics NBw30 (1000 V) |
| `LSB-01482` | `5EBE8A0A-BC75-4C9B-900D-08387AEE9892` | OSM 1000 V; Alpitronic HYC_300 + Power Electronics NBw30 (1000 V) |
| `LSB-01482` | `9DB3D8F0-76BF-4385-8D00-BC63F7BED40B` | OSM 1000 V; Alpitronic HYC_300 + Power Electronics NBw30 (1000 V) |
| `LSB-01482` | `BBDEEE91-B585-47C7-BF34-BED48982EA9A` | OSM 1000 V; Alpitronic HYC_300 + Power Electronics NBw30 (1000 V) |
| `LSB-01482` | `BC3A73AD-65C6-4C53-AB92-B223254FF1F4` | OSM 1000 V; Alpitronic HYC_300 + Power Electronics NBw30 (1000 V) |
| … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EPKS)) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 37 de 442 (8.4%). Exemplos: `PT*EPK*ECBR00163*1`, `PT*EPK*ECBR00162*1`, `PT*EPK*ECSC00065*1`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00167` | `PT*EPK*ECBR00163*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| `CBR-00167` | `PT*EPK*ECBR00162*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| `CSC-00577` | `PT*EPK*ECSC00065*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| `CSC-00577` | `PT*EPK*ECSC00066*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| `LSB-01470` | `PT*EPK*ELSB01149*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| `LSB-01470` | `PT*EPK*ELSB01236*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| `LSB-01470` | `PT*EPK*ELSB01145*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| `LSB-01482` | `PT*EPK*ELSB00920*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 30 kW (ratio 0,38) |
| … | … | +29 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EPKS)) |

### [MÉDIO] Contagem `n_points` incoerente com os pontos publicados
- **Regra (`counts_mismatch`, `nap`):** `n_points = 0`, sem linhas de ponto ou diferente de `point_id` distintos
- **Afetados:** 1 de 44 (2.3%). Exemplos: `LSB-01476`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01476` | `` | n_points=13 vs reais=12 |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 442 de 442 (100.0%). Exemplos: `PT*EPK*EAMD00044*1`, `PT*EPK*EAMD00043*1`, `PT*EPK*EAMD00042*1`

| site | tomada | detalhe |
|---|---|---|
| `AMD-00125` | `PT*EPK*EAMD00044*1` | iec62196T2: usage_type vazio |
| `AMD-00125` | `PT*EPK*EAMD00043*1` | iec62196T2: usage_type vazio |
| `AMD-00125` | `PT*EPK*EAMD00042*1` | iec62196T2: usage_type vazio |
| `AVR-00111` | `PT*EPK*EAVR00074*1` | iec62196T2: usage_type vazio |
| `AVR-00111` | `PT*EPK*EAVR00081*2` | iec62196T2COMBO: usage_type vazio |
| `AVR-00111` | `PT*EPK*EAVR00072*1` | iec62196T2: usage_type vazio |
| `AVR-00111` | `PT*EPK*EAVR00081*1` | iec62196T2COMBO: usage_type vazio |
| `AVR-00111` | `PT*EPK*EAVR00079*1` | iec62196T2: usage_type vazio |
| … | … | +434 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EPKS)) |

[↑ índice](#indice)

</details>

<a id="opc-REPS"></a>

<details open>
<summary><b>REPS — REPSOL Portuguesa Lda (235 sites, 608 pontos)</b> · 2 CRÍTICO, 2 ALTO, 4 MÉDIO, 3 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 192 de 608 (31.6%). Exemplos: `PT*REP*E18623*1`, `PT*REP*E18623*2`, `PT*REP*E18458*1`

| site | tomada | detalhe |
|---|---|---|
| `MCV-00011` | `PT*REP*E18623*1` | iec62196T2 mode2AC1p: 230 V / 32 A / 22 kW (ratio 2,99) |
| `MCV-00011` | `PT*REP*E18623*2` | iec62196T2 mode2AC1p: 230 V / 32 A / 22 kW (ratio 2,99) |
| `VGS-00023` | `PT*REP*E18458*1` | iec62196T2 mode2AC1p: 230 V / 32 A / 22 kW (ratio 2,99) |
| `STR-00078` | `PT*REP*E18337*1` | iec62196T2 mode2AC1p: 230 V / 63 A / 43 kW (ratio 2,97) |
| `PRT-00307` | `PT*REP*E*PRT*00307*01` | iec62196T2COMBO mode4DC: 400 V / 215 A / 150 kW (ratio 1,74) |
| `PRT-00307` | `PT*REP*E*PRT*00307*02` | iec62196T2COMBO mode4DC: 400 V / 215 A / 150 kW (ratio 1,74) |
| `VRL-00066` | `PT*REP*E18366*2` | iec62196T2COMBO mode2AC1p: 230 V / 150 A / 60 kW (ratio 1,74) |
| `PRT-00333` | `PT*REP*E*PRT*00333*01` | chademo mode4DC: 400 V / 72 A / 50 kW (ratio 1,74) |
| … | … | +184 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |

### [CRÍTICO] Conector incompatível com o modo de carga (AC/DC)
- **Regra (`mode_connector`, `nap`):** Tomada só-AC em `mode4DC`/`ccs` ou só-DC em `mode1`/`mode2`/`mode3`
- **Afetados:** 1 de 608 (0.2%). Exemplos: `PT*REP*E18366*2`

| site | tomada | detalhe |
|---|---|---|
| `VRL-00066` | `PT*REP*E18366*2` | iec62196T2COMBO em mode2AC1p |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 84 de 608 (13.8%). Exemplos: `ABF-00035-02`, `ALM-00042-02`, `ARC-00010-01`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00035` | `ABF-00035-02` | OSM 920 V |
| `ALM-00042` | `ALM-00042-02` | OSM 920 V |
| `ARC-00010` | `ARC-00010-01` | OSM 1000 V |
| `AVR-00034` | `AVR-00034-02` | OSM 920 V |
| `AVR-00038` | `AVR-00038-02` | OSM 920 V |
| `AVR-00041` | `AVR-00041-02` | OSM 750 V; Volt-E ST36STAT (750 V) |
| `BCL-00013` | `BCL-00013-02` | OSM 750 V; Volt-E ST30STAT (750 V) |
| `BGC-00007` | `BGC-00007-02` | OSM 920 V |
| … | … | +76 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |

### [ALTO] Tensão predefinida (750 V / 600 V) em conector DC
- **Regra (`dc_placeholder_v`, `nap`):** Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)
- **Afetados:** 8 de 608 (1.3%). Exemplos: `PT*REP*E*ALD*00012*02`, `PT*REP*E*AVR*00046*02`, `PT*REP*E*BRG*00118*02`

| site | tomada | detalhe |
|---|---|---|
| `ALD-00012` | `PT*REP*E*ALD*00012*02` | iec62196T2COMBO: 750 V |
| `AVR-00046` | `PT*REP*E*AVR*00046*02` | iec62196T2COMBO: 750 V |
| `BRG-00118` | `PT*REP*E*BRG*00118*02` | iec62196T2COMBO: 750 V |
| `GRD-00019` | `PT*REP*E*GRD*00019*02` | iec62196T2COMBO: 750 V |
| `LRA-00182` | `PT*REP*E*LRA*00182*02` | iec62196T2COMBO: 750 V |
| `ODV-00012` | `PT*REP*E*ODV*00012*02` | iec62196T2COMBO: 750 V |
| `PLM-00011` | `PT*REP*E*PLM*00011*02` | iec62196T2COMBO: 750 V |
| `TNV-00008` | `PT*REP*E*TNV*00008*02` | iec62196T2COMBO: 750 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 25 de 608 (4.1%). Exemplos: `PT*REP*E17436*2`, `PT*REP*E*STB*00023*02`, `PT*REP*E17532*1`

| site | tomada | detalhe |
|---|---|---|
| `GMR-00164` | `PT*REP*E17436*2` | chademo mode4DC: 800 V / 175 A / 60 kW (ratio 0,43) |
| `STB-00023` | `PT*REP*E*STB*00023*02` | iec62196T2COMBO mode4DC: 920 V / 150 A / 60 kW (ratio 0,43) |
| `SCR-00026` | `PT*REP*E17532*1` | iec62196T2COMBO mode4DC: 800 V / 325 A / 120 kW (ratio 0,46) |
| `SCR-00026` | `PT*REP*E17532*2` | iec62196T2COMBO mode4DC: 800 V / 325 A / 120 kW (ratio 0,46) |
| `VRL-00067` | `PT*REP*E18367*1` | iec62196T2COMBO mode4DC: 800 V / 325 A / 120 kW (ratio 0,46) |
| `VRL-00067` | `PT*REP*E18367*2` | iec62196T2COMBO mode4DC: 800 V / 325 A / 120 kW (ratio 0,46) |
| `ODV-00012` | `PT*REP*E*ODV*00012*02` | iec62196T2COMBO mode4DC: 750 V / 80 A / 30 kW (ratio 0,50) |
| `PLM-00011` | `PT*REP*E*PLM*00011*02` | iec62196T2COMBO mode4DC: 750 V / 80 A / 30 kW (ratio 0,50) |
| … | … | +17 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 235 (0.4%). Exemplos: `CBR-00084`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00084` | `` | Coimbra -> Soure (22.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 21 de 235 (8.9%). Exemplos: `ALQ-00011`, `BRR-00145`, `ELV-00006`

| site | tomada | detalhe |
|---|---|---|
| `ALQ-00011` | `` | 100,0% avariado em 24.76 dias |
| `BRR-00145` | `` | 100,0% avariado em 24.76 dias |
| `ELV-00006` | `` | 100,0% avariado em 24.76 dias |
| `EVR-00052` | `` | 100,0% avariado em 24.76 dias |
| `LRS-00093` | `` | 100,0% avariado em 24.76 dias |
| `LRS-00094` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00408` | `` | 100,0% avariado em 24.76 dias |
| `MGR-00018` | `` | 100,0% avariado em 24.76 dias |
| … | … | +13 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |

### [MÉDIO] Sufixo de tomada eMI3 diverge do `point_id`
- **Regra (`emi3_suffix`, `nap`):** Último segmento de `point_external_id` difere do sufixo numérico de `point_id`
- **Afetados:** 2 de 608 (0.3%). Exemplos: `PT*REP*E17563*2`, `PT*REP*E17563*1`

| site | tomada | detalhe |
|---|---|---|
| `OER-00279` | `PT*REP*E17563*2` | PT*REP*E17563*2 vs OER-00279-01 |
| `OER-00279` | `PT*REP*E17563*1` | PT*REP*E17563*1 vs OER-00279-02 |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 23 de 235 (9.8%). Exemplos: `ABT-00037`, `ALD-00012`, `AVR-00046`

| site | tomada | detalhe |
|---|---|---|
| `ABT-00037` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| `ALD-00012` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| `AVR-00046` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| `BRG-00118` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| `CBR-00084` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| `CBR-00151` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| `CSC-00070` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| `GRD-00019` | `` | «REPSOL PORTUGUESA LDA» (modal: «REPSOL Portuguesa Lda») |
| … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 27 de 608 (4.4%). Exemplos: `PT*REP*E18336*1`, `PT*REP*E18336*2`, `PT*REP*E18336*3`

| site | tomada | detalhe |
|---|---|---|
| `LLE-00265` | `PT*REP*E18336*1` | iec62196T2: usage_type vazio |
| `LLE-00265` | `PT*REP*E18336*2` | iec62196T2COMBO: usage_type vazio |
| `LLE-00265` | `PT*REP*E18336*3` | chademo: usage_type vazio |
| `LRA-00231` | `PT*REP*E18870*1` | iec62196T2COMBO: usage_type vazio |
| `LRA-00231` | `PT*REP*E18870*2` | iec62196T2COMBO: usage_type vazio |
| `LRA-00232` | `PT*REP*E18871*1` | chademo: usage_type vazio |
| `LRA-00232` | `PT*REP*E18871*2` | iec62196T2COMBO: usage_type vazio |
| `LRA-00233` | `PT*REP*E18872*1` | iec62196T2COMBO: usage_type vazio |
| … | … | +19 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 267 de 608 (43.9%). Exemplos: `ABF-00035-01`, `ABT-00036-02`, `ABT-00036-03`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00035` | `ABF-00035-01` | OSM 500 V |
| `ABT-00036` | `ABT-00036-02` | OSM 500 V |
| `ABT-00036` | `ABT-00036-03` | OSM 500 V |
| `ABT-00037` | `ABT-00037-02` | OSM 500 V |
| `ABT-00037` | `ABT-00037-03` | OSM 500 V |
| `ACH-00008` | `ACH-00008-01` | OSM 500 V |
| `ACH-00008` | `ACH-00008-02` | OSM 500 V |
| `ALM-00042` | `ALM-00042-01` | OSM 500 V |
| … | … | +259 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |

[↑ índice](#indice)

</details>

<a id="opc-TRUE"></a>

<details open>
<summary><b>TRUE — WOWPLUG (796 sites, 1593 pontos)</b> · 1 CRÍTICO, 1 ALTO, 3 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 64 de 1594 (4.0%). Exemplos: `PT*TRK*E*CSC*00432*01`, `PT*TRK*E*CSC*00432*02`, `PT*TRK*E*CSC*00552*01`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00432` | `PT*TRK*E*CSC*00432*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CSC-00432` | `PT*TRK*E*CSC*00432*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CSC-00552` | `PT*TRK*E*CSC*00552*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CSC-00552` | `PT*TRK*E*CSC*00552*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CSC-00557` | `PT*TRK*E*CSC*00557*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CSC-00557` | `PT*TRK*E*CSC*00557*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CSC-00567` | `PT*TRK*E*CSC*00567*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CSC-00567` | `PT*TRK*E*CSC*00567*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| … | … | +56 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TRUE)) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 3 de 1593 (0.2%). Exemplos: `SJM-00035-03`, `VNT-00006-01`, `VNT-00006-02`

| site | tomada | detalhe |
|---|---|---|
| `SJM-00035` | `SJM-00035-03` | OSM 950 V; Hellonext H2 60 (950 V) |
| `VNT-00006` | `VNT-00006-01` | OSM 1000 V |
| `VNT-00006` | `VNT-00006-02` | OSM 1000 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 10 de 1594 (0.6%). Exemplos: `PT*TRK*E*OFR*00008*01`, `PT*TRK*E*OFR*00008*02`, `PT*TRK*E*PCV*00006*01`

| site | tomada | detalhe |
|---|---|---|
| `OFR-00008` | `PT*TRK*E*OFR*00008*01` | iec62196T2COMBO mode4DC: 1000 V / 428 A / 150 kW (ratio 0,35) |
| `OFR-00008` | `PT*TRK*E*OFR*00008*02` | iec62196T2COMBO mode4DC: 1000 V / 428 A / 150 kW (ratio 0,35) |
| `PCV-00006` | `PT*TRK*E*PCV*00006*01` | iec62196T2COMBO mode4DC: 1000 V / 428 A / 150 kW (ratio 0,35) |
| `PCV-00006` | `PT*TRK*E*PCV*00006*02` | iec62196T2COMBO mode4DC: 1000 V / 428 A / 150 kW (ratio 0,35) |
| `STC-00012` | `PT*TRK*E*STC*00012*01` | iec62196T2COMBO mode4DC: 1000 V / 428 A / 150 kW (ratio 0,35) |
| `STC-00012` | `PT*TRK*E*STC*00012*02` | iec62196T2COMBO mode4DC: 1000 V / 428 A / 150 kW (ratio 0,35) |
| `SRN-00003` | `PT*TRK*E*SRN*00003*01` | iec62196T2COMBO mode4DC: 950 V / 288 A / 150 kW (ratio 0,55) |
| `SRN-00003` | `PT*TRK*E*SRN*00003*02` | iec62196T2COMBO mode4DC: 950 V / 288 A / 150 kW (ratio 0,55) |
| … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TRUE)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 796 (0.1%). Exemplos: `CSC-00465`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00465` | `` | Cascais -> Sintra (10.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 7 de 796 (0.9%). Exemplos: `CSC-00343`, `LSB-01413`, `SJM-00041`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00343` | `` | 100,0% avariado em 24.76 dias |
| `LSB-01413` | `` | 100,0% avariado em 24.76 dias |
| `SJM-00041` | `` | 100,0% avariado em 24.76 dias |
| `VNH-00004` | `` | 97,9% avariado em 24.76 dias |
| `VNT-00007` | `` | 91,4% avariado em 24.76 dias |
| `BRR-00086` | `` | 91,3% avariado em 24.76 dias |
| `OLH-00027` | `` | 82,7% avariado em 24.76 dias |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 76 de 1594 (4.8%). Exemplos: `PT*TRK*E*BJA*00071*01`, `PT*TRK*E*BJA*00071*02`, `PT*TRK*E*BJA*00072*01`

| site | tomada | detalhe |
|---|---|---|
| `BJA-00071` | `PT*TRK*E*BJA*00071*01` | iec62196T2: usage_type vazio |
| `BJA-00071` | `PT*TRK*E*BJA*00071*02` | iec62196T2: usage_type vazio |
| `BJA-00072` | `PT*TRK*E*BJA*00072*01` | iec62196T2: usage_type vazio |
| `BJA-00072` | `PT*TRK*E*BJA*00072*02` | iec62196T2: usage_type vazio |
| `BJA-00073` | `PT*TRK*E*BJA*00073*01` | iec62196T2: usage_type vazio |
| `BJA-00073` | `PT*TRK*E*BJA*00073*02` | iec62196T2: usage_type vazio |
| `CSC-00573` | `PT*TRK*E*CSC*00573*01` | iec62196T2: usage_type vazio |
| `CSC-00573` | `PT*TRK*E*CSC*00573*02` | iec62196T2: usage_type vazio |
| … | … | +68 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TRUE)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 12 de 1593 (0.8%). Exemplos: `CSC-00339-01`, `CSC-00339-02`, `LSB-01076-01`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00339` | `CSC-00339-01` | OSM 950 V; Hellonext H2 150 (950 V) |
| `CSC-00339` | `CSC-00339-02` | OSM 950 V; Hellonext H2 150 (950 V) |
| `LSB-01076` | `LSB-01076-01` | OSM 500 V |
| `LSB-01076` | `LSB-01076-02` | OSM 500 V |
| `PCV-00005` | `PCV-00005-01` | OSM 500 V |
| `SJM-00022` | `SJM-00022-01` | OSM 500 V |
| `SJM-00022` | `SJM-00022-03` | OSM 500 V |
| `SJM-00034` | `SJM-00034-01` | OSM 500 V |
| … | … | +4 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TRUE)) |

[↑ índice](#indice)

</details>

<a id="opc-HORZ"></a>

<details>
<summary><b>HORZ — Powerdot, S.A (813 sites, 2232 pontos)</b> · 2 CRÍTICO, 2 ALTO, 3 MÉDIO, 3 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 35 de 2232 (1.6%). Exemplos: `PT*HRZ*E*PMS*00003*01`, `PT*HRZ*E*PMS*00003*02`, `PT*HRZ*E*ALM*00062*01`

| site | tomada | detalhe |
|---|---|---|
| `PMS-00003` | `PT*HRZ*E*PMS*00003*01` | iec62196T2 mode2AC1p: 230 V / 16 A / 7,40 kW (ratio 2,01) |
| `PMS-00003` | `PT*HRZ*E*PMS*00003*02` | iec62196T2 mode2AC1p: 230 V / 16 A / 7,40 kW (ratio 2,01) |
| `ALM-00062` | `PT*HRZ*E*ALM*00062*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `ALM-00062` | `PT*HRZ*E*ALM*00062*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `AMD-00092` | `PT*HRZ*E*AMD*00092*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `BRG-00104` | `PT*HRZ*E*BRG*00104*01` | iec62196T2 mode3AC3p: 230 V / 16 A / 11 kW (ratio 1,73) |
| `BRG-00104` | `PT*HRZ*E*BRG*00104*02` | iec62196T2 mode3AC3p: 230 V / 16 A / 11 kW (ratio 1,73) |
| `BRG-00115` | `PT*HRZ*E*BRG*00115*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| … | … | +27 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |

### [CRÍTICO] Tensão acima de 1500 V (limite da baixa tensão)
- **Regra (`voltage_impossible`, `nap`):** `voltage > 1500 V`
- **Afetados:** 1 de 2232 (0.0%). Exemplos: `PT*HRZ*E*ASL*00037*01`

| site | tomada | detalhe |
|---|---|---|
| `ASL-00037` | `PT*HRZ*E*ASL*00037*01` | iec62196T2COMBO: 800250 V (> 1500 V) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 11 de 2232 (0.5%). Exemplos: `ABF-00055-02`, `CHV-00011-02`, `LRA-00061-03`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00055` | `ABF-00055-02` | OSM 500 V |
| `CHV-00011` | `CHV-00011-02` | OSM 1000 V |
| `LRA-00061` | `LRA-00061-03` | OSM 500 V |
| `MTS-00109` | `MTS-00109-01` | OSM 500 V |
| `MTS-00109` | `MTS-00109-03` | OSM 500 V |
| `SNS-00009` | `SNS-00009-03` | OSM 500 V |
| `SNS-00011` | `SNS-00011-01` | OSM 920 V; Delta Slim 100 (1000 V) |
| `STS-00020` | `STS-00020-04` | OSM 500 V |
| … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |

### [ALTO] Tensão predefinida (750 V / 600 V) em conector DC
- **Regra (`dc_placeholder_v`, `nap`):** Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)
- **Afetados:** 1 de 2232 (0.0%). Exemplos: `PT*HRZ*E*BCL*00020*01`

| site | tomada | detalhe |
|---|---|---|
| `BCL-00020` | `PT*HRZ*E*BCL*00020*01` | iec62196T2COMBO: 750 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 470 de 2232 (21.1%). Exemplos: `PT*HRZ*E*ASL*00037*01`, `PT*HRZ*E*MTA*00025*01`, `PT*HRZ*E*MTA*00025*03`

| site | tomada | detalhe |
|---|---|---|
| `ASL-00037` | `PT*HRZ*E*ASL*00037*01` | iec62196T2COMBO mode4DC: 800250 V / 250 A / 200 kW (ratio 0,00) |
| `MTA-00025` | `PT*HRZ*E*MTA*00025*01` | iec62196T2COMBO mode4DC: 920 V / 400 A / 50 kW (ratio 0,14) |
| `MTA-00025` | `PT*HRZ*E*MTA*00025*03` | iec62196T2COMBO mode4DC: 920 V / 400 A / 50 kW (ratio 0,14) |
| `OFR-00009` | `PT*HRZ*E*OFR*00009*01` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 60 kW (ratio 0,15) |
| `OFR-00009` | `PT*HRZ*E*OFR*00009*04` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 60 kW (ratio 0,15) |
| `ORM-00043` | `PT*HRZ*E*ORM*00043*01` | iec62196T2COMBO mode4DC: 920 V / 400 A / 60 kW (ratio 0,16) |
| `ORM-00043` | `PT*HRZ*E*ORM*00043*03` | iec62196T2COMBO mode4DC: 920 V / 400 A / 60 kW (ratio 0,16) |
| `FIG-00036` | `PT*HRZ*E*FIG*00036*01` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 80 kW (ratio 0,20) |
| … | … | +462 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 11 de 813 (1.4%). Exemplos: `AMD-00092`, `AMD-00093`, `AVR-00036`

| site | tomada | detalhe |
|---|---|---|
| `AMD-00092` | `` | Amadora -> Oeiras (4.0 km) |
| `AMD-00093` | `` | Amadora -> Oeiras (4.0 km) |
| `AVR-00036` | `` | Aveiro -> Estarreja (16.0 km) |
| `CBR-00057` | `` | Coimbra -> Condeixa-a-Nova (12.0 km) |
| `CBR-00073` | `` | Coimbra -> Montemor-O-Velho (12.0 km) |
| `FAR-00028` | `` | Faro -> Silves (40.0 km) |
| `FAR-00033` | `` | Faro -> Silves (40.0 km) |
| `LSB-00491` | `` | Lisboa -> Loures (6.0 km) |
| … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 16 de 813 (2.0%). Exemplos: `AGD-00007`, `BCL-00022`, `BTC-90001`

| site | tomada | detalhe |
|---|---|---|
| `AGD-00007` | `` | 100,0% avariado em 24.76 dias |
| `BCL-00022` | `` | 100,0% avariado em 24.76 dias |
| `BTC-90001` | `` | 100,0% avariado em 24.76 dias |
| `LRA-00074` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00953` | `` | 100,0% avariado em 24.76 dias |
| `LSB-90056` | `` | 100,0% avariado em 24.76 dias |
| `PRT-90082` | `` | 100,0% avariado em 24.76 dias |
| `PTM-00042` | `` | 100,0% avariado em 24.76 dias |
| … | … | +8 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 146 de 2232 (6.5%). Exemplos: `PT*HRZ*E*ACB*00057*01`, `PT*HRZ*E*ACB*00057*02`, `PT*HRZ*E*ACB*00057*03`

| site | tomada | detalhe |
|---|---|---|
| `ACB-00057` | `PT*HRZ*E*ACB*00057*01` | iec62196T2COMBO: usage_type vazio |
| `ACB-00057` | `PT*HRZ*E*ACB*00057*02` | iec62196T2COMBO: usage_type vazio |
| `ACB-00057` | `PT*HRZ*E*ACB*00057*03` | iec62196T2COMBO: usage_type vazio |
| `AND-00032` | `PT*HRZ*E*AND*00032*01` | iec62196T2COMBO: usage_type vazio |
| `AND-00032` | `PT*HRZ*E*AND*00032*02` | iec62196T2COMBO: usage_type vazio |
| `ASL-00037` | `PT*HRZ*E*ASL*00037*01` | iec62196T2COMBO: usage_type vazio |
| `ASL-00037` | `PT*HRZ*E*ASL*00037*02` | iec62196T2COMBO: usage_type vazio |
| `ASL-00037` | `PT*HRZ*E*ASL*00037*03` | iec62196T2COMBO: usage_type vazio |
| … | … | +138 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |

### [BAIXO] `auth_methods` vazio ou `last_updated` inválido
- **Regra (`metadata_missing`, `nap`):** `auth_methods` vazio ou `last_updated` omisso, futuro ou anterior a 2020
- **Afetados:** 3 de 813 (0.4%). Exemplos: `NLS-00005`, `NLS-00006`, `NLS-00007`

| site | tomada | detalhe |
|---|---|---|
| `NLS-00005` | `` | auth_methods vazio |
| `NLS-00006` | `` | auth_methods vazio |
| `NLS-00007` | `` | auth_methods vazio |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 123 de 2232 (5.5%). Exemplos: `ACB-00021-02`, `ACB-00041-01`, `ACB-00041-03`

| site | tomada | detalhe |
|---|---|---|
| `ACB-00021` | `ACB-00021-02` | OSM 500 V |
| `ACB-00041` | `ACB-00041-01` | OSM 1000 V |
| `ACB-00041` | `ACB-00041-03` | OSM 1000 V |
| `AMD-00102` | `AMD-00102-01` | OSM 1000 V |
| `AMD-00102` | `AMD-00102-03` | OSM 1000 V |
| `ASL-00037` | `ASL-00037-02` | OSM 1000 V |
| `ASL-00037` | `ASL-00037-03` | OSM 1000 V |
| `ASL-00037` | `ASL-00037-04` | OSM 1000 V |
| … | … | +115 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |

[↑ índice](#indice)

</details>

<a id="opc-HEXA"></a>

<details>
<summary><b>HEXA — HEXAGONAL OCEAN, LDA (38 sites, 76 pontos)</b> · 1 CRÍTICO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 34 de 76 (44.7%). Exemplos: `PT*HEX*E*CSC*00074*01`, `PT*HEX*E*CSC*00074*02`, `PT*HEX*E*CSC*00075*01`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00074` | `PT*HEX*E*CSC*00074*01` | iec62196T2 mode2AC1p: 240 V / 32 A / 20 kW (ratio 2,60) |
| `CSC-00074` | `PT*HEX*E*CSC*00074*02` | iec62196T2 mode2AC1p: 240 V / 32 A / 20 kW (ratio 2,60) |
| `CSC-00075` | `PT*HEX*E*CSC*00075*01` | iec62196T2 mode2AC1p: 240 V / 32 A / 20 kW (ratio 2,60) |
| `CSC-00075` | `PT*HEX*E*CSC*00075*02` | iec62196T2 mode2AC1p: 240 V / 32 A / 20 kW (ratio 2,60) |
| `LSB-00820` | `PT*HEX*E*LSB*00820*01` | iec62196T2 mode3AC3p: 240 V / 16 A / 11 kW (ratio 1,65) |
| `LSB-00820` | `PT*HEX*E*LSB*00820*02` | iec62196T2 mode3AC3p: 240 V / 16 A / 11 kW (ratio 1,65) |
| `LSB-00821` | `PT*HEX*E*LSB*00821*01` | iec62196T2 mode3AC3p: 240 V / 16 A / 11 kW (ratio 1,65) |
| `LSB-00821` | `PT*HEX*E*LSB*00821*02` | iec62196T2 mode3AC3p: 240 V / 16 A / 11 kW (ratio 1,65) |
| … | … | +26 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HEXA)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 2 de 38 (5.3%). Exemplos: `GMR-00064`, `GMR-00067`

| site | tomada | detalhe |
|---|---|---|
| `GMR-00064` | `` | «Hexagonal Ocean» (modal: «HEXAGONAL OCEAN, LDA») |
| `GMR-00067` | `` | «Hexagonal Ocean» (modal: «HEXAGONAL OCEAN, LDA») |

[↑ índice](#indice)

</details>

<a id="opc-EMEL"></a>

<details>
<summary><b>EMEL — EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. (94 sites, 206 pontos)</b> · 1 CRÍTICO, 2 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 32 de 206 (15.5%). Exemplos: `PT*EML*E*LSB*00938*01`, `PT*EML*E*LSB*00938*02`, `PT*EML*E*LSB*01021*01`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00938` | `PT*EML*E*LSB*00938*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `LSB-00938` | `PT*EML*E*LSB*00938*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `LSB-01021` | `PT*EML*E*LSB*01021*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `LSB-01021` | `PT*EML*E*LSB*01021*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `LSB-01022` | `PT*EML*E*LSB*01022*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `LSB-01022` | `PT*EML*E*LSB*01022*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `LSB-01023` | `PT*EML*E*LSB*01023*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `LSB-01023` | `PT*EML*E*LSB*01023*02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| … | … | +24 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EMEL)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 6 de 94 (6.4%). Exemplos: `LSB-01174`, `LSB-01175`, `LSB-01176`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01174` | `` | Lisboa -> Amadora (4.0 km) |
| `LSB-01175` | `` | Lisboa -> Amadora (4.0 km) |
| `LSB-01176` | `` | Lisboa -> Amadora (4.0 km) |
| `LSB-01177` | `` | Lisboa -> Amadora (4.0 km) |
| `LSB-01178` | `` | Lisboa -> Amadora (4.0 km) |
| `LSB-01179` | `` | Lisboa -> Amadora (4.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 9 de 94 (9.6%). Exemplos: `LSB-00353`, `LSB-00360`, `LSB-00394`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00353` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00360` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00394` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00395` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00396` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00397` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00398` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00455` | `` | 100,0% avariado em 24.76 dias |
| … | … | +1 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EMEL)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 3 de 94 (3.2%). Exemplos: `LSB-00455`, `LSB-00456`, `LSB-00457`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00455` | `` | «EMEL» (modal: «EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A.») |
| `LSB-00456` | `` | «EMEL» (modal: «EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A.») |
| `LSB-00457` | `` | «EMEL» (modal: «EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A.») |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 26 de 206 (12.6%). Exemplos: `PT*EML*E*LSB*01446*01`, `PT*EML*E*LSB*01446*02`, `PT*EML*E*LSB*01452*01`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01446` | `PT*EML*E*LSB*01446*01` | iec62196T2: usage_type vazio |
| `LSB-01446` | `PT*EML*E*LSB*01446*02` | iec62196T2: usage_type vazio |
| `LSB-01452` | `PT*EML*E*LSB*01452*01` | iec62196T2: usage_type vazio |
| `LSB-01452` | `PT*EML*E*LSB*01452*02` | iec62196T2: usage_type vazio |
| `LSB-01453` | `PT*EML*E*LSB*01453*01` | iec62196T2: usage_type vazio |
| `LSB-01453` | `PT*EML*E*LSB*01453*02` | iec62196T2: usage_type vazio |
| `LSB-01495` | `PT*EML*E*LSB*01495*01` | iec62196T2: usage_type vazio |
| `LSB-01495` | `PT*EML*E*LSB*01495*02` | iec62196T2: usage_type vazio |
| … | … | +18 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EMEL)) |

[↑ índice](#indice)

</details>

<a id="opc-GLPP"></a>

<details>
<summary><b>GLPP — Galp Power OPC (1665 sites, 3554 pontos)</b> · 3 CRÍTICO, 2 ALTO, 5 MÉDIO, 4 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 9 de 3556 (0.3%). Exemplos: `PT*GLP*EEVR*80003*01`, `PT*GLP*EEVR*80003*02`, `PT*GLP*EVFR*00097*01`

| site | tomada | detalhe |
|---|---|---|
| `EVR-80003` | `PT*GLP*EEVR*80003*01` | iec62196T2 mode2AC1p: 400 V / 32 A / 22 kW (ratio 1,72) |
| `EVR-80003` | `PT*GLP*EEVR*80003*02` | iec62196T2 mode2AC1p: 400 V / 32 A / 22 kW (ratio 1,72) |
| `VFR-00097` | `PT*GLP*EVFR*00097*01` | iec62196T2 mode2AC1p: 400 V / 32 A / 22 kW (ratio 1,72) |
| `VIZ-00015` | `PT*GLP*EVIZ*00015*01` | iec62196T2 mode2AC1p: 400 V / 32 A / 22 kW (ratio 1,72) |
| `LGS-00013` | `PT*GLP*ELGS*00013*02` | iec62196T2 mode3AC3p: 240 V / 32 A / 22 kW (ratio 1,65) |
| `LGS-00014` | `PT*GLP*ELGS*00014*02` | iec62196T2 mode3AC3p: 240 V / 32 A / 22 kW (ratio 1,65) |
| `LSB-00488` | `PT*GLP*ELSB*00488*01` | iec62196T2 mode3AC3p: 240 V / 16 A / 11 kW (ratio 1,65) |
| `LSB-00489` | `PT*GLP*ELSB*00489*01` | iec62196T2 mode3AC3p: 240 V / 16 A / 11 kW (ratio 1,65) |
| … | … | +1 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |

### [CRÍTICO] Conector incompatível com o modo de carga (AC/DC)
- **Regra (`mode_connector`, `nap`):** Tomada só-AC em `mode4DC`/`ccs` ou só-DC em `mode1`/`mode2`/`mode3`
- **Afetados:** 1 de 3556 (0.0%). Exemplos: `PT*GLP*EPVL*00007*03`

| site | tomada | detalhe |
|---|---|---|
| `PVL-00007` | `PT*GLP*EPVL*00007*03` | chademo em mode3AC3p |

### [CRÍTICO] Conector duplicado no mesmo ponto
- **Regra (`dup_connector`, `nap`):** Chave `(site_id, point_id, connector_type)` repetida
- **Afetados:** 1 de 3556 (0.0%). Exemplos: `PT*GLP*EABF*00061*01`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00061` | `PT*GLP*EABF*00061*01` | iec62196T2COMBO repetido 3x no ponto |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 25 de 3554 (0.7%). Exemplos: `ALB-00011-01`, `ALB-00011-02`, `LLE-00114-02`

| site | tomada | detalhe |
|---|---|---|
| `ALB-00011` | `ALB-00011-01` | OSM 500 V |
| `ALB-00011` | `ALB-00011-02` | OSM 500 V |
| `LLE-00114` | `LLE-00114-02` | OSM 500 V |
| `LLE-00115` | `LLE-00115-02` | OSM 500 V |
| `LLE-00116` | `LLE-00116-02` | OSM 500 V |
| `LLE-00117` | `LLE-00117-02` | OSM 500 V |
| `LLE-00119` | `LLE-00119-02` | OSM 500 V |
| `LLE-00120` | `LLE-00120-02` | OSM 500 V |
| … | … | +17 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |

### [ALTO] Coordenadas fora do distrito implicado pelo código do posto
- **Regra (`caop_district`, `caop`):** O polígono oficial da CAOP é de um distrito diferente do indicado pelo código no `site_id`
- **Afetados:** 1 de 1665 (0.1%). Exemplos: `TNV-00004`

| site | tomada | detalhe |
|---|---|---|
| `TNV-00004` | `` | Torres Novas (Santarém) -> Torres Vedras (Lisboa) (76.0 km) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 562 de 3556 (15.8%). Exemplos: `PT*GLP*ELSB*01124*01`, `PT*GLP*ELSB*01124*02`, `PT*GLP*ECBR*00164*01`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01124` | `PT*GLP*ELSB*01124*01` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 50 kW (ratio 0,12) |
| `LSB-01124` | `PT*GLP*ELSB*01124*02` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 50 kW (ratio 0,12) |
| `CBR-00164` | `PT*GLP*ECBR*00164*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `CBR-00164` | `PT*GLP*ECBR*00164*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `GDM-00077` | `PT*GLP*EGDM*00077*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `GDM-00077` | `PT*GLP*EGDM*00077*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `GDM-00078` | `PT*GLP*EGDM*00078*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `GDM-00078` | `PT*GLP*EGDM*00078*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| … | … | +554 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 6 de 3556 (0.2%). Exemplos: `PT*GLP*ELSB*00954*01`, `PT*GLP*ELSB*00954*02`, `PT*GLP*ELSB*00955*01`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00954` | `PT*GLP*ELSB*00954*01` | 3,70 kW a 240 V em mode3AC3p |
| `LSB-00954` | `PT*GLP*ELSB*00954*02` | 3,70 kW a 240 V em mode3AC3p |
| `LSB-00955` | `PT*GLP*ELSB*00955*01` | 3,70 kW a 240 V em mode3AC3p |
| `LSB-00955` | `PT*GLP*ELSB*00955*02` | 3,70 kW a 240 V em mode3AC3p |
| `LSB-00956` | `PT*GLP*ELSB*00956*01` | 3,70 kW a 240 V em mode3AC3p |
| `LSB-00956` | `PT*GLP*ELSB*00956*02` | 3,70 kW a 240 V em mode3AC3p |

### [MÉDIO] Formato `socket` em carregamento DC
- **Regra (`format_mode`, `nap`):** `connector_format = socket` em `mode4DC` ou `ccs`
- **Afetados:** 2 de 3556 (0.1%). Exemplos: `PT*GLP*EVFX*00066*01`, `PT*GLP*EVFX*00067*01`

| site | tomada | detalhe |
|---|---|---|
| `VFX-00066` | `PT*GLP*EVFX*00066*01` | socket em mode4DC |
| `VFX-00067` | `PT*GLP*EVFX*00067*01` | socket em mode4DC |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 8 de 1665 (0.5%). Exemplos: `AVR-00091`, `FLG-00034`, `LRS-90023`

| site | tomada | detalhe |
|---|---|---|
| `AVR-00091` | `` | Aveiro -> Murtosa (15.0 km) |
| `FLG-00034` | `` | Felgueiras -> Amarante (5.0 km) |
| `LRS-90023` | `` | Loures -> Lisboa (10.0 km) |
| `SJM-00047` | `` | São João da Madeira -> Oliveira de Azeméis (1.0 km) |
| `VIS-00064` | `` | Viseu -> Mortágua (45.0 km) |
| `VIS-00065` | `` | Viseu -> Mortágua (45.0 km) |
| `VIS-00066` | `` | Viseu -> Mortágua (45.0 km) |
| `VIS-00067` | `` | Viseu -> Mortágua (45.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 94 de 1665 (5.6%). Exemplos: `ACH-00037`, `ALB-00030`, `ALM-00084`

| site | tomada | detalhe |
|---|---|---|
| `ACH-00037` | `` | 100,0% avariado em 24.76 dias |
| `ALB-00030` | `` | 100,0% avariado em 24.76 dias |
| `ALM-00084` | `` | 100,0% avariado em 24.76 dias |
| `ALQ-00028` | `` | 100,0% avariado em 24.76 dias |
| `ALQ-00030` | `` | 100,0% avariado em 24.76 dias |
| `BBR-00012` | `` | 100,0% avariado em 24.76 dias |
| `BRG-00140` | `` | 100,0% avariado em 24.76 dias |
| `FLG-00034` | `` | 100,0% avariado em 24.76 dias |
| … | … | +86 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 110 de 1665 (6.6%). Exemplos: `ACB-00039`, `ACN-00012`, `ALM-00016`

| site | tomada | detalhe |
|---|---|---|
| `ACB-00039` | `` | «Galp Power» (modal: «Galp Power OPC») |
| `ACN-00012` | `` | «Galp Power» (modal: «Galp Power OPC») |
| `ALM-00016` | `` | «Galp Power» (modal: «Galp Power OPC») |
| `ALM-90027` | `` | «Galp Power» (modal: «Galp Power OPC») |
| `AMD-90017` | `` | «Galp Power» (modal: «Galp Power OPC») |
| `AMR-90001` | `` | «Galp Power» (modal: «Galp Power OPC») |
| `AND-90002` | `` | «Galp Power» (modal: «Galp Power OPC») |
| `ARV-00009` | `` | «Galp Power» (modal: «Galp Power OPC») |
| … | … | +102 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 190 de 3556 (5.3%). Exemplos: `PT*GLP*EABF*00209*01`, `PT*GLP*EABF*00209*02`, `PT*GLP*EABF*00210*01`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00209` | `PT*GLP*EABF*00209*01` | iec62196T2: usage_type vazio |
| `ABF-00209` | `PT*GLP*EABF*00209*02` | iec62196T2: usage_type vazio |
| `ABF-00210` | `PT*GLP*EABF*00210*01` | iec62196T2: usage_type vazio |
| `ABF-00210` | `PT*GLP*EABF*00210*02` | iec62196T2: usage_type vazio |
| `ABF-00211` | `PT*GLP*EABF*00211*01` | iec62196T2: usage_type vazio |
| `ABF-00211` | `PT*GLP*EABF*00211*02` | iec62196T2: usage_type vazio |
| `ABF-00212` | `PT*GLP*EABF*00212*01` | iec62196T2: usage_type vazio |
| `ABF-00212` | `PT*GLP*EABF*00212*02` | iec62196T2: usage_type vazio |
| … | … | +182 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |

### [BAIXO] Código postal fora do formato CP7 ou cidade em falta
- **Regra (`postcode_format`, `nap`):** `city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`
- **Afetados:** 3 de 1665 (0.2%). Exemplos: `LNH-00037`, `OER-00064`, `OVR-00054`

| site | tomada | detalhe |
|---|---|---|
| `LNH-00037` | `` | city=Lourinhã postcode=0 |
| `OER-00064` | `` | city=Oeiras postcode=2740 |
| `OVR-00054` | `` | city=Ovar postcode=380-225 |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 467 de 3554 (13.1%). Exemplos: `ABF-00061-01`, `ABF-00061-02`, `ABT-00012-01`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00061` | `ABF-00061-01` | OSM 1000 V |
| `ABF-00061` | `ABF-00061-02` | OSM 1000 V |
| `ABT-00012` | `ABT-00012-01` | OSM 1000 V |
| `ABT-00012` | `ABT-00012-02` | OSM 1000 V |
| `ABT-00013` | `ABT-00013-01` | OSM 1000 V |
| `ABT-00013` | `ABT-00013-02` | OSM 1000 V |
| `ACB-00024` | `ACB-00024-01` | OSM 1000 V |
| `ACB-00024` | `ACB-00024-02` | OSM 1000 V |
| … | … | +459 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |

[↑ índice](#indice)

</details>

<a id="opc-EDPC"></a>

<details>
<summary><b>EDPC — EDP Comercial (1686 sites, 3539 pontos)</b> · 1 CRÍTICO, 2 ALTO, 4 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 13 de 3539 (0.4%). Exemplos: `PT*EDP*EPTM*00063*1`, `PT*EDP*EPTM*00063*2`, `PT*EDP*EALM*00165*1`

| site | tomada | detalhe |
|---|---|---|
| `PTM-00063` | `PT*EDP*EPTM*00063*1` | iec62196T2 mode2AC1p: 230 V / 11 A / 7,40 kW (ratio 2,92) |
| `PTM-00063` | `PT*EDP*EPTM*00063*2` | iec62196T2 mode2AC1p: 230 V / 11 A / 7,40 kW (ratio 2,92) |
| `ALM-00165` | `PT*EDP*EALM*00165*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `ALM-00165` | `PT*EDP*EALM*00165*2` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `ALM-00180` | `PT*EDP*EALM*00180*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `ALM-00180` | `PT*EDP*EALM*00180*2` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `FIG-00074` | `PT*EDP*EFIG*00074*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `FIG-00074` | `PT*EDP*EFIG*00074*2` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| … | … | +5 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 31 de 3539 (0.9%). Exemplos: `PT-EDP-EACH-00041-1`, `PT-EDP-EACH-00041-2`, `PT-EDP-EASL-00018-2`

| site | tomada | detalhe |
|---|---|---|
| `ACH-00041` | `PT-EDP-EACH-00041-1` | OSM 1000 V |
| `ACH-00041` | `PT-EDP-EACH-00041-2` | OSM 1000 V |
| `ASL-00018` | `PT-EDP-EASL-00018-2` | OSM 750 V; Volt-E ST36STAT (750 V) |
| `BJA-00068` | `PT-EDP-EBJA-00068-1` | OSM 1000 V; Starcharge Jupiter V3 (1000 V) |
| `BJA-00068` | `PT-EDP-EBJA-00068-2` | OSM 1000 V; Starcharge Jupiter V3 (1000 V) |
| `CTB-00080` | `PT-EDP-ECTB-00080-1` | OSM 1000 V |
| `CTM-00012` | `PT-EDP-ECTM-00012-1` | OSM 1000 V; Starcharge Jupiter V3 (1000 V) |
| `CTM-00012` | `PT-EDP-ECTM-00012-2` | OSM 1000 V; Starcharge Jupiter V3 (1000 V) |
| … | … | +23 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |

### [ALTO] Coordenadas fora do distrito implicado pelo código do posto
- **Regra (`caop_district`, `caop`):** O polígono oficial da CAOP é de um distrito diferente do indicado pelo código no `site_id`
- **Afetados:** 3 de 1686 (0.2%). Exemplos: `AGD-00015`, `MMN-00011`, `VFX-00029`

| site | tomada | detalhe |
|---|---|---|
| `AGD-00015` | `` | Águeda (Aveiro) -> Vila Nova de Paiva (Viseu) (62.0 km) |
| `MMN-00011` | `` | Montemor-O-Novo (Évora) -> Ourique (Beja) (112.0 km) |
| `VFX-00029` | `` | Vila Franca de Xira (Lisboa) -> Benavente (Santarém) (9.0 km) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 767 de 3539 (21.7%). Exemplos: `PT*EDP*EBRG*00143*1`, `PT*EDP*EBRG*00143*2`, `PT*EDP*EABF*00115*1`

| site | tomada | detalhe |
|---|---|---|
| `BRG-00143` | `PT*EDP*EBRG*00143*1` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `BRG-00143` | `PT*EDP*EBRG*00143*2` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `ABF-00115` | `PT*EDP*EABF*00115*1` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |
| `ABF-00115` | `PT*EDP*EABF*00115*2` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |
| `ABF-00178` | `PT*EDP*EABF*00178*1` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |
| `ABF-00178` | `PT*EDP*EABF*00178*2` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |
| `ALM-00094` | `PT*EDP*EALM*00094*1` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |
| `ALM-00094` | `PT*EDP*EALM*00094*2` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |
| … | … | +759 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 4 de 3539 (0.1%). Exemplos: `PT*EDP*E*CSC*00512*01`, `PT*EDP*E*CSC*00513*01`, `PT*EDP*E*EPS*90001*01`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00512` | `PT*EDP*E*CSC*00512*01` | 3,70 kW a 230 V em mode3AC3p |
| `CSC-00513` | `PT*EDP*E*CSC*00513*01` | 3,70 kW a 230 V em mode3AC3p |
| `EPS-90001` | `PT*EDP*E*EPS*90001*01` | 3,70 kW a 240 V em mode3AC3p |
| `EPS-90001` | `PT*EDP*E*EPS*90001*02` | 3,70 kW a 240 V em mode3AC3p |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 23 de 1686 (1.4%). Exemplos: `ALM-00072`, `ALM-00083`, `ARC-00004`

| site | tomada | detalhe |
|---|---|---|
| `ALM-00072` | `` | Almada -> Seixal (4.0 km) |
| `ALM-00083` | `` | Almada -> Seixal (6.0 km) |
| `ARC-00004` | `` | Arouca -> Vale de Cambra (9.0 km) |
| `BRG-00095` | `` | Braga -> Vizela (22.0 km) |
| `BRG-00102` | `` | Braga -> Póvoa de Lanhoso (12.0 km) |
| `BRG-00129` | `` | Braga -> Terras de Bouro (30.0 km) |
| `BRG-00130` | `` | Braga -> Terras de Bouro (30.0 km) |
| `FAR-00032` | `` | Faro -> Olhão (7.0 km) |
| … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 136 de 1686 (8.1%). Exemplos: `ABF-00066`, `ABF-00094`, `ABF-00160`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00066` | `` | 100,0% avariado em 24.76 dias |
| `ABF-00094` | `` | 100,0% avariado em 24.76 dias |
| `ABF-00160` | `` | 100,0% avariado em 24.76 dias |
| `ABF-00196` | `` | 100,0% avariado em 24.76 dias |
| `ADL-90001` | `` | 100,0% avariado em 24.76 dias |
| `ALM-00034` | `` | 100,0% avariado em 24.76 dias |
| `ALM-00072` | `` | 100,0% avariado em 24.76 dias |
| `ALM-00093` | `` | 100,0% avariado em 24.76 dias |
| … | … | +128 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 108 de 3539 (3.1%). Exemplos: `PT*EDP*EABF*00190*1`, `PT*EDP*EABF*00190*2`, `PT*EDP*EABF*00191*1`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00190` | `PT*EDP*EABF*00190*1` | iec62196T2: usage_type vazio |
| `ABF-00190` | `PT*EDP*EABF*00190*2` | iec62196T2: usage_type vazio |
| `ABF-00191` | `PT*EDP*EABF*00191*1` | iec62196T2: usage_type vazio |
| `ABF-00191` | `PT*EDP*EABF*00191*2` | iec62196T2: usage_type vazio |
| `ABF-00192` | `PT*EDP*EABF*00192*1` | iec62196T2: usage_type vazio |
| `ABF-00192` | `PT*EDP*EABF*00192*2` | iec62196T2: usage_type vazio |
| `ABF-00196` | `PT*EDP*EABF*00196*1` | iec62196T2COMBO: usage_type vazio |
| `ABF-00196` | `PT*EDP*EABF*00196*2` | iec62196T2COMBO: usage_type vazio |
| … | … | +100 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 9 de 3539 (0.3%). Exemplos: `PT-EDP-ELRS-00058-2`, `PT-EDP-ELRS-00228-2`, `PT-EDP-ELSB-00400-1`

| site | tomada | detalhe |
|---|---|---|
| `LRS-00058` | `PT-EDP-ELRS-00058-2` | OSM 920 V; Efacec HV160 (920 V) |
| `LRS-00228` | `PT-EDP-ELRS-00228-2` | OSM 920 V; Efacec HV160 (920 V) |
| `LSB-00400` | `PT-EDP-ELSB-00400-1` | OSM 500 V |
| `MCD-00003` | `PT-EDP-EMCD-00003-1` | OSM 500 V |
| `MDL-00006` | `PT-EDP-EMDL-00006-1` | OSM 500 V |
| `MGD-00002` | `PT-EDP-EMGD-00002-1` | OSM 500 V |
| `STR-00022` | `PT-EDP-ESTR-00022-2` | OSM 920 V; Efacec HV160 (920 V) |
| `VND-00016` | `PT-EDP-EVND-00016-2` | OSM 1000 V |
| … | … | +1 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |

[↑ índice](#indice)

</details>

<a id="opc-TSLA"></a>

<details>
<summary><b>TSLA — Tesla (11 sites, 219 pontos)</b> · 2 CRÍTICO, 1 MÉDIO, 4 BAIXO</summary>

### [CRÍTICO] Conector incompatível com o modo de carga (AC/DC)
- **Regra (`mode_connector`, `nap`):** Tomada só-AC em `mode4DC`/`ccs` ou só-DC em `mode1`/`mode2`/`mode3`
- **Afetados:** 8 de 227 (3.5%). Exemplos: `PT*TSL*EA4SE5R`, `PT*TSL*EA6L26J`, `PT*TSL*EA4QKUJ`

| site | tomada | detalhe |
|---|---|---|
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4SE5R` | iec62196T2 em mode4DC |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA6L26J` | iec62196T2 em mode4DC |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4QKUJ` | iec62196T2 em mode4DC |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4S07A` | iec62196T2 em mode4DC |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA6H34B` | iec62196T2 em mode4DC |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4SCF7` | iec62196T2 em mode4DC |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4TPGB` | iec62196T2 em mode4DC |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4TMZG` | iec62196T2 em mode4DC |

### [CRÍTICO] Teto físico da tomada AC excedido
- **Regra (`plug_cap_ac`, `nap`):** Potência declarada excede o máximo físico da família de tomada AC
- **Afetados:** 8 de 227 (3.5%). Exemplos: `PT*TSL*EA4SE5R`, `PT*TSL*EA6L26J`, `PT*TSL*EA4QKUJ`

| site | tomada | detalhe |
|---|---|---|
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4SE5R` | iec62196T2: 150 kW > teto AC 50 kW |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA6L26J` | iec62196T2: 150 kW > teto AC 50 kW |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4QKUJ` | iec62196T2: 150 kW > teto AC 50 kW |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4S07A` | iec62196T2: 150 kW > teto AC 50 kW |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA6H34B` | iec62196T2: 150 kW > teto AC 50 kW |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4SCF7` | iec62196T2: 150 kW > teto AC 50 kW |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4TPGB` | iec62196T2: 150 kW > teto AC 50 kW |
| `fff4f058-9075-4833-96f5-e021cb263344` | `PT*TSL*EA4TMZG` | iec62196T2: 150 kW > teto AC 50 kW |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 211 de 227 (93.0%). Exemplos: `PT*TSL*EWGFNS4`, `PT*TSL*EWGFNS2`, `PT*TSL*EWGFW3T`

| site | tomada | detalhe |
|---|---|---|
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS4` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS2` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3T` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3V` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS3` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS1` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3R` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3W` | iec62196T2COMBO mode4DC: 1000 V / 1000 A / 500 kW (ratio 0,50) |
| … | … | +203 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 227 de 227 (100.0%). Exemplos: `PT*TSL*EWGFNS4`, `PT*TSL*EWGFNS2`, `PT*TSL*EWGFW3T`

| site | tomada | detalhe |
|---|---|---|
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS4` | iec62196T2COMBO: usage_type vazio |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS2` | iec62196T2COMBO: usage_type vazio |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3T` | iec62196T2COMBO: usage_type vazio |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3V` | iec62196T2COMBO: usage_type vazio |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS3` | iec62196T2COMBO: usage_type vazio |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFNS1` | iec62196T2COMBO: usage_type vazio |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3R` | iec62196T2COMBO: usage_type vazio |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `PT*TSL*EWGFW3W` | iec62196T2COMBO: usage_type vazio |
| … | … | +219 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |

### [BAIXO] Código postal fora do formato CP7 ou cidade em falta
- **Regra (`postcode_format`, `nap`):** `city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`
- **Afetados:** 11 de 11 (100.0%). Exemplos: `0cf4786b-f469-4eab-a793-fdc5b01e45a5`, `24a78962-ea22-4aa2-ad71-7413f8a68166`, `381a4acf-82a3-4799-bd23-291aa7c319a6`

| site | tomada | detalhe |
|---|---|---|
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `` | city=Guarda postcode=6300 |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `` | city=Castelo Branco postcode=6000 |
| `381a4acf-82a3-4799-bd23-291aa7c319a6` | `` | city=Fátima postcode=2495 |
| `5d5e47d0-3f5c-41c7-ba6d-d1abae061aba` | `` | city=Rio Tinto postcode=4435 |
| `64c0aa2c-eb2a-4bd8-b4ba-62d0e0b054ee` | `` | city=Caldas da Rainha postcode=2500 |
| `85086418-c731-4784-86cc-e0d004445db5` | `` | city=Ribeira de Pena postcode=4870 |
| `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4` | `` | city=Alcacer do Sal postcode=7580 |
| `d9df0db6-7829-4f68-be57-13dbb28dbae1` | `` | city=Almancil postcode=8135 |
| … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |

### [BAIXO] `auth_methods` vazio ou `last_updated` inválido
- **Regra (`metadata_missing`, `nap`):** `auth_methods` vazio ou `last_updated` omisso, futuro ou anterior a 2020
- **Afetados:** 11 de 11 (100.0%). Exemplos: `0cf4786b-f469-4eab-a793-fdc5b01e45a5`, `24a78962-ea22-4aa2-ad71-7413f8a68166`, `381a4acf-82a3-4799-bd23-291aa7c319a6`

| site | tomada | detalhe |
|---|---|---|
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | `` | auth_methods vazio |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `` | auth_methods vazio |
| `381a4acf-82a3-4799-bd23-291aa7c319a6` | `` | auth_methods vazio |
| `5d5e47d0-3f5c-41c7-ba6d-d1abae061aba` | `` | auth_methods vazio |
| `64c0aa2c-eb2a-4bd8-b4ba-62d0e0b054ee` | `` | auth_methods vazio |
| `85086418-c731-4784-86cc-e0d004445db5` | `` | auth_methods vazio |
| `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4` | `` | auth_methods vazio |
| `d9df0db6-7829-4f68-be57-13dbb28dbae1` | `` | auth_methods vazio |
| … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 205 de 219 (93.6%). Exemplos: `027ad7f9-f371-4437-a6da-0b6ec4da001f`, `1308d418-38eb-4487-87de-4d06b8321502`, `20814c94-f6cb-4278-87da-b41dc89ffdf6`

| site | tomada | detalhe |
|---|---|---|
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `027ad7f9-f371-4437-a6da-0b6ec4da001f` | OSM 500 V |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `1308d418-38eb-4487-87de-4d06b8321502` | OSM 500 V |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `20814c94-f6cb-4278-87da-b41dc89ffdf6` | OSM 500 V |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `23552859-f8f6-4239-b78f-582f2fbd652f` | OSM 500 V |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `48d6f9b9-a5d6-4ca4-85e1-ea56a8024cdb` | OSM 500 V |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `54e623d9-e36a-434e-9423-bffeb5a93cc4` | OSM 500 V |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `581b0e3c-7549-409c-9cb0-abbbf753919d` | OSM 500 V |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | `6252670b-f25f-4e3f-9814-a58718a255f2` | OSM 500 V |
| … | … | +197 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |

[↑ índice](#indice)

</details>

<a id="opc-CEPS"></a>

<details>
<summary><b>CEPS — Moeve (38 sites, 77 pontos)</b> · 2 CRÍTICO, 3 ALTO, 3 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 2 de 77 (2.6%). Exemplos: `PT*CPS*E*VLG*00063*01`, `PT*CPS*E*MTJ*00139*01`

| site | tomada | detalhe |
|---|---|---|
| `VLG-00063` | `PT*CPS*E*VLG*00063*01` | iec62196T2COMBO mode4DC: 400 V / 375 A / 300 kW (ratio 2,00) |
| `MTJ-00139` | `PT*CPS*E*MTJ*00139*01` | iec62196T2COMBO mode4DC: 400 V / 500 A / 300 kW (ratio 1,50) |

### [CRÍTICO] Tensão acima de 1500 V (limite da baixa tensão)
- **Regra (`voltage_impossible`, `nap`):** `voltage > 1500 V`
- **Afetados:** 2 de 77 (2.6%). Exemplos: `PT*CPS*E*VCT*00079*01`, `PT*CPS*E*VCT*00079*02`

| site | tomada | detalhe |
|---|---|---|
| `VCT-00079` | `PT*CPS*E*VCT*00079*01` | iec62196T2COMBO: 300000 V (> 1500 V) |
| `VCT-00079` | `PT*CPS*E*VCT*00079*02` | iec62196T2COMBO: 300000 V (> 1500 V) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 4 de 77 (5.2%). Exemplos: `LSB-01325-01`, `MTJ-00139-01`, `TVD-00096-01`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01325` | `LSB-01325-01` | OSM 1000 V; Alpitronic HYC_150 (1000 V) |
| `MTJ-00139` | `MTJ-00139-01` | OSM 1000 V; Alpitronic HYC_300 (1000 V) |
| `TVD-00096` | `TVD-00096-01` | OSM 1000 V; Alpitronic HYC_150 (1000 V) |
| `VLG-00063` | `VLG-00063-01` | OSM 1000 V; Alpitronic HYC_300 (1000 V) |

### [ALTO] Tensão predefinida (750 V / 600 V) em conector DC
- **Regra (`dc_placeholder_v`, `nap`):** Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)
- **Afetados:** 2 de 77 (2.6%). Exemplos: `PT*CPS*E*ADV*00019*05`, `PT*CPS*E*ADV*00019*06`

| site | tomada | detalhe |
|---|---|---|
| `ADV-00019` | `PT*CPS*E*ADV*00019*05` | iec62196T2COMBO: 600 V |
| `ADV-00019` | `PT*CPS*E*ADV*00019*06` | iec62196T2COMBO: 600 V |

### [ALTO] Coordenadas fora do distrito implicado pelo código do posto
- **Regra (`caop_district`, `caop`):** O polígono oficial da CAOP é de um distrito diferente do indicado pelo código no `site_id`
- **Afetados:** 1 de 38 (2.6%). Exemplos: `SPS-00010`

| site | tomada | detalhe |
|---|---|---|
| `SPS-00010` | `` | São Pedro do Sul (Viseu) -> Gondomar (Porto) (52.0 km) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 64 de 77 (83.1%). Exemplos: `PT*CPS*E*VCT*00079*01`, `PT*CPS*E*VCT*00079*02`, `PT*CPS*E*ABT*00017*01`

| site | tomada | detalhe |
|---|---|---|
| `VCT-00079` | `PT*CPS*E*VCT*00079*01` | iec62196T2COMBO mode4DC: 300000 V / 500 A / 300 kW (ratio 0,00) |
| `VCT-00079` | `PT*CPS*E*VCT*00079*02` | iec62196T2COMBO mode4DC: 300000 V / 500 A / 300 kW (ratio 0,00) |
| `ABT-00017` | `PT*CPS*E*ABT*00017*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `ABT-00017` | `PT*CPS*E*ABT*00017*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `ABT-00018` | `PT*CPS*E*ABT*00018*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `ABT-00018` | `PT*CPS*E*ABT*00018*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `FND-00013` | `PT*CPS*E*FND*00013*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `FND-00013` | `PT*CPS*E*FND*00013*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| … | … | +56 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CEPS)) |

### [MÉDIO] Teto de potência da tomada DC excedido
- **Regra (`plug_cap_dc`, `nap`):** Potência declarada acima do limite da família de tomada DC
- **Afetados:** 1 de 77 (1.3%). Exemplos: `PT*CPS*E*ADV*00019*06`

| site | tomada | detalhe |
|---|---|---|
| `ADV-00019` | `PT*CPS*E*ADV*00019*06` | iec62196T2COMBO: 600 kW > teto DC 500 kW |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 3 de 38 (7.9%). Exemplos: `FAR-00063`, `LGA-00037`, `LSB-01077`

| site | tomada | detalhe |
|---|---|---|
| `FAR-00063` | `` | Faro -> Lagoa (42.0 km) |
| `LGA-00037` | `` | Lagoa -> Silves (7.0 km) |
| `LSB-01077` | `` | Lisboa -> Loures (6.0 km) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 20 de 77 (26.0%). Exemplos: `PT*CPS*E*ADV*00019*01`, `PT*CPS*E*ADV*00019*02`, `PT*CPS*E*ADV*00019*03`

| site | tomada | detalhe |
|---|---|---|
| `ADV-00019` | `PT*CPS*E*ADV*00019*01` | iec62196T2COMBO: usage_type vazio |
| `ADV-00019` | `PT*CPS*E*ADV*00019*02` | iec62196T2COMBO: usage_type vazio |
| `ADV-00019` | `PT*CPS*E*ADV*00019*03` | iec62196T2COMBO: usage_type vazio |
| `ADV-00019` | `PT*CPS*E*ADV*00019*04` | iec62196T2COMBO: usage_type vazio |
| `ADV-00019` | `PT*CPS*E*ADV*00019*05` | iec62196T2COMBO: usage_type vazio |
| `ADV-00019` | `PT*CPS*E*ADV*00019*06` | iec62196T2COMBO: usage_type vazio |
| `ADV-00020` | `PT*CPS*E*ADV*00020*01` | iec62196T2COMBO: usage_type vazio |
| `ADV-00020` | `PT*CPS*E*ADV*00020*02` | iec62196T2COMBO: usage_type vazio |
| … | … | +12 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CEPS)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 2 de 77 (2.6%). Exemplos: `ADV-00019-05`, `ADV-00019-06`

| site | tomada | detalhe |
|---|---|---|
| `ADV-00019` | `ADV-00019-05` | OSM 1000 V; Ekoenergetyka SAT 400 + Ekoenergetyka SAT 600 HPC (1000 V) |
| `ADV-00019` | `ADV-00019-06` | OSM 1000 V; Ekoenergetyka SAT 400 + Ekoenergetyka SAT 600 HPC (1000 V) |

[↑ índice](#indice)

</details>

<a id="opc-ACCI"></a>

<details>
<summary><b>ACCI — ACCIONA (16 sites, 30 pontos)</b> · 1 CRÍTICO, 1 ALTO, 2 MÉDIO, 4 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 4 de 30 (13.3%). Exemplos: `PT*ACC*E8521`, `PT*ACC*E7479`, `PT*ACC*E3490`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00175` | `PT*ACC*E8521` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `CBR-00176` | `PT*ACC*E7479` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `SJP-00004` | `PT*ACC*E3490` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `VLG-00064` | `PT*ACC*E2551` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 30 (3.3%). Exemplos: `10`

| site | tomada | detalhe |
|---|---|---|
| `GRD-00044` | `10` | OSM 1000 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 10 de 30 (33.3%). Exemplos: `PT*ACC*E8585`, `PT*ACC*E2395`, `PT*ACC*E5841`

| site | tomada | detalhe |
|---|---|---|
| `VRL-00064` | `PT*ACC*E8585` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 200 kW (ratio 0,50) |
| `VRL-00064` | `PT*ACC*E2395` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 200 kW (ratio 0,50) |
| `LSB-01319` | `PT*ACC*E5841` | iec62196T2COMBO mode4DC: 920 V / 375 A / 175 kW (ratio 0,51) |
| `PRT-00361` | `PT*ACC*E4268` | iec62196T2COMBO mode4DC: 920 V / 375 A / 175 kW (ratio 0,51) |
| `VRL-00062` | `PT*ACC*E2117` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 200 kW (ratio 0,67) |
| `VRL-00062` | `PT*ACC*E9697` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 200 kW (ratio 0,67) |
| `VRL-00061` | `PT*ACC*E2092` | iec62196T2COMBO mode4DC: 1000 V / 215 A / 150 kW (ratio 0,70) |
| `VRL-00061` | `PT*ACC*E8972` | iec62196T2COMBO mode4DC: 1000 V / 215 A / 150 kW (ratio 0,70) |
| … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ACCI)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 7 de 16 (43.8%). Exemplos: `CRS-00005`, `CRS-00006`, `SJP-00005`

| site | tomada | detalhe |
|---|---|---|
| `CRS-00005` | `` | 100,0% avariado em 24.76 dias |
| `CRS-00006` | `` | 100,0% avariado em 24.76 dias |
| `SJP-00005` | `` | 100,0% avariado em 24.76 dias |
| `TBU-00011` | `` | 100,0% avariado em 24.76 dias |
| `TBU-00012` | `` | 100,0% avariado em 24.76 dias |
| `SJP-00004` | `` | 99,9% avariado em 24.76 dias |
| `VLG-00064` | `` | 96,7% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 1 de 16 (6.2%). Exemplos: `CBR-00176`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00176` | `` | «Acciona Recarga Portugal» (modal: «ACCIONA») |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 17 de 30 (56.7%). Exemplos: `PT*ACC*E8521`, `PT*ACC*E7479`, `PT*ACC*E3486`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00175` | `PT*ACC*E8521` | iec62196T2: usage_type vazio |
| `CBR-00176` | `PT*ACC*E7479` | iec62196T2: usage_type vazio |
| `CRS-00005` | `PT*ACC*E3486` | iec62196T2: usage_type vazio |
| `CRS-00005` | `PT*ACC*E3817` | iec62196T2: usage_type vazio |
| `CRS-00006` | `PT*ACC*E2451` | iec62196T2: usage_type vazio |
| `CRS-00006` | `PT*ACC*E8414` | iec62196T2: usage_type vazio |
| `SJP-00004` | `PT*ACC*E7473` | iec62196T2: usage_type vazio |
| `SJP-00004` | `PT*ACC*E3490` | iec62196T2: usage_type vazio |
| … | … | +9 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ACCI)) |

### [BAIXO] Código postal fora do formato CP7 ou cidade em falta
- **Regra (`postcode_format`, `nap`):** `city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`
- **Afetados:** 2 de 16 (12.5%). Exemplos: `CRS-00005`, `CRS-00006`

| site | tomada | detalhe |
|---|---|---|
| `CRS-00005` | `` | city=Carregal do Sal postcode=3430 |
| `CRS-00006` | `` | city=Carregal do Sal postcode=3430 |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 1 de 30 (3.3%). Exemplos: `11`

| site | tomada | detalhe |
|---|---|---|
| `GRD-00044` | `11` | OSM 500 V |

[↑ índice](#indice)

</details>

<a id="opc-NRGS"></a>

<details>
<summary><b>NRGS — Original Sunenergy, Lda (7 sites, 16 pontos)</b> · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 3 de 16 (18.8%). Exemplos: `PT*NRG*E*MDB*00004*03`, `PT*NRG*E*MDB*00004*04`, `PT*NRG*E*GRD*00021*02`

| site | tomada | detalhe |
|---|---|---|
| `MDB-00004` | `PT*NRG*E*MDB*00004*03` | iec60309x2single16 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `MDB-00004` | `PT*NRG*E*MDB*00004*04` | iec60309x2single16 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `GRD-00021` | `PT*NRG*E*GRD*00021*02` | chademo mode4DC: 500 V / 150 A / 100 kW (ratio 1,33) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 1 de 16 (6.2%). Exemplos: `PT*NRG*E*PLM*00025*02`

| site | tomada | detalhe |
|---|---|---|
| `PLM-00025` | `PT*NRG*E*PLM*00025*02` | chademo mode4DC: 920 V / 200 A / 120 kW (ratio 0,65) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 2 de 16 (12.5%). Exemplos: `EVR-00031-01`, `VCT-00041-01`

| site | tomada | detalhe |
|---|---|---|
| `EVR-00031` | `EVR-00031-01` | OSM 1000 V |
| `VCT-00041` | `VCT-00041-01` | OSM 1000 V |

[↑ índice](#indice)

</details>

<a id="opc-ECOI"></a>

<details>
<summary><b>ECOI — Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda (63 sites, 157 pontos)</b> · 1 CRÍTICO, 1 ALTO, 4 MÉDIO, 3 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 2 de 157 (1.3%). Exemplos: `PT*ECI*E*ORM*00046*01`, `PT*ECI*E*ORM*00046*02`

| site | tomada | detalhe |
|---|---|---|
| `ORM-00046` | `PT*ECI*E*ORM*00046*01` | iec62196T2COMBO mode4DC: 400 V / 193 A / 120 kW (ratio 1,55) |
| `ORM-00046` | `PT*ECI*E*ORM*00046*02` | iec62196T2COMBO mode4DC: 400 V / 193 A / 120 kW (ratio 1,55) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 2 de 157 (1.3%). Exemplos: `ORM-00046-01`, `ORM-00046-02`

| site | tomada | detalhe |
|---|---|---|
| `ORM-00046` | `ORM-00046-01` | OSM 1000 V |
| `ORM-00046` | `ORM-00046-02` | OSM 1000 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 25 de 157 (15.9%). Exemplos: `PT*ECI*E*ACN*00013*01`, `PT*ECI*E*ACN*00013*03`, `PT*ECI*E*MGR*00025*01`

| site | tomada | detalhe |
|---|---|---|
| `ACN-00013` | `PT*ECI*E*ACN*00013*01` | iec62196T2COMBO mode4DC: 920 V / 250 A / 60 kW (ratio 0,26) |
| `ACN-00013` | `PT*ECI*E*ACN*00013*03` | iec62196T2COMBO mode4DC: 920 V / 250 A / 60 kW (ratio 0,26) |
| `MGR-00025` | `PT*ECI*E*MGR*00025*01` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 100 kW (ratio 0,40) |
| `MGR-00025` | `PT*ECI*E*MGR*00025*02` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 100 kW (ratio 0,40) |
| `RMZ-00003` | `PT*ECI*E*RMZ*00003*01` | iec62196T2COMBO mode4DC: 920 V / 150 A / 60 kW (ratio 0,43) |
| `RMZ-00003` | `PT*ECI*E*RMZ*00003*02` | iec62196T2COMBO mode4DC: 920 V / 150 A / 60 kW (ratio 0,43) |
| `PVZ-00030` | `PT*ECI*E*PVZ*00030*01` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 100 kW (ratio 0,50) |
| `PVZ-00030` | `PT*ECI*E*PVZ*00030*02` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 100 kW (ratio 0,50) |
| … | … | +17 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ECOI)) |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 1 de 157 (0.6%). Exemplos: `PT*ECI*E*RMZ*00004*02`

| site | tomada | detalhe |
|---|---|---|
| `RMZ-00004` | `PT*ECI*E*RMZ*00004*02` | 7,40 kW a 240 V em mode3AC3p |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 2 de 63 (3.2%). Exemplos: `BRG-00090`, `BRG-00093`

| site | tomada | detalhe |
|---|---|---|
| `BRG-00090` | `` | Braga -> Fafe (23.0 km) |
| `BRG-00093` | `` | Braga -> Fafe (23.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 4 de 63 (6.3%). Exemplos: `ACN-00013`, `MLD-00029`, `MLD-00031`

| site | tomada | detalhe |
|---|---|---|
| `ACN-00013` | `` | 100,0% avariado em 24.76 dias |
| `MLD-00029` | `` | 96,6% avariado em 24.76 dias |
| `MLD-00031` | `` | 86,0% avariado em 24.76 dias |
| `RMZ-00004` | `` | 80,4% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 2 de 63 (3.2%). Exemplos: `RMZ-00003`, `RMZ-00004`

| site | tomada | detalhe |
|---|---|---|
| `RMZ-00003` | `` | «ECOINSIDE» (modal: «Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda») |
| `RMZ-00004` | `` | «ECOINSIDE» (modal: «Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda») |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 16 de 157 (10.2%). Exemplos: `PT*ECI*E*ACN*00016*01`, `PT*ECI*E*ACN*00016*02`, `PT*ECI*E*ACN*00017*01`

| site | tomada | detalhe |
|---|---|---|
| `ACN-00016` | `PT*ECI*E*ACN*00016*01` | iec62196T2: usage_type vazio |
| `ACN-00016` | `PT*ECI*E*ACN*00016*02` | iec62196T2: usage_type vazio |
| `ACN-00017` | `PT*ECI*E*ACN*00017*01` | iec62196T2: usage_type vazio |
| `ACN-00017` | `PT*ECI*E*ACN*00017*02` | iec62196T2: usage_type vazio |
| `ACN-00018` | `PT*ECI*E*ACN*00018*01` | iec62196T2: usage_type vazio |
| `ACN-00018` | `PT*ECI*E*ACN*00018*02` | iec62196T2: usage_type vazio |
| `ORM-00046` | `PT*ECI*E*ORM*00046*01` | iec62196T2COMBO: usage_type vazio |
| `ORM-00046` | `PT*ECI*E*ORM*00046*02` | iec62196T2COMBO: usage_type vazio |
| … | … | +8 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ECOI)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 8 de 157 (5.1%). Exemplos: `ACN-00013-01`, `ACN-00013-03`, `CLD-00025-01`

| site | tomada | detalhe |
|---|---|---|
| `ACN-00013` | `ACN-00013-01` | OSM 1000 V |
| `ACN-00013` | `ACN-00013-03` | OSM 1000 V |
| `CLD-00025` | `CLD-00025-01` | OSM 950 V; Hellonext H2 60 (950 V) |
| `CLD-00025` | `CLD-00025-02` | OSM 950 V; Hellonext H2 60 (950 V) |
| `STB-00059` | `STB-00059-01` | OSM 950 V; Hellonext H2 60 (950 V) |
| `STB-00059` | `STB-00059-02` | OSM 950 V; Hellonext H2 60 (950 V) |
| `VNG-00123` | `VNG-00123-01` | OSM 950 V; Hellonext H2 60 (950 V) |
| `VNG-00123` | `VNG-00123-02` | OSM 950 V; Hellonext H2 60 (950 V) |

[↑ índice](#indice)

</details>

<a id="opc-MLTR"></a>

<details>
<summary><b>MLTR — Galp | Mobiletric (108 sites, 222 pontos)</b> · 1 CRÍTICO, 3 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 2 de 222 (0.9%). Exemplos: `PT*MLT*ELSB*00296*01`, `PT*MLT*ECSC*00086*01`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00296` | `PT*MLT*ELSB*00296*01` | iec62196T2 mode3AC3p: 400 V / 16 A / 22 kW (ratio 1,98) |
| `CSC-00086` | `PT*MLT*ECSC*00086*01` | iec62196T2 mode3AC3p: 240 V / 16 A / 11 kW (ratio 1,65) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 18 de 222 (8.1%). Exemplos: `PT*MLT*EOER*00099*01`, `PT*MLT*EOER*00099*02`, `PT*MLT*EMTA*00004*01`

| site | tomada | detalhe |
|---|---|---|
| `OER-00099` | `PT*MLT*EOER*00099*01` | iec62196T2COMBO mode4DC: 950 V / 195 A / 60 kW (ratio 0,32) |
| `OER-00099` | `PT*MLT*EOER*00099*02` | iec62196T2COMBO mode4DC: 950 V / 195 A / 60 kW (ratio 0,32) |
| `MTA-00004` | `PT*MLT*EMTA*00004*01` | iec62196T2COMBO mode4DC: 950 V / 195 A / 90 kW (ratio 0,49) |
| `MTA-00004` | `PT*MLT*EMTA*00004*02` | iec62196T2COMBO mode4DC: 950 V / 195 A / 90 kW (ratio 0,49) |
| `MTA-00005` | `PT*MLT*EMTA*00005*02` | iec62196T2COMBO mode4DC: 950 V / 195 A / 90 kW (ratio 0,49) |
| `OER-00037` | `PT*MLT*EOER*00037*02` | iec62196T2COMBO mode4DC: 920 V / 350 A / 160 kW (ratio 0,50) |
| `OER-00038` | `PT*MLT*EOER*00038*02` | iec62196T2COMBO mode4DC: 920 V / 350 A / 160 kW (ratio 0,50) |
| `OER-00057` | `PT*MLT*EOER*00057*02` | iec62196T2COMBO mode4DC: 920 V / 350 A / 160 kW (ratio 0,50) |
| … | … | +10 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MLTR)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 108 (0.9%). Exemplos: `STB-00016`

| site | tomada | detalhe |
|---|---|---|
| `STB-00016` | `` | Setúbal -> Seixal (13.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 11 de 108 (10.2%). Exemplos: `LSB-00090`, `OER-00037`, `SNT-00011`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00090` | `` | 100,0% avariado em 24.76 dias |
| `OER-00037` | `` | 100,0% avariado em 24.76 dias |
| `SNT-00011` | `` | 100,0% avariado em 24.76 dias |
| `SNT-00012` | `` | 100,0% avariado em 24.76 dias |
| `SNT-00019` | `` | 100,0% avariado em 24.76 dias |
| `SNT-00022` | `` | 100,0% avariado em 24.76 dias |
| `STB-00016` | `` | 100,0% avariado em 24.76 dias |
| `VLS-00001` | `` | 100,0% avariado em 24.76 dias |
| … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MLTR)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 10 de 108 (9.3%). Exemplos: `FUN-00004`, `LSB-00296`, `LSB-00351`

| site | tomada | detalhe |
|---|---|---|
| `FUN-00004` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| `LSB-00296` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| `LSB-00351` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| `MRA-00002` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| `OER-00034` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| `OER-00038` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| `OER-00062` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| `OER-00099` | `` | «Mobiletric» (modal: «Galp \| Mobiletric») |
| … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MLTR)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 11 de 222 (5.0%). Exemplos: `OER-00038-02`, `OER-00057-02`, `OER-00099-01`

| site | tomada | detalhe |
|---|---|---|
| `OER-00038` | `OER-00038-02` | OSM 1000 V |
| `OER-00057` | `OER-00057-02` | OSM 1000 V |
| `OER-00099` | `OER-00099-01` | OSM 1000 V |
| `OER-00099` | `OER-00099-02` | OSM 1000 V |
| `PRT-00136` | `PRT-00136-01` | OSM 1000 V |
| `PRT-00136` | `PRT-00136-02` | OSM 1000 V |
| `PRT-00137` | `PRT-00137-01` | OSM 1000 V |
| `PRT-00137` | `PRT-00137-02` | OSM 1000 V |
| … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MLTR)) |

[↑ índice](#indice)

</details>

<a id="opc-GOLD"></a>

<details>
<summary><b>GOLD — Gold Energy (11 sites, 20 pontos)</b> · 1 CRÍTICO, 1 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 2 de 20 (10.0%). Exemplos: `PT*GLD*EVRL-00073-01`, `PT*GLD*EVRL-00073-02`

| site | tomada | detalhe |
|---|---|---|
| `VRL-00073` | `PT*GLD*EVRL-00073-01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |
| `VRL-00073` | `PT*GLD*EVRL-00073-02` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 2 de 11 (18.2%). Exemplos: `VRL-00072`, `VRL-00073`

| site | tomada | detalhe |
|---|---|---|
| `VRL-00072` | `` | 100,0% avariado em 24.76 dias |
| `VRL-00073` | `` | 100,0% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 2 de 11 (18.2%). Exemplos: `VRL-00072`, `VRL-00073`

| site | tomada | detalhe |
|---|---|---|
| `VRL-00072` | `` | «Goldenergy» (modal: «Gold Energy») |
| `VRL-00073` | `` | «Goldenergy» (modal: «Gold Energy») |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 4 de 20 (20.0%). Exemplos: `PT*GLD*EVRL-00072-01`, `PT*GLD*EVRL-00072-02`, `PT*GLD*EVRL-00073-01`

| site | tomada | detalhe |
|---|---|---|
| `VRL-00072` | `PT*GLD*EVRL-00072-01` | iec62196T2COMBO: usage_type vazio |
| `VRL-00072` | `PT*GLD*EVRL-00072-02` | iec62196T2COMBO: usage_type vazio |
| `VRL-00073` | `PT*GLD*EVRL-00073-01` | iec62196T2: usage_type vazio |
| `VRL-00073` | `PT*GLD*EVRL-00073-02` | iec62196T2: usage_type vazio |

[↑ índice](#indice)

</details>

<a id="opc-ALFA"></a>

<details>
<summary><b>ALFA — Alfa Energia (13 sites, 25 pontos)</b> · 1 CRÍTICO, 2 MÉDIO</summary>

### [CRÍTICO] Conector duplicado no mesmo ponto
- **Regra (`dup_connector`, `nap`):** Chave `(site_id, point_id, connector_type)` repetida
- **Afetados:** 1 de 26 (3.8%). Exemplos: `PT*ALF*E*FLG*00022*01`

| site | tomada | detalhe |
|---|---|---|
| `FLG-00022` | `PT*ALF*E*FLG*00022*01` | iec62196T2 repetido 2x no ponto |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 26 (7.7%). Exemplos: `PT*ALF*E*AND*00014*01`, `PT*ALF*E*AND*00014*02`

| site | tomada | detalhe |
|---|---|---|
| `AND-00014` | `PT*ALF*E*AND*00014*01` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 40 kW (ratio 0,20) |
| `AND-00014` | `PT*ALF*E*AND*00014*02` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 40 kW (ratio 0,20) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 13 (7.7%). Exemplos: `AND-00014`

| site | tomada | detalhe |
|---|---|---|
| `AND-00014` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-EVGR"></a>

<details>
<summary><b>EVGR — Green Evolut, LDA (6 sites, 10 pontos)</b> · 1 CRÍTICO</summary>

### [CRÍTICO] Conector duplicado no mesmo ponto
- **Regra (`dup_connector`, `nap`):** Chave `(site_id, point_id, connector_type)` repetida
- **Afetados:** 1 de 11 (9.1%). Exemplos: `PT*EGR*E*TVR*00024*01`

| site | tomada | detalhe |
|---|---|---|
| `TVR-00024` | `PT*EGR*E*TVR*00024*01` | iec62196T2 repetido 2x no ponto |

[↑ índice](#indice)

</details>

<a id="opc-FCTO"></a>

<details>
<summary><b>FCTO — Iberdrola | BP Pulse (352 sites, 823 pontos)</b> · 2 CRÍTICO, 4 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Conector incompatível com o modo de carga (AC/DC)
- **Regra (`mode_connector`, `nap`):** Tomada só-AC em `mode4DC`/`ccs` ou só-DC em `mode1`/`mode2`/`mode3`
- **Afetados:** 1 de 823 (0.1%). Exemplos: `PT*FCT*E*VFX*00152*02`

| site | tomada | detalhe |
|---|---|---|
| `VFX-00152` | `PT*FCT*E*VFX*00152*02` | domesticG em mode4DC |

### [CRÍTICO] Teto físico da tomada AC excedido
- **Regra (`plug_cap_ac`, `nap`):** Potência declarada excede o máximo físico da família de tomada AC
- **Afetados:** 1 de 823 (0.1%). Exemplos: `PT*FCT*E*VFX*00152*02`

| site | tomada | detalhe |
|---|---|---|
| `VFX-00152` | `PT*FCT*E*VFX*00152*02` | domesticG: 1000 kW > teto AC 7,40 kW |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 430 de 823 (52.2%). Exemplos: `PT*FCT*E*STS*00026*01`, `PT*FCT*E*STS*00026*03`, `PT*FCT*E*ACB*00033*03`

| site | tomada | detalhe |
|---|---|---|
| `STS-00026` | `PT*FCT*E*STS*00026*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 130 kW (ratio 0,26) |
| `STS-00026` | `PT*FCT*E*STS*00026*03` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 130 kW (ratio 0,26) |
| `ACB-00033` | `PT*FCT*E*ACB*00033*03` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `ACB-00033` | `PT*FCT*E*ACB*00033*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `ACB-00034` | `PT*FCT*E*ACB*00034*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `ACB-00034` | `PT*FCT*E*ACB*00034*03` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `ACB-00046` | `PT*FCT*E*ACB*00046*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `ACB-00046` | `PT*FCT*E*ACB*00046*03` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| … | … | +422 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |

### [MÉDIO] Teto de potência da tomada DC excedido
- **Regra (`plug_cap_dc`, `nap`):** Potência declarada acima do limite da família de tomada DC
- **Afetados:** 26 de 823 (3.2%). Exemplos: `PT*FCT*E*SXL*00076*01`, `PT*FCT*E*SXL*00076*02`, `PT*FCT*E*SXL*00077*01`

| site | tomada | detalhe |
|---|---|---|
| `SXL-00076` | `PT*FCT*E*SXL*00076*01` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `SXL-00076` | `PT*FCT*E*SXL*00076*02` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `SXL-00077` | `PT*FCT*E*SXL*00077*01` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `SXL-00077` | `PT*FCT*E*SXL*00077*02` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `VFX-00152` | `PT*FCT*E*VFX*00152*01` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `VFX-00153` | `PT*FCT*E*VFX*00153*01` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `VFX-00154` | `PT*FCT*E*VFX*00154*02` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| `VFX-00154` | `PT*FCT*E*VFX*00154*01` | iec62196T2COMBO: 600 kW > teto DC 500 kW |
| … | … | +18 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 15 de 352 (4.3%). Exemplos: `ELV-00017`, `LRS-00222`, `LRS-00223`

| site | tomada | detalhe |
|---|---|---|
| `ELV-00017` | `` | 100,0% avariado em 24.76 dias |
| `LRS-00222` | `` | 100,0% avariado em 24.76 dias |
| `LRS-00223` | `` | 100,0% avariado em 24.76 dias |
| `MGL-00024` | `` | 100,0% avariado em 24.76 dias |
| `SXL-00091` | `` | 100,0% avariado em 24.76 dias |
| `SXL-00092` | `` | 100,0% avariado em 24.76 dias |
| `LSB-01026` | `` | 97,9% avariado em 24.76 dias |
| `LSB-01027` | `` | 97,9% avariado em 24.76 dias |
| … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |

### [MÉDIO] Sufixo de tomada eMI3 diverge do `point_id`
- **Regra (`emi3_suffix`, `nap`):** Último segmento de `point_external_id` difere do sufixo numérico de `point_id`
- **Afetados:** 823 de 823 (100.0%). Exemplos: `PT*FCT*E*ACB*00027*01`, `PT*FCT*E*ACB*00027*02`, `PT*FCT*E*ACB*00033*02`

| site | tomada | detalhe |
|---|---|---|
| `ACB-00027` | `PT*FCT*E*ACB*00027*01` | PT*FCT*E*ACB*00027*01 vs 97 |
| `ACB-00027` | `PT*FCT*E*ACB*00027*02` | PT*FCT*E*ACB*00027*02 vs 98 |
| `ACB-00033` | `PT*FCT*E*ACB*00033*02` | PT*FCT*E*ACB*00033*02 vs 100 |
| `ACB-00033` | `PT*FCT*E*ACB*00033*03` | PT*FCT*E*ACB*00033*03 vs 101 |
| `ACB-00033` | `PT*FCT*E*ACB*00033*01` | PT*FCT*E*ACB*00033*01 vs 99 |
| `ACB-00034` | `PT*FCT*E*ACB*00034*01` | PT*FCT*E*ACB*00034*01 vs 102 |
| `ACB-00034` | `PT*FCT*E*ACB*00034*02` | PT*FCT*E*ACB*00034*02 vs 103 |
| `ACB-00034` | `PT*FCT*E*ACB*00034*03` | PT*FCT*E*ACB*00034*03 vs 104 |
| … | … | +815 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 28 de 352 (8.0%). Exemplos: `CBR-00168`, `CBR-00169`, `CBR-00170`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00168` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| `CBR-00169` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| `CBR-00170` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| `CBR-00171` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| `CBR-00172` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| `FAF-00027` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| `FAF-00028` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| `FAF-00029` | `` | «Iberdrola \| bp pulse» (modal: «Iberdrola \| BP Pulse») |
| … | … | +20 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 162 de 823 (19.7%). Exemplos: `PT*FCT*E*AND*00033*03`, `PT*FCT*E*AND*00033*01`, `PT*FCT*E*AND*00033*02`

| site | tomada | detalhe |
|---|---|---|
| `AND-00033` | `PT*FCT*E*AND*00033*03` | iec62196T2COMBO: usage_type vazio |
| `AND-00033` | `PT*FCT*E*AND*00033*01` | iec62196T2COMBO: usage_type vazio |
| `AND-00033` | `PT*FCT*E*AND*00033*02` | chademo: usage_type vazio |
| `AND-00034` | `PT*FCT*E*AND*00034*02` | chademo: usage_type vazio |
| `AND-00034` | `PT*FCT*E*AND*00034*01` | iec62196T2COMBO: usage_type vazio |
| `AND-00034` | `PT*FCT*E*AND*00034*03` | iec62196T2COMBO: usage_type vazio |
| `AND-00035` | `PT*FCT*E*AND*00035*02` | chademo: usage_type vazio |
| `AND-00035` | `PT*FCT*E*AND*00035*03` | iec62196T2COMBO: usage_type vazio |
| … | … | +154 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |

[↑ índice](#indice)

</details>

<a id="opc-KLCS"></a>

<details>
<summary><b>KLCS — KLC (93 sites, 114 pontos)</b> · 1 CRÍTICO, 5 MÉDIO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 1 de 114 (0.9%). Exemplos: `PT*KLS*E281*1`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01565` | `PT*KLS*E281*1` | iec62196T2 mode3AC3p: 230 V / 11 A / 7,40 kW (ratio 1,69) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 114 (1.8%). Exemplos: `PT*KLS*E*CLB*00010*01`, `PT*KLS*E*CLB*00012*01`

| site | tomada | detalhe |
|---|---|---|
| `CLB-00010` | `PT*KLS*E*CLB*00010*01` | iec62196T2 mode3AC3p: 400 V / 32 A / 7,40 kW (ratio 0,33) |
| `CLB-00012` | `PT*KLS*E*CLB*00012*01` | iec62196T2 mode3AC3p: 400 V / 32 A / 7,40 kW (ratio 0,33) |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 1 de 114 (0.9%). Exemplos: `PT*KLS*E281*1`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01565` | `PT*KLS*E281*1` | 7,40 kW a 230 V em mode3AC3p |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 93 (1.1%). Exemplos: `FAR-00100`

| site | tomada | detalhe |
|---|---|---|
| `FAR-00100` | `` | Faro -> Castro Marim (40.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 13 de 93 (14.0%). Exemplos: `CBR-00098`, `CSC-00582`, `FND-00037`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00098` | `` | 100,0% avariado em 24.76 dias |
| `CSC-00582` | `` | 100,0% avariado em 24.76 dias |
| `FND-00037` | `` | 100,0% avariado em 24.76 dias |
| `FND-00038` | `` | 100,0% avariado em 24.76 dias |
| `LOU-00023` | `` | 100,0% avariado em 24.76 dias |
| `LSB-01442` | `` | 100,0% avariado em 24.76 dias |
| `OER-00214` | `` | 100,0% avariado em 24.76 dias |
| `SLV-00013` | `` | 100,0% avariado em 24.76 dias |
| … | … | +5 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-KLCS)) |

### [MÉDIO] Sufixo de tomada eMI3 diverge do `point_id`
- **Regra (`emi3_suffix`, `nap`):** Último segmento de `point_external_id` difere do sufixo numérico de `point_id`
- **Afetados:** 1 de 114 (0.9%). Exemplos: `PT*KLS*E281*1`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01565` | `PT*KLS*E281*1` | PT*KLS*E281*1 vs 331 |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 15 de 114 (13.2%). Exemplos: `PT*KLS*E*ALJ*00005*01`, `PT*KLS*E*ALJ*00006*01`, `PT*KLS*E*CPV*00007*01`

| site | tomada | detalhe |
|---|---|---|
| `ALJ-00005` | `PT*KLS*E*ALJ*00005*01` | iec62196T2: usage_type vazio |
| `ALJ-00006` | `PT*KLS*E*ALJ*00006*01` | iec62196T2: usage_type vazio |
| `CPV-00007` | `PT*KLS*E*CPV*00007*01` | iec62196T2: usage_type vazio |
| `CSC-00582` | `PT*KLS*E*CSC*00582*01` | iec62196T2COMBO: usage_type vazio |
| `FAR-00100` | `PT*KLS*E*FAR*00100*01` | iec62196T2: usage_type vazio |
| `LOU-00022` | `PT*KLS*E*LOU*00022*01` | iec62196T2: usage_type vazio |
| `LOU-00023` | `PT*KLS*E*LOU*00023*01` | iec62196T2: usage_type vazio |
| `LOU-00024` | `PT*KLS*E*LOU*00024*01` | iec62196T2: usage_type vazio |
| … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-KLCS)) |

[↑ índice](#indice)

</details>

<a id="opc-EVIO"></a>

<details>
<summary><b>EVIO — EVIO - Electrical Mobility (20 sites, 31 pontos)</b> · 1 CRÍTICO, 1 ALTO, 2 MÉDIO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 1 de 31 (3.2%). Exemplos: `PT*EVI*E*TNV*00029*01`

| site | tomada | detalhe |
|---|---|---|
| `TNV-00029` | `PT*EVI*E*TNV*00029*01` | iec62196T2 mode3AC3p: 230 V / 32 A / 22 kW (ratio 1,73) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 3 de 31 (9.7%). Exemplos: `SNT-00153-01`, `SNT-00153-02`, `TNV-00027-01`

| site | tomada | detalhe |
|---|---|---|
| `SNT-00153` | `SNT-00153-01` | OSM 950 V; Hellonext H2 120 (950 V) |
| `SNT-00153` | `SNT-00153-02` | OSM 950 V; Hellonext H2 120 (950 V) |
| `TNV-00027` | `TNV-00027-01` | OSM 500 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 16 de 31 (51.6%). Exemplos: `PT*EVI*E*ETZ*00029*01`, `PT*EVI*E*ETZ*00029*02`, `PT*EVI*E*ETZ*00030*01`

| site | tomada | detalhe |
|---|---|---|
| `ETZ-00029` | `PT*EVI*E*ETZ*00029*01` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `ETZ-00029` | `PT*EVI*E*ETZ*00029*02` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `ETZ-00030` | `PT*EVI*E*ETZ*00030*01` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `ETZ-00030` | `PT*EVI*E*ETZ*00030*02` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `TNV-00027` | `PT*EVI*E*TNV*00027*01` | chademo mode4DC: 950 V / 115 A / 60 kW (ratio 0,55) |
| `TNV-00027` | `PT*EVI*E*TNV*00027*02` | iec62196T2COMBO mode4DC: 950 V / 115 A / 60 kW (ratio 0,55) |
| `PRT-00364` | `PT*EVI*EPRT*00364*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 7,40 kW (ratio 0,58) |
| `PRT-00365` | `PT*EVI*EPRT*00365*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 7,40 kW (ratio 0,58) |
| … | … | +8 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EVIO)) |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 2 de 31 (6.5%). Exemplos: `PT*EVI*EPRT*00364*1`, `PT*EVI*EPRT*00365*1`

| site | tomada | detalhe |
|---|---|---|
| `PRT-00364` | `PT*EVI*EPRT*00364*1` | 7,40 kW a 230 V em mode3AC3p |
| `PRT-00365` | `PT*EVI*EPRT*00365*1` | 7,40 kW a 230 V em mode3AC3p |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 5 de 31 (16.1%). Exemplos: `PT*EVI*EMTS*00211*1`, `PT*EVI*EMTS*00212*1`, `PT*EVI*EMTS*00213*1`

| site | tomada | detalhe |
|---|---|---|
| `MTS-00211` | `PT*EVI*EMTS*00211*1` | iec62196T2: usage_type vazio |
| `MTS-00212` | `PT*EVI*EMTS*00212*1` | iec62196T2: usage_type vazio |
| `MTS-00213` | `PT*EVI*EMTS*00213*1` | iec62196T2: usage_type vazio |
| `OER-00298` | `PT*EVI*EOER*00298*1` | iec62196T2: usage_type vazio |
| `OER-00299` | `PT*EVI*EOER*00299*1` | iec62196T2: usage_type vazio |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 2 de 31 (6.5%). Exemplos: `LGS-00033-01`, `LGS-00033-02`

| site | tomada | detalhe |
|---|---|---|
| `LGS-00033` | `LGS-00033-01` | OSM 500 V |
| `LGS-00033` | `LGS-00033-02` | OSM 500 V |

[↑ índice](#indice)

</details>

<a id="opc-PARI"></a>

<details>
<summary><b>PARI — Parinox Energia (7 sites, 8 pontos)</b> · 1 CRÍTICO, 1 ALTO, 1 MÉDIO</summary>

### [CRÍTICO] Potência declarada acima da física (sobredeclaração)
- **Regra (`ohm_over`, `nap`):** `ratio = max_power_w / (V × I)` (monofásico AC/DC) ou `√3 × V × I` (`mode3AC3p`) > 1,25
- **Afetados:** 1 de 8 (12.5%). Exemplos: `PT*PAR*E*VFX*00165*01`

| site | tomada | detalhe |
|---|---|---|
| `VFX-00165` | `PT*PAR*E*VFX*00165*01` | iec62196T2COMBO mode4DC: 400 V / 50 A / 30 kW (ratio 1,50) |

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 3 de 8 (37.5%). Exemplos: `AGD-00044-01`, `AGD-00044-02`, `VFX-00165-01`

| site | tomada | detalhe |
|---|---|---|
| `AGD-00044` | `AGD-00044-01` | OSM 1000 V; Beny BBDC60-D (1000 V) |
| `AGD-00044` | `AGD-00044-02` | OSM 1000 V; Beny BBDC60-D (1000 V) |
| `VFX-00165` | `VFX-00165-01` | OSM 1000 V; Beny BBDC30 (1000 V) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 1 de 8 (12.5%). Exemplos: `PT*PAR*E*AGD*00040*01`

| site | tomada | detalhe |
|---|---|---|
| `AGD-00040` | `PT*PAR*E*AGD*00040*01` | iec62196T2COMBO mode4DC: 1000 V / 50 A / 30 kW (ratio 0,60) |

[↑ índice](#indice)

</details>

<a id="opc-PRIO"></a>

<details>
<summary><b>PRIO — Prio.E Mobility Solutions, Lda (163 sites, 296 pontos)</b> · 2 ALTO, 3 MÉDIO, 2 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 6 de 296 (2.0%). Exemplos: `CBR-00107-02`, `GRD-00027-02`, `RMR-00002-02`

| site | tomada | detalhe |
|---|---|---|
| `CBR-00107` | `CBR-00107-02` | OSM 950 V; Hellonext H2 60 (950 V) |
| `GRD-00027` | `GRD-00027-02` | OSM 1000 V |
| `RMR-00002` | `RMR-00002-02` | OSM 1000 V |
| `SAT-00002` | `SAT-00002-01` | OSM 500 V |
| `VNF-00026` | `VNF-00026-02` | OSM 1000 V |
| `VNP-00002` | `VNP-00002-01` | OSM 500 V |

### [ALTO] Tensão predefinida (750 V / 600 V) em conector DC
- **Regra (`dc_placeholder_v`, `nap`):** Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)
- **Afetados:** 4 de 323 (1.2%). Exemplos: `PT*PRI*E*SAT*00002*01`, `PT*PRI*E*SAT*00002*02`, `PT*PRI*E*VNP*00002*01`

| site | tomada | detalhe |
|---|---|---|
| `SAT-00002` | `PT*PRI*E*SAT*00002*01` | chademo: 750 V |
| `SAT-00002` | `PT*PRI*E*SAT*00002*02` | iec62196T2COMBO: 750 V |
| `VNP-00002` | `PT*PRI*E*VNP*00002*01` | chademo: 750 V |
| `VNP-00002` | `PT*PRI*E*VNP*00002*02` | iec62196T2COMBO: 750 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 138 de 323 (42.7%). Exemplos: `PT*PRI*E*GMR*00168*01`, `PT*PRI*E*GMR*00168*02`, `PT*PRI*E*OHP*00021*02`

| site | tomada | detalhe |
|---|---|---|
| `GMR-00168` | `PT*PRI*E*GMR*00168*01` | iec62196T2COMBO mode4DC: 950 V / 250 A / 60 kW (ratio 0,25) |
| `GMR-00168` | `PT*PRI*E*GMR*00168*02` | iec62196T2COMBO mode4DC: 950 V / 250 A / 60 kW (ratio 0,25) |
| `OHP-00021` | `PT*PRI*E*OHP*00021*02` | iec62196T2COMBO mode4DC: 950 V / 250 A / 60 kW (ratio 0,25) |
| `PRT-00359` | `PT*PRI*E*PRT*00359*02` | iec62196T2COMBO mode4DC: 950 V / 250 A / 60 kW (ratio 0,25) |
| `LSB-00862` | `PT*PRI*E*LSB*00862*01` | iec62196T2COMBO mode4DC: 950 V / 200 A / 60 kW (ratio 0,32) |
| `LSB-00862` | `PT*PRI*E*LSB*00862*02` | iec62196T2COMBO mode4DC: 950 V / 200 A / 60 kW (ratio 0,32) |
| `PRT-00358` | `PT*PRI*E*PRT*00358*01` | iec62196T2COMBO mode4DC: 950 V / 300 A / 90 kW (ratio 0,32) |
| `PRT-00358` | `PT*PRI*E*PRT*00358*02` | iec62196T2COMBO mode4DC: 950 V / 300 A / 90 kW (ratio 0,32) |
| … | … | +130 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-PRIO)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 4 de 163 (2.5%). Exemplos: `LSB-00215`, `SAT-00002`, `STB-00031`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00215` | `` | Lisboa -> Vila Franca de Xira (14.0 km) |
| `SAT-00002` | `` | Sátão -> Viseu (9.0 km) |
| `STB-00031` | `` | Setúbal -> Moita (21.0 km) |
| `STB-00032` | `` | Setúbal -> Moita (21.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 2 de 163 (1.2%). Exemplos: `VIS-00003`, `TNV-00022`

| site | tomada | detalhe |
|---|---|---|
| `VIS-00003` | `` | 100,0% avariado em 24.76 dias |
| `TNV-00022` | `` | 88,2% avariado em 24.76 dias |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 2 de 323 (0.6%). Exemplos: `PT*PRI*E*VIS*00136*01`, `PT*PRI*E*VIS*00136*02`

| site | tomada | detalhe |
|---|---|---|
| `VIS-00136` | `PT*PRI*E*VIS*00136*01` | iec62196T2COMBO: usage_type vazio |
| `VIS-00136` | `PT*PRI*E*VIS*00136*02` | iec62196T2COMBO: usage_type vazio |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 111 de 296 (37.5%). Exemplos: `ACB-00032-01`, `ACB-00032-02`, `ALD-00007-02`

| site | tomada | detalhe |
|---|---|---|
| `ACB-00032` | `ACB-00032-01` | OSM 1000 V |
| `ACB-00032` | `ACB-00032-02` | OSM 1000 V |
| `ALD-00007` | `ALD-00007-02` | OSM 1000 V |
| `AMT-00037` | `AMT-00037-01` | OSM 1000 V |
| `AMT-00037` | `AMT-00037-02` | OSM 1000 V |
| `ARL-00004` | `ARL-00004-01` | OSM 1000 V |
| `ARL-00004` | `ARL-00004-02` | OSM 1000 V |
| `AVR-00097` | `AVR-00097-01` | OSM 1000 V |
| … | … | +103 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-PRIO)) |

[↑ índice](#indice)

</details>

<a id="opc-MOTA"></a>

<details>
<summary><b>MOTA — Mota-Engil Renewing (218 sites, 398 pontos)</b> · 1 ALTO, 3 MÉDIO, 2 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 4 de 398 (1.0%). Exemplos: `MTJ-00008-01`, `MTJ-00009-1`, `MTJ-00037-01`

| site | tomada | detalhe |
|---|---|---|
| `MTJ-00008` | `MTJ-00008-01` | OSM 920 V; ABB Terra DC Wallbox (1000 V) |
| `MTJ-00009` | `MTJ-00009-1` | OSM 920 V; ABB Terra DC Wallbox (1000 V) |
| `MTJ-00037` | `MTJ-00037-01` | OSM 750 V; Volt-E ST36STAT (750 V) |
| `MTJ-00037` | `MTJ-00037-02` | OSM 750 V; Volt-E ST36STAT (750 V) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 202 de 398 (50.8%). Exemplos: `PT*MOT*E*CBC*00021*02`, `PT*MOT*E*GDM*00054*02`, `PT*MOT*E*GMR*00142*01`

| site | tomada | detalhe |
|---|---|---|
| `CBC-00021` | `PT*MOT*E*CBC*00021*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 30 kW (ratio 0,06) |
| `GDM-00054` | `PT*MOT*E*GDM*00054*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 50 kW (ratio 0,10) |
| `GMR-00142` | `PT*MOT*E*GMR*00142*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 60 kW (ratio 0,12) |
| `GMR-00142` | `PT*MOT*E*GMR*00142*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 60 kW (ratio 0,12) |
| `TVD-00053` | `PT*MOT*E*TVD*00053*02` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 90 kW (ratio 0,23) |
| `TVD-00054` | `PT*MOT*E*TVD*00054*01` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 90 kW (ratio 0,23) |
| `TVD-00054` | `PT*MOT*E*TVD*00054*02` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 90 kW (ratio 0,23) |
| `TVD-00056` | `PT*MOT*E*TVD*00056*01` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 90 kW (ratio 0,23) |
| … | … | +194 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MOTA)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 218 (0.5%). Exemplos: `FLG-00028`

| site | tomada | detalhe |
|---|---|---|
| `FLG-00028` | `` | Felgueiras -> Amarante (5.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 15 de 218 (6.9%). Exemplos: `ALM-00199`, `MTJ-00025`, `TVD-00056`

| site | tomada | detalhe |
|---|---|---|
| `ALM-00199` | `` | 100,0% avariado em 24.76 dias |
| `MTJ-00025` | `` | 100,0% avariado em 24.76 dias |
| `TVD-00056` | `` | 100,0% avariado em 24.76 dias |
| `TVD-00062` | `` | 100,0% avariado em 24.76 dias |
| `TVD-00070` | `` | 100,0% avariado em 24.76 dias |
| `TVD-00077` | `` | 100,0% avariado em 24.76 dias |
| `TVD-00079` | `` | 100,0% avariado em 24.76 dias |
| `VFX-00085` | `` | 100,0% avariado em 24.76 dias |
| … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MOTA)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 31 de 398 (7.8%). Exemplos: `PT*MOT*E*ALM*00199*01`, `PT*MOT*E*ALM*00199*02`, `PT*MOT*E*ALM*00200*01`

| site | tomada | detalhe |
|---|---|---|
| `ALM-00199` | `PT*MOT*E*ALM*00199*01` | iec62196T2COMBO: usage_type vazio |
| `ALM-00199` | `PT*MOT*E*ALM*00199*02` | iec62196T2COMBO: usage_type vazio |
| `ALM-00200` | `PT*MOT*E*ALM*00200*01` | iec62196T2COMBO: usage_type vazio |
| `ALM-00200` | `PT*MOT*E*ALM*00200*02` | iec62196T2COMBO: usage_type vazio |
| `ALM-00201` | `PT*MOT*E*ALM*00201*01` | iec62196T2COMBO: usage_type vazio |
| `ALM-00201` | `PT*MOT*E*ALM*00201*02` | iec62196T2COMBO: usage_type vazio |
| `CBC-00021` | `PT*MOT*E*CBC*00021*01` | iec62196T2COMBO: usage_type vazio |
| `CBC-00021` | `PT*MOT*E*CBC*00021*02` | iec62196T2COMBO: usage_type vazio |
| … | … | +23 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MOTA)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 24 de 398 (6.0%). Exemplos: `ALM-00150-01`, `ALM-00150-02`, `CBR-00044-01`

| site | tomada | detalhe |
|---|---|---|
| `ALM-00150` | `ALM-00150-01` | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `ALM-00150` | `ALM-00150-02` | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CBR-00044` | `CBR-00044-01` | OSM 1000 V |
| `EVR-00059` | `EVR-00059-01` | OSM 1000 V |
| `EVR-00059` | `EVR-00059-02` | OSM 1000 V |
| `FUN-00025` | `FUN-00025-01` | OSM 1000 V |
| `LLE-00217` | `LLE-00217-01` | OSM 1000 V |
| `LLE-00217` | `LLE-00217-02` | OSM 1000 V |
| … | … | +16 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MOTA)) |

[↑ índice](#indice)

</details>

<a id="opc-HELX"></a>

<details>
<summary><b>HELX — Helexia II Energy Services, Lda. (242 sites, 465 pontos)</b> · 1 ALTO, 2 MÉDIO, 2 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 11 de 465 (2.4%). Exemplos: `BRG-00145-01`, `BRG-00145-02`, `BRG-00145-03`

| site | tomada | detalhe |
|---|---|---|
| `BRG-00145` | `BRG-00145-01` | OSM 1000 V; i-charging blueberry CLUSTER + i-charging blueberry PLUS (1000 V) |
| `BRG-00145` | `BRG-00145-02` | OSM 1000 V; i-charging blueberry CLUSTER + i-charging blueberry PLUS (1000 V) |
| `BRG-00145` | `BRG-00145-03` | OSM 1000 V; i-charging blueberry CLUSTER + i-charging blueberry PLUS (1000 V) |
| `BRG-00145` | `BRG-00145-04` | OSM 1000 V; i-charging blueberry CLUSTER + i-charging blueberry PLUS (1000 V) |
| `CBC-00018` | `CBC-00018-01` | OSM 1000 V; i-charging blueberry Fusion (1000 V) |
| `CBC-00018` | `CBC-00018-02` | OSM 1000 V; i-charging blueberry Fusion (1000 V) |
| `CBR-00110` | `CBR-00110-02` | OSM 1000 V |
| `OBD-00013` | `OBD-00013-02` | OSM 1000 V; i-charging blueberry PLUS (1000 V) |
| … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HELX)) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 182 de 465 (39.1%). Exemplos: `PT*HLX*E*OBD*00010*01`, `PT*HLX*E*STR*00046*01`, `PT*HLX*E*OBD*00013*01`

| site | tomada | detalhe |
|---|---|---|
| `OBD-00010` | `PT*HLX*E*OBD*00010*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 50 kW (ratio 0,10) |
| `STR-00046` | `PT*HLX*E*STR*00046*01` | iec62196T2COMBO mode4DC: 920 V / 60 A / 11 kW (ratio 0,20) |
| `OBD-00013` | `PT*HLX*E*OBD*00013*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `OBD-00016` | `PT*HLX*E*OBD*00016*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 100 kW (ratio 0,20) |
| `TVD-00089` | `PT*HLX*E*TVD*00089*01` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `TVD-00089` | `PT*HLX*E*TVD*00089*02` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `GDL-00059` | `PT*HLX*E*GDL*00059*01` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 100 kW (ratio 0,27) |
| `GDL-00059` | `PT*HLX*E*GDL*00059*02` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 100 kW (ratio 0,27) |
| … | … | +174 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HELX)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 13 de 242 (5.4%). Exemplos: `BCL-00019`, `BRR-00014`, `LLE-00241`

| site | tomada | detalhe |
|---|---|---|
| `BCL-00019` | `` | 100,0% avariado em 24.76 dias |
| `BRR-00014` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00241` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00242` | `` | 100,0% avariado em 24.76 dias |
| `OAZ-00016` | `` | 100,0% avariado em 24.76 dias |
| `OAZ-00017` | `` | 100,0% avariado em 24.76 dias |
| `OAZ-00018` | `` | 100,0% avariado em 24.76 dias |
| `OAZ-00020` | `` | 100,0% avariado em 24.76 dias |
| … | … | +5 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HELX)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 19 de 465 (4.1%). Exemplos: `PT*HLX*E*BTC*00002*01`, `PT*HLX*E*BTC*00002*02`, `PT*HLX*E*CHV*00035*01`

| site | tomada | detalhe |
|---|---|---|
| `BTC-00002` | `PT*HLX*E*BTC*00002*01` | iec62196T2COMBO: usage_type vazio |
| `BTC-00002` | `PT*HLX*E*BTC*00002*02` | iec62196T2COMBO: usage_type vazio |
| `CHV-00035` | `PT*HLX*E*CHV*00035*01` | iec62196T2COMBO: usage_type vazio |
| `CHV-00035` | `PT*HLX*E*CHV*00035*02` | iec62196T2COMBO: usage_type vazio |
| `FZZ-00006` | `PT*HLX*E*FZZ*00006*01` | iec62196T2COMBO: usage_type vazio |
| `FZZ-00006` | `PT*HLX*E*FZZ*00006*02` | iec62196T2COMBO: usage_type vazio |
| `MTR-00013` | `PT*HLX*E*MTR*00013*01` | iec62196T2COMBO: usage_type vazio |
| `MTR-00013` | `PT*HLX*E*MTR*00013*02` | iec62196T2COMBO: usage_type vazio |
| … | … | +11 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HELX)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 15 de 465 (3.2%). Exemplos: `ABF-00086-02`, `FNC-00045-01`, `FNC-00045-02`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00086` | `ABF-00086-02` | OSM 500 V |
| `FNC-00045` | `FNC-00045-01` | OSM 500 V |
| `FNC-00045` | `FNC-00045-02` | OSM 500 V |
| `LSB-00708` | `LSB-00708-01` | OSM 1000 V |
| `MTS-00135` | `MTS-00135-02` | OSM 500 V |
| `PPS-00002` | `PPS-00002-01` | OSM 1000 V |
| `PPS-00002` | `PPS-00002-02` | OSM 1000 V |
| `PRT-00257` | `PRT-00257-01` | OSM 1000 V |
| … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HELX)) |

[↑ índice](#indice)

</details>

<a id="opc-GLPG"></a>

<details>
<summary><b>GLPG — Galpgeste (116 sites, 298 pontos)</b> · 1 ALTO, 2 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 7 de 298 (2.3%). Exemplos: `AVR-00039-01`, `AVR-00040-01`, `MTS-00093-01`

| site | tomada | detalhe |
|---|---|---|
| `AVR-00039` | `AVR-00039-01` | OSM 950 V; Hellonext H2 120 (950 V) |
| `AVR-00040` | `AVR-00040-01` | OSM 950 V; Hellonext H2 120 (950 V) |
| `MTS-00093` | `MTS-00093-01` | OSM 1000 V |
| `VCD-00016` | `VCD-00016-01` | OSM 1000 V |
| `VCD-00016` | `VCD-00016-02` | OSM 1000 V |
| `VCT-00029` | `VCT-00029-01` | OSM 950 V; Hellonext H2 120 (950 V) |
| `VCT-00030` | `VCT-00030-01` | OSM 1000 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 61 de 298 (20.5%). Exemplos: `PT*GLG*EMTS*00092*01`, `PT*GLG*EMAI*00034*01`, `PT*GLG*EMAI*00034*02`

| site | tomada | detalhe |
|---|---|---|
| `MTS-00092` | `PT*GLG*EMTS*00092*01` | iec62196T2COMBO mode4DC: 950 V / 250 A / 90 kW (ratio 0,38) |
| `MAI-00034` | `PT*GLG*EMAI*00034*01` | iec62196T2COMBO mode4DC: 950 V / 200 A / 90 kW (ratio 0,47) |
| `MAI-00034` | `PT*GLG*EMAI*00034*02` | iec62196T2COMBO mode4DC: 950 V / 200 A / 90 kW (ratio 0,47) |
| `MTS-00047` | `PT*GLG*EMTS*00047*01` | iec62196T2COMBO mode4DC: 950 V / 200 A / 90 kW (ratio 0,47) |
| `MTS-00047` | `PT*GLG*EMTS*00047*02` | iec62196T2COMBO mode4DC: 950 V / 200 A / 90 kW (ratio 0,47) |
| `MTS-00048` | `PT*GLG*EMTS*00048*01` | iec62196T2COMBO mode4DC: 950 V / 200 A / 90 kW (ratio 0,47) |
| `MTS-00048` | `PT*GLG*EMTS*00048*02` | iec62196T2COMBO mode4DC: 950 V / 200 A / 90 kW (ratio 0,47) |
| `MTS-00092` | `PT*GLG*EMTS*00092*02` | iec62196T2COMBO mode4DC: 950 V / 200 A / 90 kW (ratio 0,47) |
| … | … | +53 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPG)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 9 de 116 (7.8%). Exemplos: `AMD-00032`, `CSC-00046`, `CSC-00059`

| site | tomada | detalhe |
|---|---|---|
| `AMD-00032` | `` | 100,0% avariado em 24.76 dias |
| `CSC-00046` | `` | 100,0% avariado em 24.76 dias |
| `CSC-00059` | `` | 100,0% avariado em 24.76 dias |
| `LGF-00001` | `` | 100,0% avariado em 24.76 dias |
| `MAD-00001` | `` | 100,0% avariado em 24.76 dias |
| `SNT-00046` | `` | 100,0% avariado em 24.76 dias |
| `TVR-00012` | `` | 100,0% avariado em 24.76 dias |
| `VNG-00082` | `` | 100,0% avariado em 24.76 dias |
| … | … | +1 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPG)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 66 de 298 (22.1%). Exemplos: `ACB-00009-01`, `ACB-00009-02`, `ACH-00010-01`

| site | tomada | detalhe |
|---|---|---|
| `ACB-00009` | `ACB-00009-01` | OSM 950 V; Hellonext H2 180 (950 V) |
| `ACB-00009` | `ACB-00009-02` | OSM 950 V; Hellonext H2 180 (950 V) |
| `ACH-00010` | `ACH-00010-01` | OSM 1000 V |
| `ACH-00010` | `ACH-00010-02` | OSM 1000 V |
| `BRG-00080` | `BRG-00080-01` | OSM 1000 V |
| `BRG-00080` | `BRG-00080-02` | OSM 1000 V |
| `CLB-00001` | `CLB-00001-02` | OSM 500 V; Efacec QC45 (500 V) |
| `CLB-00002` | `CLB-00002-02` | OSM 500 V; Efacec QC45 (500 V) |
| … | … | +58 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPG)) |

[↑ índice](#indice)

</details>

<a id="opc-DTEI"></a>

<details>
<summary><b>DTEI — DTE, Instalacoes Especiais (87 sites, 205 pontos)</b> · 2 ALTO, 2 MÉDIO, 2 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 205 (0.5%). Exemplos: `BMT-00008-01`

| site | tomada | detalhe |
|---|---|---|
| `BMT-00008` | `BMT-00008-01` | OSM 500 V |

### [ALTO] Tensão predefinida (750 V / 600 V) em conector DC
- **Regra (`dc_placeholder_v`, `nap`):** Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)
- **Afetados:** 1 de 205 (0.5%). Exemplos: `PT*DTE*E*BMT*00008*01`

| site | tomada | detalhe |
|---|---|---|
| `BMT-00008` | `PT*DTE*E*BMT*00008*01` | chademo: 600 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 46 de 205 (22.4%). Exemplos: `PT*DTE*E*AGD*00020*01`, `PT*DTE*E*AGD*00020*02`, `PT*DTE*E*AGD*00021*01`

| site | tomada | detalhe |
|---|---|---|
| `AGD-00020` | `PT*DTE*E*AGD*00020*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| `AGD-00020` | `PT*DTE*E*AGD*00020*02` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| `AGD-00021` | `PT*DTE*E*AGD*00021*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| `AGD-00021` | `PT*DTE*E*AGD*00021*02` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| `AGD-00022` | `PT*DTE*E*AGD*00022*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| `AGD-00023` | `PT*DTE*E*AGD*00023*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| `AGD-00023` | `PT*DTE*E*AGD*00023*02` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| `AGD-00026` | `PT*DTE*E*AGD*00026*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 60 kW (ratio 0,40) |
| … | … | +38 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-DTEI)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 87 (1.1%). Exemplos: `CRZ-00004`

| site | tomada | detalhe |
|---|---|---|
| `CRZ-00004` | `` | 91,9% avariado em 24.76 dias |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 18 de 205 (8.8%). Exemplos: `PT*DTE*E*BMT*00006*01`, `PT*DTE*E*BMT*00006*02`, `PT*DTE*E*BMT*00007*01`

| site | tomada | detalhe |
|---|---|---|
| `BMT-00006` | `PT*DTE*E*BMT*00006*01` | iec62196T2: usage_type vazio |
| `BMT-00006` | `PT*DTE*E*BMT*00006*02` | iec62196T2: usage_type vazio |
| `BMT-00007` | `PT*DTE*E*BMT*00007*01` | iec62196T2: usage_type vazio |
| `BMT-00007` | `PT*DTE*E*BMT*00007*02` | iec62196T2: usage_type vazio |
| `BMT-00008` | `PT*DTE*E*BMT*00008*01` | chademo: usage_type vazio |
| `BMT-00008` | `PT*DTE*E*BMT*00008*02` | iec62196T2COMBO: usage_type vazio |
| `BMT-00008` | `PT*DTE*E*BMT*00008*03` | iec62196T2: usage_type vazio |
| `CRZ-00004` | `PT*DTE*E*CRZ*00004*01` | iec62196T2COMBO: usage_type vazio |
| … | … | +10 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-DTEI)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 33 de 205 (16.1%). Exemplos: `CVL-00022-02`, `CVL-00024-02`, `CVL-00025-01`

| site | tomada | detalhe |
|---|---|---|
| `CVL-00022` | `CVL-00022-02` | OSM 1000 V |
| `CVL-00024` | `CVL-00024-02` | OSM 1000 V |
| `CVL-00025` | `CVL-00025-01` | OSM 1000 V |
| `CVL-00025` | `CVL-00025-02` | OSM 1000 V |
| `CVL-00026` | `CVL-00026-01` | OSM 1000 V |
| `CVL-00026` | `CVL-00026-02` | OSM 1000 V |
| `CVL-00027` | `CVL-00027-02` | OSM 1000 V |
| `CVL-00028` | `CVL-00028-01` | OSM 1000 V |
| … | … | +25 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-DTEI)) |

[↑ índice](#indice)

</details>

<a id="opc-IBRD"></a>

<details>
<summary><b>IBRD — Iberdrola Clientes Portugal, Unipessoal, Lda (197 sites, 392 pontos)</b> · 1 ALTO, 2 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 3 de 392 (0.8%). Exemplos: `BJA-00013-02`, `CTB-00016-02`, `PTG-00012-02`

| site | tomada | detalhe |
|---|---|---|
| `BJA-00013` | `BJA-00013-02` | OSM 1000 V |
| `CTB-00016` | `CTB-00016-02` | OSM 920 V; Efacec HV160 (920 V) |
| `PTG-00012` | `PTG-00012-02` | OSM 1000 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 15 de 392 (3.8%). Exemplos: `PT*IBD*E*LMG*00027*01`, `PT*IBD*E*LMG*00027*02`, `PT*IBD*E*MTS*00037*01`

| site | tomada | detalhe |
|---|---|---|
| `LMG-00027` | `PT*IBD*E*LMG*00027*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 50 kW (ratio 0,33) |
| `LMG-00027` | `PT*IBD*E*LMG*00027*02` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 50 kW (ratio 0,33) |
| `MTS-00037` | `PT*IBD*E*MTS*00037*01` | chademo mode4DC: 500 V / 120 A / 20 kW (ratio 0,33) |
| `MTS-00037` | `PT*IBD*E*MTS*00037*02` | iec62196T2COMBO mode4DC: 500 V / 120 A / 20 kW (ratio 0,33) |
| `VNG-00207` | `PT*IBD*E*VNG*00207*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 50 kW (ratio 0,33) |
| `VNG-00207` | `PT*IBD*E*VNG*00207*02` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 50 kW (ratio 0,33) |
| `VPA-00005` | `PT*IBD*E*VPA*00005*01` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 50 kW (ratio 0,33) |
| `VPA-00005` | `PT*IBD*E*VPA*00005*02` | iec62196T2COMBO mode4DC: 1000 V / 150 A / 50 kW (ratio 0,33) |
| … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-IBRD)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 197 (0.5%). Exemplos: `VPA-00005`

| site | tomada | detalhe |
|---|---|---|
| `VPA-00005` | `` | 83,9% avariado em 24.76 dias |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 36 de 392 (9.2%). Exemplos: `PT*IBD*E*AMT*00044*01`, `PT*IBD*E*AMT*00044*02`, `PT*IBD*E*BCL*00051*01`

| site | tomada | detalhe |
|---|---|---|
| `AMT-00044` | `PT*IBD*E*AMT*00044*01` | iec62196T2: usage_type vazio |
| `AMT-00044` | `PT*IBD*E*AMT*00044*02` | iec62196T2: usage_type vazio |
| `BCL-00051` | `PT*IBD*E*BCL*00051*01` | iec62196T2: usage_type vazio |
| `BCL-00051` | `PT*IBD*E*BCL*00051*02` | iec62196T2: usage_type vazio |
| `BGC-00029` | `PT*IBD*E*BGC*00029*01` | iec62196T2COMBO: usage_type vazio |
| `BGC-00029` | `PT*IBD*E*BGC*00029*02` | iec62196T2COMBO: usage_type vazio |
| `BRG-00171` | `PT*IBD*E*BRG*00171*01` | iec62196T2: usage_type vazio |
| `BRG-00171` | `PT*IBD*E*BRG*00171*02` | iec62196T2: usage_type vazio |
| … | … | +28 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-IBRD)) |

[↑ índice](#indice)

</details>

<a id="opc-IONY"></a>

<details>
<summary><b>IONY — IONITY GmbH (20 sites, 112 pontos)</b> · 2 BAIXO</summary>

### [BAIXO] Código postal fora do formato CP7 ou cidade em falta
- **Regra (`postcode_format`, `nap`):** `city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`
- **Afetados:** 9 de 20 (45.0%). Exemplos: `ADV-00017`, `ADV-00018`, `BCL-00027`

| site | tomada | detalhe |
|---|---|---|
| `ADV-00017` | `` | city=Almodôvar postcode=7700 |
| `ADV-00018` | `` | city=Almodôvar postcode=7700 |
| `BCL-00027` | `` | city=Barcelos postcode=4750 |
| `BCL-00028` | `` | city=Barcelos postcode=4750 |
| `ETZ-00025` | `` | city=Estremoz postcode=7100 |
| `ETZ-00026` | `` | city=Estremoz postcode=7100 |
| `LRA-00115` | `` | city=Leiria postcode=2420 |
| `LRA-00116` | `` | city=Leiria postcode=2420 |
| … | … | +1 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-IONY)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 40 de 112 (35.7%). Exemplos: `ABF-00168-71`, `ABF-00168-72`, `ABF-00168-73`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00168` | `ABF-00168-71` | OSM 1000 V |
| `ABF-00168` | `ABF-00168-72` | OSM 1000 V |
| `ABF-00168` | `ABF-00168-73` | OSM 1000 V |
| `ABF-00168` | `ABF-00168-74` | OSM 1000 V |
| `ABF-00168` | `ABF-00168-75` | OSM 1000 V |
| `ABF-00168` | `ABF-00168-76` | OSM 1000 V |
| `ABT-00039` | `ABT-00039-71` | OSM 1000 V; Alpitronic HYC_400 (1000 V) |
| `ABT-00039` | `ABT-00039-72` | OSM 1000 V; Alpitronic HYC_400 (1000 V) |
| … | … | +32 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-IONY)) |

[↑ índice](#indice)

</details>

<a id="opc-REMO"></a>

<details>
<summary><b>REMO — REMO (17 sites, 40 pontos)</b> · 1 ALTO, 2 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 40 (2.5%). Exemplos: `BCL-00050-02`

| site | tomada | detalhe |
|---|---|---|
| `BCL-00050` | `BCL-00050-02` | OSM 1000 V; Alpitronic HYC_150 (1000 V) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 40 de 40 (100.0%). Exemplos: `PT*REM*E*BCL*00050*01`, `PT*REM*E*CNF*00009*01`, `PT*REM*E*CNF*00009*02`

| site | tomada | detalhe |
|---|---|---|
| `BCL-00050` | `PT*REM*E*BCL*00050*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 120 kW (ratio 0,24) |
| `CNF-00009` | `PT*REM*E*CNF*00009*01` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `CNF-00009` | `PT*REM*E*CNF*00009*02` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 60 kW (ratio 0,24) |
| `CNF-00010` | `PT*REM*E*CNF*00010*01` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 120 kW (ratio 0,30) |
| `CNF-00010` | `PT*REM*E*CNF*00010*02` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 120 kW (ratio 0,30) |
| `CVL-00066` | `PT*REM*E*CVL*00066*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `CVL-00066` | `PT*REM*E*CVL*00066*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `GMR-00167` | `PT*REM*E*GMR*00167*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| … | … | +32 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REMO)) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 17 (5.9%). Exemplos: `AMT-00043`

| site | tomada | detalhe |
|---|---|---|
| `AMT-00043` | `` | Amarante -> Felgueiras (12.0 km) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 2 de 40 (5.0%). Exemplos: `PT*REM*E*CVL*00066*01`, `PT*REM*E*CVL*00066*02`

| site | tomada | detalhe |
|---|---|---|
| `CVL-00066` | `PT*REM*E*CVL*00066*01` | iec62196T2COMBO: usage_type vazio |
| `CVL-00066` | `PT*REM*E*CVL*00066*02` | iec62196T2COMBO: usage_type vazio |

[↑ índice](#indice)

</details>

<a id="opc-ENBL"></a>

<details>
<summary><b>ENBL — Enable Mobility Solutions, S.A. (28 sites, 61 pontos)</b> · 2 ALTO, 1 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 4 de 61 (6.6%). Exemplos: `FIG-00042-01`, `FIG-00042-02`, `SNT-00188-02`

| site | tomada | detalhe |
|---|---|---|
| `FIG-00042` | `FIG-00042-01` | OSM 1000 V |
| `FIG-00042` | `FIG-00042-02` | OSM 1000 V |
| `SNT-00188` | `SNT-00188-02` | OSM 750 V; Volt-E ST36STAT (750 V) |
| `SNT-00189` | `SNT-00189-02` | OSM 750 V; Volt-E ST30STAT (750 V) |

### [ALTO] Tensão predefinida (750 V / 600 V) em conector DC
- **Regra (`dc_placeholder_v`, `nap`):** Conector DC com `voltage` 750 V ou 600 V (valor legado CHAdeMO)
- **Afetados:** 2 de 61 (3.3%). Exemplos: `PT*ENB*E*SNT*00187*01`, `PT*ENB*E*SNT*00187*02`

| site | tomada | detalhe |
|---|---|---|
| `SNT-00187` | `PT*ENB*E*SNT*00187*01` | chademo: 750 V |
| `SNT-00187` | `PT*ENB*E*SNT*00187*02` | iec62196T2COMBO: 750 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 28 de 61 (45.9%). Exemplos: `PT*ENB*E*AVR*00101*01`, `PT*ENB*E*AVR*00101*02`, `PT*ENB*E*AVR*00102*01`

| site | tomada | detalhe |
|---|---|---|
| `AVR-00101` | `PT*ENB*E*AVR*00101*01` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `AVR-00101` | `PT*ENB*E*AVR*00101*02` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `AVR-00102` | `PT*ENB*E*AVR*00102*01` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `AVR-00102` | `PT*ENB*E*AVR*00102*02` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `AVR-00103` | `PT*ENB*E*AVR*00103*01` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `AVR-00103` | `PT*ENB*E*AVR*00103*02` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `AVR-00104` | `PT*ENB*E*AVR*00104*01` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `AVR-00104` | `PT*ENB*E*AVR*00104*02` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| … | … | +20 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ENBL)) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 2 de 61 (3.3%). Exemplos: `PT*ENB*E*SNT*00237*01`, `PT*ENB*E*SNT*00237*02`

| site | tomada | detalhe |
|---|---|---|
| `SNT-00237` | `PT*ENB*E*SNT*00237*01` | iec62196T2COMBO: usage_type vazio |
| `SNT-00237` | `PT*ENB*E*SNT*00237*02` | iec62196T2COMBO: usage_type vazio |

[↑ índice](#indice)

</details>

<a id="opc-MOON"></a>

<details>
<summary><b>MOON — MOON (22 sites, 41 pontos)</b> · 1 ALTO, 2 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 2 de 41 (4.9%). Exemplos: `LRS-00060-01`, `LRS-00060-02`

| site | tomada | detalhe |
|---|---|---|
| `LRS-00060` | `LRS-00060-01` | OSM 500 V |
| `LRS-00060` | `LRS-00060-02` | OSM 500 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 23 de 42 (54.8%). Exemplos: `PT*MOO*E*LSB*00704*01`, `PT*MOO*E*PNF*00017*01`, `PT*MOO*E*AMT*00007*1`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00704` | `PT*MOO*E*LSB*00704*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 75 kW (ratio 0,15) |
| `PNF-00017` | `PT*MOO*E*PNF*00017*01` | iec62196T2COMBO mode4DC: 1000 V / 400 A / 75 kW (ratio 0,19) |
| `AMT-00007` | `PT*MOO*E*AMT*00007*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 22 kW (ratio 0,28) |
| `STC-00007` | `PT*MOO*E*STC*00007*1` | iec62196T2COMBO mode4DC: 1000 V / 80 A / 22 kW (ratio 0,28) |
| `CTB-00073` | `PT*MOO*E*CTB*00073*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `CTB-00073` | `PT*MOO*E*CTB*00073*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 150 kW (ratio 0,30) |
| `LRS-00060` | `PT*MOO*E*LRS*00060*01` | iec62196T2COMBO mode4DC: 1000 V / 250 A / 75 kW (ratio 0,30) |
| `LRA-00047` | `PT*MOO*E*LRA*00047*01` | iec62196T2COMBO mode4DC: 1000 V / 300 A / 100 kW (ratio 0,33) |
| … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MOON)) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 5 de 22 (22.7%). Exemplos: `AMT-00007`, `AMT-00008`, `LSB-00409`

| site | tomada | detalhe |
|---|---|---|
| `AMT-00007` | `` | 100,0% avariado em 24.76 dias |
| `AMT-00008` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00409` | `` | 100,0% avariado em 24.76 dias |
| `PNF-00017` | `` | 100,0% avariado em 24.76 dias |
| `STC-00007` | `` | 100,0% avariado em 24.76 dias |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 1 de 41 (2.4%). Exemplos: `MOBI-PRT-00089-02`

| site | tomada | detalhe |
|---|---|---|
| `MOBI-PRT-00089` | `MOBI-PRT-00089-02` | OSM 500 V |

[↑ índice](#indice)

</details>

<a id="opc-ZUNP"></a>

<details>
<summary><b>ZUNP — Zunder Portugal (13 sites, 25 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 13 (7.7%). Exemplos: `ABF-00184`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00184` | `` | 100,0% avariado em 24.76 dias |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 24 de 25 (96.0%). Exemplos: `PT*ZUP*E*CLD*00052*01`, `PT*ZUP*E*CLD*00052*02`, `PT*ZUP*E*CLD*00053*01`

| site | tomada | detalhe |
|---|---|---|
| `CLD-00052` | `PT*ZUP*E*CLD*00052*01` | iec62196T2COMBO: usage_type vazio |
| `CLD-00052` | `PT*ZUP*E*CLD*00052*02` | iec62196T2COMBO: usage_type vazio |
| `CLD-00053` | `PT*ZUP*E*CLD*00053*01` | iec62196T2COMBO: usage_type vazio |
| `CLD-00053` | `PT*ZUP*E*CLD*00053*02` | iec62196T2COMBO: usage_type vazio |
| `CLD-00054` | `PT*ZUP*E*CLD*00054*01` | iec62196T2COMBO: usage_type vazio |
| `CLD-00054` | `PT*ZUP*E*CLD*00054*02` | iec62196T2COMBO: usage_type vazio |
| `CLD-00055` | `PT*ZUP*E*CLD*00055*01` | iec62196T2COMBO: usage_type vazio |
| `CLD-00055` | `PT*ZUP*E*CLD*00055*02` | iec62196T2COMBO: usage_type vazio |
| … | … | +16 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ZUNP)) |

[↑ índice](#indice)

</details>

<a id="opc-EVCE"></a>

<details>
<summary><b>EVCE — EVCE POWER, LDA. / MOBISMART (53 sites, 93 pontos)</b> · 1 ALTO, 3 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 3 de 93 (3.2%). Exemplos: `AVV-00003-01`, `ORM-00014-01`, `ORM-00015-01`

| site | tomada | detalhe |
|---|---|---|
| `AVV-00003` | `AVV-00003-01` | OSM 1000 V; i-charging blueberry (1000 V) |
| `ORM-00014` | `ORM-00014-01` | OSM 1000 V; i-charging blueberry (1000 V) |
| `ORM-00015` | `ORM-00015-01` | OSM 1000 V; i-charging blueberry (1000 V) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 3 de 93 (3.2%). Exemplos: `PT*EVC*E*PVL*00005*1`, `PT*EVC*E*GMR*00114*01`, `PT*EVC*E*GMR*00114*02`

| site | tomada | detalhe |
|---|---|---|
| `PVL-00005` | `PT*EVC*E*PVL*00005*1` | iec62196T2 mode3AC3p: 230 V / 16 A / 3,70 kW (ratio 0,58) |
| `GMR-00114` | `PT*EVC*E*GMR*00114*01` | iec62196T2COMBO mode4DC: 500 V / 125 A / 40 kW (ratio 0,64) |
| `GMR-00114` | `PT*EVC*E*GMR*00114*02` | chademo mode4DC: 500 V / 125 A / 40 kW (ratio 0,64) |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 1 de 93 (1.1%). Exemplos: `PT*EVC*E*PVL*00005*1`

| site | tomada | detalhe |
|---|---|---|
| `PVL-00005` | `PT*EVC*E*PVL*00005*1` | 3,70 kW a 230 V em mode3AC3p |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 16 de 53 (30.2%). Exemplos: `AVV-00002`, `BRG-00048`, `BRG-00049`

| site | tomada | detalhe |
|---|---|---|
| `AVV-00002` | `` | 100,0% avariado em 24.76 dias |
| `BRG-00048` | `` | 100,0% avariado em 24.76 dias |
| `BRG-00049` | `` | 100,0% avariado em 24.76 dias |
| `BRG-00054` | `` | 100,0% avariado em 24.76 dias |
| `BRG-00055` | `` | 100,0% avariado em 24.76 dias |
| `CMN-00008` | `` | 100,0% avariado em 24.76 dias |
| `GMR-00008` | `` | 100,0% avariado em 24.76 dias |
| `ORQ-00004` | `` | 100,0% avariado em 24.76 dias |
| … | … | +8 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EVCE)) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 1 de 93 (1.1%). Exemplos: `ORM-00014-02`

| site | tomada | detalhe |
|---|---|---|
| `ORM-00014` | `ORM-00014-02` | OSM 500 V |

[↑ índice](#indice)

</details>

<a id="opc-VIAV"></a>

<details>
<summary><b>VIAV — Via Verde Transição Energética, S.A. (12 sites, 29 pontos)</b> · 1 MÉDIO, 2 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 18 de 29 (62.1%). Exemplos: `PT*VIA*EOER-00285-615`, `PT*VIA*EOER-00285-616`, `PT*VIA*EOER-00286-617`

| site | tomada | detalhe |
|---|---|---|
| `OER-00285` | `PT*VIA*EOER-00285-615` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| `OER-00285` | `PT*VIA*EOER-00285-616` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| `OER-00286` | `PT*VIA*EOER-00286-617` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| `OER-00286` | `PT*VIA*EOER-00286-618` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| `OER-00287` | `PT*VIA*EOER-00287-619` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| `OER-00287` | `PT*VIA*EOER-00287-620` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| `TRF-00023` | `PT*VIA*ETRF-00023-651` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| `TRF-00023` | `PT*VIA*ETRF-00023-653` | iec62196T2COMBO mode4DC: 1000 V / 600 A / 400 kW (ratio 0,67) |
| … | … | +10 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-VIAV)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 1 de 12 (8.3%). Exemplos: `OER-00285`

| site | tomada | detalhe |
|---|---|---|
| `OER-00285` | `` | «VVTE» (modal: «Via Verde Transição Energética, S.A.») |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 14 de 29 (48.3%). Exemplos: `PT*VIA*ETRF-00023-651`, `PT*VIA*ETRF-00023-652`, `PT*VIA*ETRF-00023-653`

| site | tomada | detalhe |
|---|---|---|
| `TRF-00023` | `PT*VIA*ETRF-00023-651` | iec62196T2COMBO: usage_type vazio |
| `TRF-00023` | `PT*VIA*ETRF-00023-652` | chademo: usage_type vazio |
| `TRF-00023` | `PT*VIA*ETRF-00023-653` | iec62196T2COMBO: usage_type vazio |
| `TRF-00024` | `PT*VIA*ETRF-00024-654` | iec62196T2COMBO: usage_type vazio |
| `TRF-00024` | `PT*VIA*ETRF-00024-655` | iec62196T2COMBO: usage_type vazio |
| `TRF-00025` | `PT*VIA*ETRF-00025-656` | iec62196T2COMBO: usage_type vazio |
| `TRF-00025` | `PT*VIA*ETRF-00025-657` | iec62196T2COMBO: usage_type vazio |
| `TRF-00026` | `PT*VIA*ETRF-00026-658` | iec62196T2COMBO: usage_type vazio |
| … | … | +6 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-VIAV)) |

[↑ índice](#indice)

</details>

<a id="opc-SEGM"></a>

<details>
<summary><b>SEGM — SEGMA - Serviços de Engenharia Gestão e Manutenção Lda (73 sites, 134 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 3 de 73 (4.1%). Exemplos: `PDL-00024`, `PVC-00004`, `VPT-00003`

| site | tomada | detalhe |
|---|---|---|
| `PDL-00024` | `` | 86,4% avariado em 24.76 dias |
| `PVC-00004` | `` | 81,5% avariado em 24.76 dias |
| `VPT-00003` | `` | 81,1% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 14 de 73 (19.2%). Exemplos: `AGH-00004`, `AGH-00006`, `AGH-00007`

| site | tomada | detalhe |
|---|---|---|
| `AGH-00004` | `` | «Segma» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| `AGH-00006` | `` | «Segma» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| `AGH-00007` | `` | «Segma» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| `AGH-00008` | `` | «Segma» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| `AGH-00010` | `` | «SEGMA – Serviços de Engenharia Gestão e Manutenção Lda» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| `RGR-00004` | `` | «Segma» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| `RGR-00005` | `` | «Segma» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| `RGR-00006` | `` | «Segma» (modal: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda») |
| … | … | +6 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-SEGM)) |

[↑ índice](#indice)

</details>

<a id="opc-HIGH"></a>

<details>
<summary><b>HIGH — HighGreenPower (39 sites, 40 pontos)</b> · 1 MÉDIO, 2 BAIXO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 3 de 39 (7.7%). Exemplos: `CTM-00005`, `CTM-00006`, `LRA-00036`

| site | tomada | detalhe |
|---|---|---|
| `CTM-00005` | `` | 100,0% avariado em 24.76 dias |
| `CTM-00006` | `` | 100,0% avariado em 24.76 dias |
| `LRA-00036` | `` | 100,0% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 15 de 39 (38.5%). Exemplos: `ABF-00110`, `ABF-00111`, `CNF-00003`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00110` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| `ABF-00111` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| `CNF-00003` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| `CTM-00005` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| `CTM-00006` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| `GRD-00032` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| `LRA-00036` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| `MGR-00022` | `` | «High Green Power, Unipessoal Lda.» (modal: «HighGreenPower») |
| … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HIGH)) |

### [BAIXO] Código postal fora do formato CP7 ou cidade em falta
- **Regra (`postcode_format`, `nap`):** `city` vazia, `postcode` vazio ou fora do formato `NNNN-NNN`
- **Afetados:** 1 de 39 (2.6%). Exemplos: `VRS-HOTEL-MONTE-REI-C02`

| site | tomada | detalhe |
|---|---|---|
| `VRS-HOTEL-MONTE-REI-C02` | `` | city=Vila Real de Santo António postcode=— |

[↑ índice](#indice)

</details>

<a id="opc-LOUL"></a>

<details>
<summary><b>LOUL — Loulé Concelho Global, EM (33 sites, 70 pontos)</b> · 2 MÉDIO, 2 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 3 de 70 (4.3%). Exemplos: `PT*LCG*E*LLE*00196*01`, `PT*LCG*E*LLE*00058*03`, `PT*LCG*E*LLE*00196*02`

| site | tomada | detalhe |
|---|---|---|
| `LLE-00196` | `PT*LCG*E*LLE*00196*01` | iec62196T2COMBO mode4DC: 900 V / 250 A / 100 kW (ratio 0,44) |
| `LLE-00058` | `PT*LCG*E*LLE*00058*03` | iec62196T2 mode3AC3p: 400 V / 125 A / 43 kW (ratio 0,50) |
| `LLE-00196` | `PT*LCG*E*LLE*00196*02` | chademo mode4DC: 500 V / 200 A / 50 kW (ratio 0,50) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 7 de 33 (21.2%). Exemplos: `LLE-00058`, `LLE-00063`, `LLE-00065`

| site | tomada | detalhe |
|---|---|---|
| `LLE-00058` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00063` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00065` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00068` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00070` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00067` | `` | 86,6% avariado em 24.76 dias |
| `LLE-00059` | `` | 86,3% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 5 de 33 (15.2%). Exemplos: `LLE-00073`, `LLE-00074`, `LLE-00085`

| site | tomada | detalhe |
|---|---|---|
| `LLE-00073` | `` | «Loulé Concelho Global» (modal: «Loulé Concelho Global, EM») |
| `LLE-00074` | `` | «Loulé Concelho Global» (modal: «Loulé Concelho Global, EM») |
| `LLE-00085` | `` | «Loulé Concelho Global» (modal: «Loulé Concelho Global, EM») |
| `LLE-00132` | `` | «Loulé Concelho Global» (modal: «Loulé Concelho Global, EM») |
| `LLE-00133` | `` | «Loulé Concelho Global» (modal: «Loulé Concelho Global, EM») |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 1 de 70 (1.4%). Exemplos: `LLE-00196-01`

| site | tomada | detalhe |
|---|---|---|
| `LLE-00196` | `LLE-00196-01` | OSM 920 V; Circutor Raption 100 (920 V) |

[↑ índice](#indice)

</details>

<a id="opc-LOGI"></a>

<details>
<summary><b>LOGI — uCharge (26 sites, 35 pontos)</b> · 1 ALTO, 2 MÉDIO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 35 (2.9%). Exemplos: `CSC-00125-01`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00125` | `CSC-00125-01` | OSM 1000 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 35 (5.7%). Exemplos: `PT*LOG*E*CSC*00126*01`, `PT*LOG*E*CSC*00126*02`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00126` | `PT*LOG*E*CSC*00126*01` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |
| `CSC-00126` | `PT*LOG*E*CSC*00126*02` | iec62196T2COMBO mode4DC: 1000 V / 375 A / 150 kW (ratio 0,40) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 10 de 26 (38.5%). Exemplos: `CSC-00125`, `LSB-00202`, `LSB-00203`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00125` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00202` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00203` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00204` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00475` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00476` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00477` | `` | 100,0% avariado em 24.76 dias |
| `ODV-00053` | `` | 100,0% avariado em 24.76 dias |
| … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-LOGI)) |

[↑ índice](#indice)

</details>

<a id="opc-VEIM"></a>

<details>
<summary><b>VEIM — Veimonte Lda (20 sites, 35 pontos)</b> · 1 ALTO, 2 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 2 de 35 (5.7%). Exemplos: `EPS-00005-02`, `VCD-00040-02`

| site | tomada | detalhe |
|---|---|---|
| `EPS-00005` | `EPS-00005-02` | OSM 750 V; Volt-E ST36STAT (750 V) |
| `VCD-00040` | `VCD-00040-02` | OSM 750 V; Volt-E ST36STAT (750 V) |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 1 de 35 (2.9%). Exemplos: `PT*VEI*E*MMN*00004*03`

| site | tomada | detalhe |
|---|---|---|
| `MMN-00004` | `PT*VEI*E*MMN*00004*03` | iec62196T2 mode3AC3p: 400 V / 125 A / 43 kW (ratio 0,50) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 3 de 20 (15.0%). Exemplos: `EVR-00016`, `RDD-00004`, `RDD-00003`

| site | tomada | detalhe |
|---|---|---|
| `EVR-00016` | `` | 100,0% avariado em 24.76 dias |
| `RDD-00004` | `` | 100,0% avariado em 24.76 dias |
| `RDD-00003` | `` | 95,9% avariado em 24.76 dias |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 6 de 35 (17.1%). Exemplos: `EPS-00005-01`, `PRT-00211-01`, `PRT-00211-02`

| site | tomada | detalhe |
|---|---|---|
| `EPS-00005` | `EPS-00005-01` | OSM 500 V |
| `PRT-00211` | `PRT-00211-01` | OSM 500 V |
| `PRT-00211` | `PRT-00211-02` | OSM 500 V |
| `VCD-00040` | `VCD-00040-01` | OSM 500 V |
| `VND-00005` | `VND-00005-01` | OSM 500 V |
| `VND-00005` | `VND-00005-02` | OSM 500 V |

[↑ índice](#indice)

</details>

<a id="opc-EVPW"></a>

<details>
<summary><b>EVPW — EVpower, Charging Solutions Lda (22 sites, 46 pontos)</b> · 1 ALTO, 1 MÉDIO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 46 (2.2%). Exemplos: `MFR-00025-01`

| site | tomada | detalhe |
|---|---|---|
| `MFR-00025` | `MFR-00025-01` | OSM 1000 V |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 9 de 22 (40.9%). Exemplos: `FND-00005`, `FND-00006`, `LGA-00035`

| site | tomada | detalhe |
|---|---|---|
| `FND-00005` | `` | 100,0% avariado em 24.76 dias |
| `FND-00006` | `` | 100,0% avariado em 24.76 dias |
| `LGA-00035` | `` | 100,0% avariado em 24.76 dias |
| `OER-00014` | `` | 100,0% avariado em 24.76 dias |
| `PTM-00003` | `` | 100,0% avariado em 24.76 dias |
| `PTM-00046` | `` | 100,0% avariado em 24.76 dias |
| `PTM-00071` | `` | 100,0% avariado em 24.76 dias |
| `PTM-00072` | `` | 100,0% avariado em 24.76 dias |
| … | … | +1 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EVPW)) |

[↑ índice](#indice)

</details>

<a id="opc-GREE"></a>

<details>
<summary><b>GREE — GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA (16 sites, 17 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 10 de 16 (62.5%). Exemplos: `LRS-00064`, `OER-00146`, `OER-00152`

| site | tomada | detalhe |
|---|---|---|
| `LRS-00064` | `` | 100,0% avariado em 24.76 dias |
| `OER-00146` | `` | 100,0% avariado em 24.76 dias |
| `OER-00152` | `` | 100,0% avariado em 24.76 dias |
| `OER-00159` | `` | 100,0% avariado em 24.76 dias |
| `OER-00160` | `` | 100,0% avariado em 24.76 dias |
| `OER-00164` | `` | 100,0% avariado em 24.76 dias |
| `OER-00154` | `` | 98,7% avariado em 24.76 dias |
| `OER-00163` | `` | 94,4% avariado em 24.76 dias |
| … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GREE)) |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 1 de 16 (6.2%). Exemplos: `OER-00159`

| site | tomada | detalhe |
|---|---|---|
| `OER-00159` | `` | «Green Charge - Mobilidade Eletrica» (modal: «GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA») |

[↑ índice](#indice)

</details>

<a id="opc-CMEL"></a>

<details>
<summary><b>CMEL — CME (22 sites, 23 pontos)</b> · 1 ALTO, 1 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 23 (4.3%). Exemplos: `STR-00070-01`

| site | tomada | detalhe |
|---|---|---|
| `STR-00070` | `STR-00070-01` | OSM 920 V; Ingeteam Rapid 60 (1000 V) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 5 de 22 (22.7%). Exemplos: `LRA-00160`, `LRA-00161`, `LRA-00162`

| site | tomada | detalhe |
|---|---|---|
| `LRA-00160` | `` | 100,0% avariado em 24.76 dias |
| `LRA-00161` | `` | 100,0% avariado em 24.76 dias |
| `LRA-00162` | `` | 100,0% avariado em 24.76 dias |
| `TND-00017` | `` | 100,0% avariado em 24.76 dias |
| `TND-00019` | `` | 100,0% avariado em 24.76 dias |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 2 de 23 (8.7%). Exemplos: `PT*CME*E*OER*00300*01`, `PT*CME*E*OER*00301*01`

| site | tomada | detalhe |
|---|---|---|
| `OER-00300` | `PT*CME*E*OER*00300*01` | iec62196T2: usage_type vazio |
| `OER-00301` | `PT*CME*E*OER*00301*01` | iec62196T2: usage_type vazio |

[↑ índice](#indice)

</details>

<a id="opc-LUSI"></a>

<details>
<summary><b>LUSI — LUSIADAENERGIA, S.A. (16 sites, 28 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 28 (7.1%). Exemplos: `PT*LUZ*E*LGA*00047*01`, `PT*LUZ*E*LGA*00047*02`

| site | tomada | detalhe |
|---|---|---|
| `LGA-00047` | `PT*LUZ*E*LGA*00047*01` | iec62196T2COMBO mode4DC: 1000 V / 190 A / 120 kW (ratio 0,63) |
| `LGA-00047` | `PT*LUZ*E*LGA*00047*02` | iec62196T2COMBO mode4DC: 1000 V / 190 A / 120 kW (ratio 0,63) |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 6 de 28 (21.4%). Exemplos: `PT*LUZ*E*ABF*00193*01`, `PT*LUZ*E*ABF*00194*01`, `PT*LUZ*E*ABF*00217*01`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00193` | `PT*LUZ*E*ABF*00193*01` | iec62196T2: usage_type vazio |
| `ABF-00194` | `PT*LUZ*E*ABF*00194*01` | iec62196T2: usage_type vazio |
| `ABF-00217` | `PT*LUZ*E*ABF*00217*01` | iec62196T2: usage_type vazio |
| `ABF-00217` | `PT*LUZ*E*ABF*00217*02` | iec62196T2: usage_type vazio |
| `LGA-00049` | `PT*LUZ*E*LGA*00049*01` | iec62196T2: usage_type vazio |
| `LLE-00266` | `PT*LUZ*E*LLE*00266*01` | iec62196T2: usage_type vazio |

[↑ índice](#indice)

</details>

<a id="opc-PLUG"></a>

<details>
<summary><b>PLUG — e-Plug, Lda (31 sites, 62 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 8 de 31 (25.8%). Exemplos: `LGA-00014`, `LGS-00008`, `LLE-00053`

| site | tomada | detalhe |
|---|---|---|
| `LGA-00014` | `` | 100,0% avariado em 24.76 dias |
| `LGS-00008` | `` | 100,0% avariado em 24.76 dias |
| `LLE-00053` | `` | 100,0% avariado em 24.76 dias |
| `MTJ-00012` | `` | 100,0% avariado em 24.76 dias |
| `SNT-00064` | `` | 100,0% avariado em 24.76 dias |
| `TMR-00007` | `` | 100,0% avariado em 24.76 dias |
| `TMR-00009` | `` | 100,0% avariado em 24.76 dias |
| `ARV-00005` | `` | 89,7% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-CAPW"></a>

<details>
<summary><b>CAPW — Capwatt Services (14 sites, 74 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 6 de 14 (42.9%). Exemplos: `CVL-00009`, `GMR-00072`, `LSB-00379`

| site | tomada | detalhe |
|---|---|---|
| `CVL-00009` | `` | «Capwatt Services, S.A.» (modal: «Capwatt Services») |
| `GMR-00072` | `` | «Capwatt Services, S.A.» (modal: «Capwatt Services») |
| `LSB-00379` | `` | «Capwatt Services, S.A.» (modal: «Capwatt Services») |
| `LSB-00380` | `` | «Capwatt Services, S.A.» (modal: «Capwatt Services») |
| `LSB-00635` | `` | «Capwatt Services, S.A.» (modal: «Capwatt Services») |
| `LSB-00636` | `` | «Capwatt Services, S.A.» (modal: «Capwatt Services») |

[↑ índice](#indice)

</details>

<a id="opc-CIRC"></a>

<details>
<summary><b>CIRC — Circuitos Energy Solutions, Lda. (12 sites, 22 pontos)</b> · 2 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 4 de 22 (18.2%). Exemplos: `PT*CIR*E*PRD*00007*01`, `PT*CIR*E*MDB*00003*1`, `PT*CIR*E*PRD*00007*02`

| site | tomada | detalhe |
|---|---|---|
| `PRD-00007` | `PT*CIR*E*PRD*00007*01` | iec62196T2COMBO mode4DC: 920 V / 250 A / 50 kW (ratio 0,22) |
| `MDB-00003` | `PT*CIR*E*MDB*00003*1` | iec62196T2COMBO mode4DC: 920 V / 72 A / 24 kW (ratio 0,36) |
| `PRD-00007` | `PT*CIR*E*PRD*00007*02` | chademo mode4DC: 500 V / 250 A / 50 kW (ratio 0,40) |
| `LSB-00273` | `PT*CIR*E*LSB*00273*1` | iec62196T2 mode3AC3p: 230 V / 32 A / 7,40 kW (ratio 0,58) |

### [MÉDIO] Ponto declarado trifásico sem potência trifásica
- **Regra (`fake_3p`, `nap`):** `mode3AC3p` com tensão 230/240 V e potência declarada `< 11 kW`
- **Afetados:** 1 de 22 (4.5%). Exemplos: `PT*CIR*E*LSB*00273*1`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00273` | `PT*CIR*E*LSB*00273*1` | 7,40 kW a 230 V em mode3AC3p |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 2 de 12 (16.7%). Exemplos: `MDB-00003`, `PRD-00016`

| site | tomada | detalhe |
|---|---|---|
| `MDB-00003` | `` | «Circuitos de Inovação» (modal: «Circuitos Energy Solutions, Lda.») |
| `PRD-00016` | `` | «Circuitos de Inovação» (modal: «Circuitos Energy Solutions, Lda.») |

[↑ índice](#indice)

</details>

<a id="opc-EMAC"></a>

<details>
<summary><b>EMAC — EMACOM - Telecomunicações da Madeira, Unipessoal, Lda (25 sites, 45 pontos)</b> · 1 ALTO, 1 MÉDIO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 45 (2.2%). Exemplos: `SCR-00023-03`

| site | tomada | detalhe |
|---|---|---|
| `SCR-00023` | `SCR-00023-03` | OSM 500 V |

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 45 (4.4%). Exemplos: `PT*EMA*E*SCR*00023*03`, `PT*EMA*E*MCH*00002*03`

| site | tomada | detalhe |
|---|---|---|
| `SCR-00023` | `PT*EMA*E*SCR*00023*03` | iec62196T2COMBO mode4DC: 950 V / 125 A / 60 kW (ratio 0,51) |
| `MCH-00002` | `PT*EMA*E*MCH*00002*03` | iec62196T2COMBO mode4DC: 950 V / 120 A / 60 kW (ratio 0,53) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 3 de 45 (6.7%). Exemplos: `FNC-00040-01`, `FNC-00040-02`, `MCH-00002-03`

| site | tomada | detalhe |
|---|---|---|
| `FNC-00040` | `FNC-00040-01` | OSM 1000 V |
| `FNC-00040` | `FNC-00040-02` | OSM 1000 V |
| `MCH-00002` | `MCH-00002-03` | OSM 1000 V |

[↑ índice](#indice)

</details>

<a id="opc-FRTR"></a>

<details>
<summary><b>FRTR — FRONTROW, LDA (5 sites, 8 pontos)</b> · 3 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 4 de 8 (50.0%). Exemplos: `PT*FRR*E*BJA*00065*01`, `PT*FRR*E*BJA*00065*02`, `PT*FRR*E*CNT*00038*01`

| site | tomada | detalhe |
|---|---|---|
| `BJA-00065` | `PT*FRR*E*BJA*00065*01` | iec62196T2COMBO mode4DC: 950 V / 133 A / 50 kW (ratio 0,40) |
| `BJA-00065` | `PT*FRR*E*BJA*00065*02` | iec62196T2COMBO mode4DC: 950 V / 133 A / 50 kW (ratio 0,40) |
| `CNT-00038` | `PT*FRR*E*CNT*00038*01` | iec62196T2COMBO mode4DC: 950 V / 133 A / 50 kW (ratio 0,40) |
| `CNT-00038` | `PT*FRR*E*CNT*00038*02` | iec62196T2COMBO mode4DC: 950 V / 133 A / 50 kW (ratio 0,40) |

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 1 de 5 (20.0%). Exemplos: `AVR-00068`

| site | tomada | detalhe |
|---|---|---|
| `AVR-00068` | `` | Aveiro -> Águeda (22.0 km) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 5 (20.0%). Exemplos: `CNT-00038`

| site | tomada | detalhe |
|---|---|---|
| `CNT-00038` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-IHOM"></a>

<details>
<summary><b>IHOM — iHome Lda (6 sites, 10 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 4 de 10 (40.0%). Exemplos: `PT*IHM*E*ABF*00050*01`, `PT*IHM*E*ABF*00051*01`, `PT*IHM*E*ABF*00050*02`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00050` | `PT*IHM*E*ABF*00050*01` | iec62196T2COMBO mode4DC: 920 V / 375 A / 120 kW (ratio 0,35) |
| `ABF-00051` | `PT*IHM*E*ABF*00051*01` | iec62196T2COMBO mode4DC: 920 V / 200 A / 90 kW (ratio 0,49) |
| `ABF-00050` | `PT*IHM*E*ABF*00050*02` | chademo mode4DC: 500 V / 200 A / 50 kW (ratio 0,50) |
| `ABF-00051` | `PT*IHM*E*ABF*00051*02` | chademo mode4DC: 500 V / 200 A / 50 kW (ratio 0,50) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 2 de 10 (20.0%). Exemplos: `ABF-00050-01`, `ABF-00051-01`

| site | tomada | detalhe |
|---|---|---|
| `ABF-00050` | `ABF-00050-01` | OSM 1000 V |
| `ABF-00051` | `ABF-00051-01` | OSM 1000 V |

[↑ índice](#indice)

</details>

<a id="opc-PTER"></a>

<details>
<summary><b>PTER — PETROTERMICA ENERGIA, S.A. (2 sites, 4 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 3 de 4 (75.0%). Exemplos: `PT*PTE*E*EPS*00040*01`, `PT*PTE*E*EPS*00040*02`, `PT*PTE*E*VFR*00078*02`

| site | tomada | detalhe |
|---|---|---|
| `EPS-00040` | `PT*PTE*E*EPS*00040*01` | iec62196T2COMBO mode4DC: 950 V / 120 A / 60 kW (ratio 0,53) |
| `EPS-00040` | `PT*PTE*E*EPS*00040*02` | iec62196T2COMBO mode4DC: 950 V / 120 A / 60 kW (ratio 0,53) |
| `VFR-00078` | `PT*PTE*E*VFR*00078*02` | iec62196T2COMBO mode4DC: 950 V / 120 A / 60 kW (ratio 0,53) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 3 de 4 (75.0%). Exemplos: `EPS-00040-01`, `EPS-00040-02`, `VFR-00078-02`

| site | tomada | detalhe |
|---|---|---|
| `EPS-00040` | `EPS-00040-01` | OSM 1000 V |
| `EPS-00040` | `EPS-00040-02` | OSM 1000 V |
| `VFR-00078` | `VFR-00078-02` | OSM 1000 V |

[↑ índice](#indice)

</details>

<a id="opc-GENJ"></a>

<details>
<summary><b>GENJ — Generation Journey Lda (21 sites, 41 pontos)</b> · 2 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 3 de 41 (7.3%). Exemplos: `PT*GEN*E*GMR*00103*01`, `PT*GEN*E*GMR*00103*02`, `PT*GEN*E*GMR*00104*1`

| site | tomada | detalhe |
|---|---|---|
| `GMR-00103` | `PT*GEN*E*GMR*00103*01` | iec62196T2 mode2AC1p: 240 V / 50 A / 7,40 kW (ratio 0,62) |
| `GMR-00103` | `PT*GEN*E*GMR*00103*02` | iec62196T2 mode2AC1p: 240 V / 50 A / 7,40 kW (ratio 0,62) |
| `GMR-00104` | `PT*GEN*E*GMR*00104*1` | iec62196T2 mode2AC1p: 240 V / 50 A / 7,40 kW (ratio 0,62) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 21 (4.8%). Exemplos: `GMR-00104`

| site | tomada | detalhe |
|---|---|---|
| `GMR-00104` | `` | 100,0% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 1 de 21 (4.8%). Exemplos: `GMR-00082`

| site | tomada | detalhe |
|---|---|---|
| `GMR-00082` | `` | «Generation Journey» (modal: «Generation Journey Lda») |

[↑ índice](#indice)

</details>

<a id="opc-MOBI"></a>

<details>
<summary><b>MOBI — MOBIE (6 sites, 11 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 4 de 6 (66.7%). Exemplos: `BRG-00006`, `CLD-00004`, `GMR-00016`

| site | tomada | detalhe |
|---|---|---|
| `BRG-00006` | `` | 100,0% avariado em 24.76 dias |
| `CLD-00004` | `` | 100,0% avariado em 24.76 dias |
| `GMR-00016` | `` | 100,0% avariado em 24.76 dias |
| `MOBI-LSB-01610` | `` | 82,9% avariado em 24.76 dias |

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 1 de 11 (9.1%). Exemplos: `PT*MOB*E*MOBI*LSB*02327*01`

| site | tomada | detalhe |
|---|---|---|
| `MOBI-LSB-02327` | `PT*MOB*E*MOBI*LSB*02327*01` | iec62196T2: usage_type vazio |

[↑ índice](#indice)

</details>

<a id="opc-AUCH"></a>

<details>
<summary><b>AUCH — Auchan (3 sites, 3 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 3 de 3 (100.0%). Exemplos: `CSC-00422`, `CSC-00423`, `CSC-00424`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00422` | `` | 100,0% avariado em 24.76 dias |
| `CSC-00423` | `` | 100,0% avariado em 24.76 dias |
| `CSC-00424` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-CARG"></a>

<details>
<summary><b>CARG — Cargga Inteligente (6 sites, 12 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 3 de 6 (50.0%). Exemplos: `PTL-00006`, `VCT-00026`, `VLN-00005`

| site | tomada | detalhe |
|---|---|---|
| `PTL-00006` | `` | 100,0% avariado em 24.76 dias |
| `VCT-00026` | `` | 100,0% avariado em 24.76 dias |
| `VLN-00005` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-FACT"></a>

<details>
<summary><b>FACT — FactorENERGIA (38 sites, 76 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 3 de 38 (7.9%). Exemplos: `MCH-00003`, `PMZ-00006`, `PTS-00001`

| site | tomada | detalhe |
|---|---|---|
| `MCH-00003` | `` | 100,0% avariado em 24.76 dias |
| `PMZ-00006` | `` | 100,0% avariado em 24.76 dias |
| `PTS-00001` | `` | 82,5% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-WENE"></a>

<details>
<summary><b>WENE — WENEA SERVICES SPAIN S.L. (2 sites, 4 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 4 (50.0%). Exemplos: `PT*WEN*E*LSB*00611*01`, `PT*WEN*E*LSB*00611*02`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00611` | `PT*WEN*E*LSB*00611*01` | iec62196T2 mode2AC1p: 240 V / 63 A / 7,40 kW (ratio 0,49) |
| `LSB-00611` | `PT*WEN*E*LSB*00611*02` | iec62196T2 mode2AC1p: 240 V / 63 A / 7,40 kW (ratio 0,49) |

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 2 (50.0%). Exemplos: `LSB-00611`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00611` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-BBGE"></a>

<details>
<summary><b>BBGE — Morenergy (4 sites, 6 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 4 (25.0%). Exemplos: `AJZPUB1`

| site | tomada | detalhe |
|---|---|---|
| `AJZPUB1` | `` | 91,4% avariado em 24.76 dias |

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 1 de 4 (25.0%). Exemplos: `VVRPUB1`

| site | tomada | detalhe |
|---|---|---|
| `VVRPUB1` | `` | «BBG Energia Unipessoal, Lda» (modal: «Morenergy») |

[↑ índice](#indice)

</details>

<a id="opc-BINT"></a>

<details>
<summary><b>BINT — Bluint (2 sites, 4 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Coordenadas noutro concelho do mesmo distrito
- **Regra (`caop_concelho`, `caop`):** Polígono oficial CAOP diverge do concelho do código (mesmo distrito)
- **Afetados:** 2 de 2 (100.0%). Exemplos: `MOBI-VCT-00010`, `VCT-00051`

| site | tomada | detalhe |
|---|---|---|
| `MOBI-VCT-00010` | `` | Viana do Castelo -> Melgaço (60.0 km) |
| `VCT-00051` | `` | Viana do Castelo -> Melgaço (60.0 km) |

[↑ índice](#indice)

</details>

<a id="opc-BRIG"></a>

<details>
<summary><b>BRIG — Brightcity S.A. (2 sites, 4 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 4 (50.0%). Exemplos: `PT*BRI*E*MTS*00192*01`, `PT*BRI*E*MTS*00192*02`

| site | tomada | detalhe |
|---|---|---|
| `MTS-00192` | `PT*BRI*E*MTS*00192*01` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |
| `MTS-00192` | `PT*BRI*E*MTS*00192*02` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 60 kW (ratio 0,30) |

[↑ índice](#indice)

</details>

<a id="opc-CSCP"></a>

<details>
<summary><b>CSCP — Cascais Proxima (8 sites, 16 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] Grafias fragmentadas do nome do operador
- **Regra (`name_fragmentation`, `nap`):** Mesmo `operator_id` publicado com várias grafias de `operator_name`
- **Afetados:** 2 de 8 (25.0%). Exemplos: `CSC-00109`, `CSC-00110`

| site | tomada | detalhe |
|---|---|---|
| `CSC-00109` | `` | «Cascais Próxima» (modal: «Cascais Proxima») |
| `CSC-00110` | `` | «Cascais Próxima» (modal: «Cascais Proxima») |

[↑ índice](#indice)

</details>

<a id="opc-EPOC"></a>

<details>
<summary><b>EPOC — EPOCH (2 sites, 5 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 2 de 2 (100.0%). Exemplos: `LSB-00814`, `LSB-00816`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00814` | `` | 100,0% avariado em 24.76 dias |
| `LSB-00816` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-INVP"></a>

<details>
<summary><b>INVP — Intervilapraia (1 sites, 3 pontos)</b> · 1 ALTO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 3 (33.3%). Exemplos: `CMN-00022-02`

| site | tomada | detalhe |
|---|---|---|
| `CMN-00022` | `CMN-00022-02` | OSM 750 V; Volt-E ST36STAT (750 V) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 1 de 3 (33.3%). Exemplos: `CMN-00022-01`

| site | tomada | detalhe |
|---|---|---|
| `CMN-00022` | `CMN-00022-01` | OSM 500 V |

[↑ índice](#indice)

</details>

<a id="opc-MOBA"></a>

<details>
<summary><b>MOBA — MOBI A - Mobilidade e Ambiente, Lda (5 sites, 10 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 2 de 5 (40.0%). Exemplos: `LSB-01016`, `AMD-00116`

| site | tomada | detalhe |
|---|---|---|
| `LSB-01016` | `` | 90,4% avariado em 24.76 dias |
| `AMD-00116` | `` | 89,6% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-PQTJ"></a>

<details>
<summary><b>PQTJ — Parques Tejo, E.M. (2 sites, 2 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] `usage_type` em falta
- **Regra (`usage_missing`, `nap`):** `usage_type` vazio ou nulo
- **Afetados:** 2 de 2 (100.0%). Exemplos: `PT*PQT*E*OER*00296*01`, `PT*PQT*E*OER*00297*01`

| site | tomada | detalhe |
|---|---|---|
| `OER-00296` | `PT*PQT*E*OER*00296*01` | iec62196T2: usage_type vazio |
| `OER-00297` | `PT*PQT*E*OER*00297*01` | iec62196T2: usage_type vazio |

[↑ índice](#indice)

</details>

<a id="opc-SARE"></a>

<details>
<summary><b>SARE — Superareosa Supermercados, Lda (1 sites, 3 pontos)</b> · 1 ALTO, 1 BAIXO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 3 (33.3%). Exemplos: `VCT-00042-02`

| site | tomada | detalhe |
|---|---|---|
| `VCT-00042` | `VCT-00042-02` | OSM 750 V; Volt-E ST36STAT (750 V) |

### [BAIXO] Tensão DC difere do OSM na mesma classe
- **Regra (`dc_voltage_diff`, `hardware`):** Mesma classe (<500 V ou >500 V), mas valor distinto do registado no OSM
- **Afetados:** 1 de 3 (33.3%). Exemplos: `VCT-00042-01`

| site | tomada | detalhe |
|---|---|---|
| `VCT-00042` | `VCT-00042-01` | OSM 500 V |

[↑ índice](#indice)

</details>

<a id="opc-SCRZ"></a>

<details>
<summary><b>SCRZ — Município de Santa Cruz (3 sites, 3 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 2 de 3 (66.7%). Exemplos: `SCR-00018`, `SCR-00019`

| site | tomada | detalhe |
|---|---|---|
| `SCR-00018` | `` | 100,0% avariado em 24.76 dias |
| `SCR-00019` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-SDBR"></a>

<details>
<summary><b>SDBR — SodiBraga - Supermercados Lda (2 sites, 6 pontos)</b> · 1 ALTO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 2 de 6 (33.3%). Exemplos: `BRG-00081-02`, `BRG-00083-02`

| site | tomada | detalhe |
|---|---|---|
| `BRG-00081` | `BRG-00081-02` | OSM 1000 V |
| `BRG-00083` | `BRG-00083-02` | OSM 1000 V |

[↑ índice](#indice)

</details>

<a id="opc-SFAF"></a>

<details>
<summary><b>SFAF — Superfafe- supermercados,lda (2 sites, 6 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 6 (33.3%). Exemplos: `PT*SFF*E*FAF*00004*01`, `PT*SFF*E*FAF*00004*02`

| site | tomada | detalhe |
|---|---|---|
| `FAF-00004` | `PT*SFF*E*FAF*00004*01` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 90 kW (ratio 0,45) |
| `FAF-00004` | `PT*SFF*E*FAF*00004*02` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 90 kW (ratio 0,45) |

[↑ índice](#indice)

</details>

<a id="opc-SGMR"></a>

<details>
<summary><b>SGMR — Superguimarães - Supermercados,lda (2 sites, 6 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 6 (33.3%). Exemplos: `PT*SGM*E*GMR*00022*01`, `PT*SGM*E*GMR*00022*02`

| site | tomada | detalhe |
|---|---|---|
| `GMR-00022` | `PT*SGM*E*GMR*00022*01` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 120 kW (ratio 0,60) |
| `GMR-00022` | `PT*SGM*E*GMR*00022*02` | iec62196T2COMBO mode4DC: 1000 V / 200 A / 120 kW (ratio 0,60) |

[↑ índice](#indice)

</details>

<a id="opc-VISA"></a>

<details>
<summary><b>VISA — VISACASA - SERVIÇOS DE ASSISTÊNCIA E MANUTENÇÃO GLOBAL S.A. (6 sites, 14 pontos)</b> · 1 ALTO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 2 de 14 (14.3%). Exemplos: `VIS-00021-02`, `VIS-00022-02`

| site | tomada | detalhe |
|---|---|---|
| `VIS-00021` | `VIS-00021-02` | OSM 750 V; Volt-E ST36STAT (750 V) |
| `VIS-00022` | `VIS-00022-02` | OSM 750 V; Volt-E ST36STAT (750 V) |

[↑ índice](#indice)

</details>

<a id="opc-ZUND"></a>

<details>
<summary><b>ZUND — Zunder (1 sites, 2 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (subdeclaração)
- **Regra (`ohm_under`, `nap`):** `ratio = max_power_w / esperada < 0,75`
- **Afetados:** 2 de 2 (100.0%). Exemplos: `PT*ZND*E*BRG*00085*01`, `PT*ZND*E*BRG*00085*02`

| site | tomada | detalhe |
|---|---|---|
| `BRG-00085` | `PT*ZND*E*BRG*00085*01` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 23 kW (ratio 0,05) |
| `BRG-00085` | `PT*ZND*E*BRG*00085*02` | iec62196T2COMBO mode4DC: 1000 V / 500 A / 23 kW (ratio 0,05) |

[↑ índice](#indice)

</details>

<a id="opc-BELM"></a>

<details>
<summary><b>BELM — Blk Mobility, LDA (7 sites, 17 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 7 (14.3%). Exemplos: `MMV-00009`

| site | tomada | detalhe |
|---|---|---|
| `MMV-00009` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-EZC3"></a>

<details>
<summary><b>EZC3 — EZ - CHARG3, Lda (15 sites, 15 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 15 (6.7%). Exemplos: `AMD-00051`

| site | tomada | detalhe |
|---|---|---|
| `AMD-00051` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-EZUR"></a>

<details>
<summary><b>EZUR — Ezu Energia (2 sites, 4 pontos)</b> · 1 ALTO</summary>

### [ALTO] Classe de tensão DC errada para carros de 800 V
- **Regra (`dc_800v_class`, `hardware`):** NAP e equipamento instalado (OSM/catálogo) em lados opostos de 500 V
- **Afetados:** 1 de 4 (25.0%). Exemplos: `MLD-00013-02`

| site | tomada | detalhe |
|---|---|---|
| `MLD-00013` | `MLD-00013-02` | OSM 1000 V |

[↑ índice](#indice)

</details>

<a id="opc-GRCA"></a>

<details>
<summary><b>GRCA — GRCAPP (1 sites, 2 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 1 (100.0%). Exemplos: `BCL-00003`

| site | tomada | detalhe |
|---|---|---|
| `BCL-00003` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-IMAG"></a>

<details>
<summary><b>IMAG — Image4all - Eficiência Energética, Comunicação e Imagem (5 sites, 9 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 5 (20.0%). Exemplos: `LSB-00797`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00797` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-NEUR"></a>

<details>
<summary><b>NEUR — Neureifen - Electric Mobility, Lda (4 sites, 8 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 4 (25.0%). Exemplos: `LSB-00447`

| site | tomada | detalhe |
|---|---|---|
| `LSB-00447` | `` | 93,3% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

<a id="opc-SOLX"></a>

<details>
<summary><b>SOLX — SOLX (4 sites, 8 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Posto com avaria prolongada no AmpereArchive (>= 80%)
- **Regra (`prolonged_outage`, `archive`):** Percentagem observada em `outOfOrder`/`inoperative` >= 80% na janela
- **Afetados:** 1 de 4 (25.0%). Exemplos: `RPN-00004`

| site | tomada | detalhe |
|---|---|---|
| `RPN-00004` | `` | 100,0% avariado em 24.76 dias |

[↑ índice](#indice)

</details>

## Mudanças de OPCs (desde 2026-12-14)

Sem alterações significativas de OPCs desde o censo anterior.

## Metodologia

- Gerado deterministicamente por `scripts/opc_anomalies.py` (sem LLM).
- Evidência completa por linha em `Agents-outputs/anomalias-evidence.csv` e `Agents-outputs/anomalias-details.md`.
- Os destaques editoriais semanais são gerados separadamente por `Agents/insights.md` em `Agents-outputs/insights-results.md`.
