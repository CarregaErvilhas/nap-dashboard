# Anomalias — dados estáticos NAP (2026-12-03, snapshot 2026-12-03T03:00:04.274Z)

Snapshot: `data/nap_static_sites.csv` e `data/nap_static_points.csv` (ETL `scripts/nap_etl.py`), obtidos em 2026-12-03T17:04:50+00:00; `last_updated` mais recente nos sites em 2026-12-03T03:00:04.274Z; o XML não está presente nesta corrida, por isso o `publicationTime` não foi relido. Totais: **8 954 sites**, **19 938 linhas de conector** (19 894 pontos distintos `(site_id, point_id)`), **92 OPC** com `operator_id` (mais 135 sites sem operador). Potência: **1 678 linhas** com `ratio > 1,25` (CRÍTICO) e **3 695 linhas** com `ratio < 0,75` (MÉDIO), em 49 grupos — a evidência exaustiva está em [anomalias-evidence.csv](./anomalias-evidence.csv) e [anomalias-details.md](./anomalias-details.md).

> **Agrupamento por OPC:** o tracker PCVE não foi sincronizado nesta corrida (`data/tracker_meta.json`, `data/tracker_errors.csv` e `data/opc_registry_authority.csv` ausentes), por isso o agrupamento usa o `operator_id` do NAP e não o PartyId do tracker. Os 135 sites publicados sem `operator_id` (códigos numéricos como `0001PL0002` e `0002PL0003`, sem prefixo de operador) formam o grupo «Sem OPC no NAP»; pelo tracker são `CONT`.

## Resumo por OPC

| OPC (id — nome) | sites | pontos | impossíveis | suspeitos | categorias |
|---|---|---|---|---|---|
| ATLA — Atlante | 604 | 1392 | 417 | 797 | sobre-potência, modo AC/DC, sub-potência, I=600, teto DC, CP4/cidade, formato/modo, grafias, usage_type, CP7 |
| EPKS — Telpark | 44 | 437 | 376 | 437 | sobre-potência, sub-potência, usage_type |
| CONT — Modelo Continente Hipermercados, S.A. | 443 | 940 | 284 | 1126 | sobre-potência, V/I=0, fora de PT, sub-potência, CP4/cidade, usage_type, brands, city, postcode |
| REPS — REPSOL Portuguesa Lda | 226 | 586 | 187 | 271 | sobre-potência, teto AC, modo AC/DC, sub-potência, CP4/cidade, teto DC, sufixo eMI3, grafias, usage_type |
| GLPP — Galp Power OPC | 1636 | 3497 | 147 | 2198 | sobre-potência, modo AC/DC, conector duplicado, sub-potência, CP4/cidade, formato/modo, grafias, usage_type, CP7 |
| — (sem OPC no NAP) | 135 | 284 | 134 | 419 | sobre-potência, V/I=0, fora de PT, sub-potência, CP4/cidade, usage_type, brands, operador em falta, postcode, city |
| TRUE — WOWPLUG | 788 | 1577 | 48 | 97 | sobre-potência, CP4/cidade, sub-potência, usage_type |
| HORZ — Powerdot, S.A | 806 | 2209 | 35 | 518 | sobre-potência, sub-potência, CP4/cidade, usage_type, auth |
| HEXA — HEXAGONAL OCEAN, LDA | 38 | 76 | 34 | 38 | sobre-potência, CP4/cidade, grafias |
| EMEL — EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. | 94 | 206 | 32 | 120 | sobre-potência, grafias, usage_type |
| EDPC — EDP Comercial | 1693 | 3564 | 13 | 857 | sobre-potência, sem tipo/modo, sub-potência, CP4/cidade, I=600, usage_type |
| TSLA — Tesla | 9 | 192 | 8 | 201 | teto AC, modo AC/DC, sub-potência, CP4/cidade, usage_type, brands, CP7, auth |
| MOON — MOON | 26 | 48 | 8 | 8 | sobre-potência, sub-potência |
| MLTR — Galp \| Mobiletric | 108 | 222 | 5 | 21 | sobre-potência, sub-potência, CP4/cidade |
| CEPS — Moeve | 38 | 77 | 4 | 76 | sobre-potência, sub-potência, CP4/cidade, usage_type |
| ACCI — ACCIONA | 16 | 29 | 3 | 42 | sobre-potência, sub-potência, usage_type, grafias, CP7 |
| NRGS — Original Sunenergy, Lda | 7 | 16 | 3 | 2 | sobre-potência, sub-potência, CP4/cidade |
| ECOI — Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda | 62 | 155 | 2 | 101 | sobre-potência, sub-potência, CP4/cidade, grafias, usage_type |
| GLPG — Galpgeste | 116 | 298 | 2 | 73 | sobre-potência, sub-potência, CP4/cidade |
| GOLD — Gold Energy | 11 | 20 | 2 | 15 | sobre-potência, grafias, usage_type |
| FCTO — Iberdrola \| BP Pulse | 339 | 795 | 1 | 856 | teto AC, modo AC/DC, sub-potência, I=600, teto DC, CP4/cidade, grafias, usage_type |
| KLCS — KLC | 88 | 109 | 1 | 13 | sobre-potência, sub-potência, CP4/cidade, usage_type |
| EVIO — EVIO - Electrical Mobility | 20 | 31 | 1 | 12 | sobre-potência, sub-potência, usage_type |
| ALFA — Alfa Energia | 13 | 25 | 1 | 2 | conector duplicado, sub-potência |
| PARI — Parinox Energia | 7 | 8 | 1 | 1 | sobre-potência, sub-potência |
| EVGR — Green Evolut, LDA | 6 | 10 | 1 | 0 | conector duplicado |
| MOTA — Mota-Engil Renewing | 203 | 368 | 0 | 188 | sub-potência, usage_type |
| HELX — Helexia II Energy Services, Lda. | 238 | 457 | 0 | 177 | sub-potência, CP4/cidade, usage_type |
| PRIO — Prio.E Mobility Solutions, Lda | 162 | 294 | 0 | 136 | sub-potência, CP4/cidade, usage_type |
| SEGM — SEGMA - Serviços de Engenharia Gestão e Manutenção Lda | 73 | 134 | 0 | 73 | CP4/cidade, grafias |
| HIGH — HighGreenPower | 47 | 49 | 0 | 71 | CP4/cidade, grafias, brands, formato do site, postcode |
| DTEI — DTE, Instalacoes Especiais | 87 | 205 | 0 | 58 | sub-potência, usage_type |
| IBRD — Iberdrola Clientes Portugal, Unipessoal, Lda | 197 | 392 | 0 | 52 | sub-potência, CP4/cidade, usage_type |
| REMO — REMO | 16 | 38 | 0 | 39 | sub-potência, CP4/cidade |
| LOUL — Loulé Concelho Global, EM | 33 | 70 | 0 | 36 | sub-potência, grafias |
| ENBL — Enable Mobility Solutions, S.A. | 24 | 53 | 0 | 24 | sub-potência, usage_type |
| GENJ — Generation Journey Lda | 21 | 41 | 0 | 24 | sub-potência, CP4/cidade, grafias |
| VIAV — Via Verde Transição Energética, S.A. | 12 | 29 | 0 | 24 | sub-potência, I=600, CP4/cidade, usage_type |
| ZUNP — Zunder Portugal | 13 | 25 | 0 | 24 | usage_type |
| CIRC — Circuitos Energy Solutions, Lda. | 12 | 22 | 0 | 16 | sub-potência, grafias |
| GREE — GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA | 16 | 17 | 0 | 16 | grafias |
| CAPW — Capwatt Services | 14 | 74 | 0 | 14 | grafias |
| LOGI — uCharge | 26 | 35 | 0 | 12 | CP4/cidade, sub-potência |
| IONY — IONITY GmbH | 20 | 106 | 0 | 9 | CP4/cidade, CP7 |
| CSCP — Cascais Proxima | 8 | 16 | 0 | 8 | grafias |
| BBGE — Morenergy | 3 | 4 | 0 | 7 | brands, grafias, formato do site |
| LUSI — LUSIADAENERGIA, S.A. | 15 | 26 | 0 | 7 | sub-potência, CP4/cidade, usage_type |
| FRTR — FRONTROW, LDA | 5 | 8 | 0 | 5 | sub-potência, CP4/cidade |
| EVCE — EVCE POWER, LDA. / MOBISMART | 53 | 93 | 0 | 4 | sub-potência, CP4/cidade |
| IHOM — iHome Lda | 6 | 10 | 0 | 4 | sub-potência |
| PTER — PETROTERMICA ENERGIA, S.A. | 2 | 4 | 0 | 4 | sub-potência, CP4/cidade |
| EMAC — EMACOM - Telecomunicações da Madeira, Unipessoal, Lda | 25 | 45 | 0 | 3 | sub-potência, CP4/cidade |
| BINT — Bluint | 2 | 4 | 0 | 2 | CP4/cidade |
| BRIG — Brightcity S.A. | 2 | 4 | 0 | 2 | sub-potência |
| CMEL — CME | 22 | 23 | 0 | 2 | usage_type |
| PLUG — e-Plug, Lda | 31 | 62 | 0 | 2 | CP4/cidade |
| PQTJ — Parques Tejo, E.M. | 2 | 2 | 0 | 2 | usage_type |
| SFAF — Superfafe- supermercados,lda | 2 | 6 | 0 | 2 | sub-potência |
| SGMR — Superguimarães - Supermercados,lda | 2 | 6 | 0 | 2 | sub-potência |
| VEIM — Veimonte Lda | 20 | 35 | 0 | 2 | sub-potência, CP4/cidade |
| WENE — WENEA SERVICES SPAIN S.L. | 2 | 4 | 0 | 2 | sub-potência |
| ZUND — Zunder | 1 | 2 | 0 | 2 | sub-potência |
| CARG — Cargga Inteligente | 6 | 12 | 0 | 1 | CP4/cidade |
| FACT — FactorENERGIA | 38 | 76 | 0 | 1 | CP4/cidade |
| MOBI — MOBIE | 6 | 11 | 0 | 1 | usage_type |
| AUCH — Auchan | 3 | 3 | 0 | 0 |  |
| BELM — Blk Mobility, LDA | 7 | 17 | 0 | 0 |  |
| BLUE — Bluecharge, Lda | 5 | 10 | 0 | 0 |  |
| CEVE — CEVE | 4 | 10 | 0 | 0 |  |
| CONM — ConectaMais, Lda | 3 | 6 | 0 | 0 |  |
| EMOB — Emobtec - Tec. Mobilidade Elétrica, unipessoal Lda | 2 | 4 | 0 | 0 |  |
| EPOC — EPOCH | 2 | 5 | 0 | 0 |  |
| EVAE — EVAZ Energy | 4 | 9 | 0 | 0 |  |
| EVPW — EVpower, Charging Solutions Lda | 22 | 46 | 0 | 0 |  |
| EZC3 — EZ - CHARG3, Lda | 15 | 15 | 0 | 0 |  |
| EZUR — Ezu Energia | 2 | 4 | 0 | 0 |  |
| FRIO — Distrifrio Supermercados, Lda | 1 | 2 | 0 | 0 |  |
| GASF — GASFOMENTO - Sistemas e Instalações de Gás, S.A. | 5 | 16 | 0 | 0 |  |
| GRCA — GRCAPP | 1 | 2 | 0 | 0 |  |
| IMAG — Image4all - Eficiência Energética, Comunicação e Imagem | 5 | 9 | 0 | 0 |  |
| INVP — Intervilapraia | 1 | 3 | 0 | 0 |  |
| KPMS — KPM Serviços de Engenheria, Unip Lda | 1 | 3 | 0 | 0 |  |
| MEOE — MEO Energia - Comercialização de Energia, SA | 1 | 2 | 0 | 0 |  |
| MOBA — MOBI A - Mobilidade e Ambiente, Lda | 5 | 10 | 0 | 0 |  |
| NEUR — Neureifen - Electric Mobility, Lda | 4 | 8 | 0 | 0 |  |
| PACO — PACORP, LDA | 1 | 1 | 0 | 0 |  |
| PROP — PROPEL - PRODUTOS DE PETRÓLEO, LDA | 2 | 6 | 0 | 0 |  |
| SARE — Superareosa Supermercados, Lda | 1 | 3 | 0 | 0 |  |
| SCRZ — Município de Santa Cruz | 3 | 3 | 0 | 0 |  |
| SDBR — SodiBraga - Supermercados Lda | 2 | 6 | 0 | 0 |  |
| SILV — Silver Ridge - Asset Management | 2 | 4 | 0 | 0 |  |
| SOLX — SOLX | 4 | 8 | 0 | 0 |  |
| VISA — VISACASA - SERVIÇOS DE ASSISTÊNCIA E MANUTENÇÃO GLOBAL S.A. | 6 | 14 | 0 | 0 |  |

Legenda: *impossíveis* = objetos distintos afetados por categorias CRÍTICO (linhas de conector, pontos ou sites, sem contar duas vezes o mesmo objeto); *suspeitos* = objetos distintos afetados por categorias ALTO/MÉDIO/BAIXO. Um objeto pode contar em mais de uma categoria (ex. um Type2 a 150 kW conta no modo, no teto da tomada e na sub-declaração). Os OPC sem qualquer anomalia aparecem no quadro com a coluna *categorias* vazia e não têm secção própria.

<a id="indice"></a>

<a id="indice"></a>

## Índice

- [Índice](#sec-ndice) · 93 MÉDIO, 68 BAIXO, 35 CRÍTICO, 3 ALTO

<a id="sec-ndice"></a>

<details open>
<summary><b>Índice</b> · 93 MÉDIO, 68 BAIXO, 35 CRÍTICO, 3 ALTO</summary>

- [ATLA — Atlante (604 sites, 1392 pontos)](#opc-ATLA) · 5 MÉDIO, 3 BAIXO, 2 CRÍTICO
- [EPKS — Telpark (44 sites, 437 pontos)](#opc-EPKS) · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO
- [CONT — Modelo Continente Hipermercados, S.A. (443 sites, 940 pontos)](#opc-CONT) · 4 BAIXO, 2 CRÍTICO, 2 MÉDIO, 1 ALTO
- [REPS — REPSOL Portuguesa Lda (226 sites, 586 pontos)](#opc-REPS) · 4 MÉDIO, 3 CRÍTICO, 2 BAIXO
- [GLPP — Galp Power OPC (1636 sites, 3497 pontos)](#opc-GLPP) · 3 CRÍTICO, 3 MÉDIO, 3 BAIXO
- [Sem OPC no NAP (135 sites, 284 pontos)](#sec-sem-opc-no-nap-135-sites-284-pontos) · 5 BAIXO, 2 CRÍTICO, 2 MÉDIO, 1 ALTO
- [TRUE — WOWPLUG (788 sites, 1577 pontos)](#opc-TRUE) · 2 MÉDIO, 1 CRÍTICO, 1 BAIXO
- [HORZ — Powerdot, S.A (806 sites, 2209 pontos)](#opc-HORZ) · 2 MÉDIO, 2 BAIXO, 1 CRÍTICO
- [HEXA — HEXAGONAL OCEAN, LDA (38 sites, 76 pontos)](#opc-HEXA) · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO
- [EMEL — EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. (94 sites, 206 pontos)](#opc-EMEL) · 2 BAIXO, 1 CRÍTICO
- [EDPC — EDP Comercial (1693 sites, 3564 pontos)](#opc-EDPC) · 3 MÉDIO, 1 CRÍTICO, 1 ALTO, 1 BAIXO
- [TSLA — Tesla (9 sites, 192 pontos)](#opc-TSLA) · 4 BAIXO, 2 CRÍTICO, 2 MÉDIO
- [MOON — MOON (26 sites, 48 pontos)](#opc-MOON) · 1 CRÍTICO, 1 MÉDIO
- [MLTR — Galp | Mobiletric (108 sites, 222 pontos)](#opc-MLTR) · 2 MÉDIO, 1 CRÍTICO
- [CEPS — Moeve (38 sites, 77 pontos)](#opc-CEPS) · 2 MÉDIO, 1 CRÍTICO, 1 BAIXO
- [ACCI — ACCIONA (16 sites, 29 pontos)](#opc-ACCI) · 3 BAIXO, 1 CRÍTICO, 1 MÉDIO
- [NRGS — Original Sunenergy, Lda (7 sites, 16 pontos)](#opc-NRGS) · 2 MÉDIO, 1 CRÍTICO
- [ECOI — Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda (62 sites, 155 pontos)](#opc-ECOI) · 2 MÉDIO, 2 BAIXO, 1 CRÍTICO
- [GLPG — Galpgeste (116 sites, 298 pontos)](#opc-GLPG) · 2 MÉDIO, 1 CRÍTICO
- [GOLD — Gold Energy (11 sites, 20 pontos)](#opc-GOLD) · 2 BAIXO, 1 CRÍTICO
- [FCTO — Iberdrola | BP Pulse (339 sites, 795 pontos)](#opc-FCTO) · 4 MÉDIO, 2 CRÍTICO, 2 BAIXO
- [KLCS — KLC (88 sites, 109 pontos)](#opc-KLCS) · 2 MÉDIO, 1 CRÍTICO, 1 BAIXO
- [EVIO — EVIO - Electrical Mobility (20 sites, 31 pontos)](#opc-EVIO) · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO
- [ALFA — Alfa Energia (13 sites, 25 pontos)](#opc-ALFA) · 1 CRÍTICO, 1 MÉDIO
- [PARI — Parinox Energia (7 sites, 8 pontos)](#opc-PARI) · 1 CRÍTICO, 1 MÉDIO
- [EVGR — Green Evolut, LDA (6 sites, 10 pontos)](#opc-EVGR) · 1 CRÍTICO
- [MOTA — Mota-Engil Renewing (203 sites, 368 pontos)](#opc-MOTA) · 1 MÉDIO, 1 BAIXO
- [HELX — Helexia II Energy Services, Lda. (238 sites, 457 pontos)](#opc-HELX) · 2 MÉDIO, 1 BAIXO
- [PRIO — Prio.E Mobility Solutions, Lda (162 sites, 294 pontos)](#opc-PRIO) · 2 MÉDIO, 1 BAIXO
- [SEGM — SEGMA - Serviços de Engenharia Gestão e Manutenção Lda (73 sites, 134 pontos)](#opc-SEGM) · 1 MÉDIO, 1 BAIXO
- [HIGH — HighGreenPower (47 sites, 49 pontos)](#opc-HIGH) · 4 BAIXO, 1 MÉDIO
- [DTEI — DTE, Instalacoes Especiais (87 sites, 205 pontos)](#opc-DTEI) · 1 MÉDIO, 1 BAIXO
- [IBRD — Iberdrola Clientes Portugal, Unipessoal, Lda (197 sites, 392 pontos)](#opc-IBRD) · 2 MÉDIO, 1 BAIXO
- [REMO — REMO (16 sites, 38 pontos)](#opc-REMO) · 2 MÉDIO
- [LOUL — Loulé Concelho Global, EM (33 sites, 70 pontos)](#opc-LOUL) · 1 MÉDIO, 1 BAIXO
- [ENBL — Enable Mobility Solutions, S.A. (24 sites, 53 pontos)](#opc-ENBL) · 1 MÉDIO, 1 BAIXO
- [GENJ — Generation Journey Lda (21 sites, 41 pontos)](#opc-GENJ) · 2 MÉDIO, 1 BAIXO
- [VIAV — Via Verde Transição Energética, S.A. (12 sites, 29 pontos)](#opc-VIAV) · 3 MÉDIO, 1 BAIXO
- [ZUNP — Zunder Portugal (13 sites, 25 pontos)](#opc-ZUNP) · 1 BAIXO
- [CIRC — Circuitos Energy Solutions, Lda. (12 sites, 22 pontos)](#opc-CIRC) · 1 MÉDIO, 1 BAIXO
- [GREE — GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA (16 sites, 17 pontos)](#opc-GREE) · 1 BAIXO
- [CAPW — Capwatt Services (14 sites, 74 pontos)](#opc-CAPW) · 1 BAIXO
- [LOGI — uCharge (26 sites, 35 pontos)](#opc-LOGI) · 2 MÉDIO
- [IONY — IONITY GmbH (20 sites, 106 pontos)](#opc-IONY) · 1 MÉDIO, 1 BAIXO
- [CSCP — Cascais Proxima (8 sites, 16 pontos)](#opc-CSCP) · 1 BAIXO
- [BBGE — Morenergy (3 sites, 4 pontos)](#opc-BBGE) · 3 BAIXO
- [LUSI — LUSIADAENERGIA, S.A. (15 sites, 26 pontos)](#opc-LUSI) · 2 MÉDIO, 1 BAIXO
- [FRTR — FRONTROW, LDA (5 sites, 8 pontos)](#opc-FRTR) · 2 MÉDIO
- [EVCE — EVCE POWER, LDA. / MOBISMART (53 sites, 93 pontos)](#opc-EVCE) · 2 MÉDIO
- [IHOM — iHome Lda (6 sites, 10 pontos)](#opc-IHOM) · 1 MÉDIO
- [PTER — PETROTERMICA ENERGIA, S.A. (2 sites, 4 pontos)](#opc-PTER) · 2 MÉDIO
- [EMAC — EMACOM - Telecomunicações da Madeira, Unipessoal, Lda (25 sites, 45 pontos)](#opc-EMAC) · 2 MÉDIO
- [BINT — Bluint (2 sites, 4 pontos)](#opc-BINT) · 1 MÉDIO
- [BRIG — Brightcity S.A. (2 sites, 4 pontos)](#opc-BRIG) · 1 MÉDIO
- [CMEL — CME (22 sites, 23 pontos)](#opc-CMEL) · 1 BAIXO
- [PLUG — e-Plug, Lda (31 sites, 62 pontos)](#opc-PLUG) · 1 MÉDIO
- [PQTJ — Parques Tejo, E.M. (2 sites, 2 pontos)](#opc-PQTJ) · 1 BAIXO
- [SFAF — Superfafe- supermercados,lda (2 sites, 6 pontos)](#opc-SFAF) · 1 MÉDIO
- [SGMR — Superguimarães - Supermercados,lda (2 sites, 6 pontos)](#opc-SGMR) · 1 MÉDIO
- [VEIM — Veimonte Lda (20 sites, 35 pontos)](#opc-VEIM) · 2 MÉDIO
- [WENE — WENEA SERVICES SPAIN S.L. (2 sites, 4 pontos)](#opc-WENE) · 1 MÉDIO
- [ZUND — Zunder (1 sites, 2 pontos)](#opc-ZUND) · 1 MÉDIO
- [CARG — Cargga Inteligente (6 sites, 12 pontos)](#opc-CARG) · 1 MÉDIO
- [FACT — FactorENERGIA (38 sites, 76 pontos)](#opc-FACT) · 1 MÉDIO
- [MOBI — MOBIE (6 sites, 11 pontos)](#opc-MOBI) · 1 BAIXO

<a id="opc-ATLA"></a>

<details open>
<summary><b>ATLA — Atlante (604 sites, 1392 pontos)</b> · 5 MÉDIO, 3 BAIXO, 2 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 417 de 1392 linhas de conector (30,0%). Exemplos: `CSC-00518-01`, `CSC-00518`, `CSC-00518-02`, `ALR-80001-01`, `ALR-80001`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `CSC-00518-01` | `CSC-00518` | iec62196T2 | mode2AC1p | 230 V / 10 A / 7,40 kW | 3,22 |
| `CSC-00518-02` | `CSC-00518` | iec62196T2 | mode2AC1p | 230 V / 10 A / 7,40 kW | 3,22 |
| `ALR-80001-01` | `ALR-80001` | iec62196T2 | mode3AC3p | 230 V / 10 A / 8 kW | 2,01 |
| `ALR-80001-02` | `ALR-80001` | iec62196T2 | mode3AC3p | 230 V / 10 A / 8 kW | 2,01 |
| `CSC-00511-01` | `CSC-00511` | iec62196T2 | mode3AC3p | 230 V / 10 A / 7,40 kW | 1,86 |
| `CSC-00511-02` | `CSC-00511` | iec62196T2 | mode3AC3p | 230 V / 10 A / 7,40 kW | 1,86 |
| `CSC-00519-01` | `CSC-00519` | iec62196T2 | mode3AC3p | 230 V / 10 A / 7,40 kW | 1,86 |
| `CSC-00519-02` | `CSC-00519` | iec62196T2 | mode3AC3p | 230 V / 10 A / 7,40 kW | 1,86 |
| `ACH-00021-01` | `ACH-00021` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| … | … | … | … | … | +408 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [CRÍTICO] Conector incompatível com o modo de carga
- **Regra:** tipos só-DC (`chademo`, `iec62196T1COMBO`, `iec62196T2COMBO`, `pantograph*`) em `mode1*`/`mode2*`/`mode3*`, ou tipos só-AC (`domestic*`, `cee*`, `iec60309x2*`, `iec62196T1`, `yazaki`, `iec62196T2`, `iec62196T3*`) em `mode4DC`/`ccs`.
- **Afetados:** 2 de 1392 linhas de conector (0,1%). Exemplos: `CBR-00090-03`, `CBR-00090`, `PRT-00225-03`, `PRT-00225`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato | P |
|---|---|---|---|---|---|
| `CBR-00090-03` | `CBR-00090` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
| `PRT-00225-03` | `PRT-00225` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
- **Veredito:** impossível — a tomada não suporta o modo declarado.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 182 de 1392 linhas de conector (13,1%). Exemplos: `ACH-00042-01`, `ACH-00042`, `ACH-00042-02`, `OBD-00026-01`, `OBD-00026`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `ACH-00042-01` | `ACH-00042` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 40 kW | 0,13 |
| `ACH-00042-02` | `ACH-00042` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 40 kW | 0,13 |
| `OBD-00026-01` | `OBD-00026` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 50 kW | 0,17 |
| `OBD-00026-02` | `OBD-00026` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 50 kW | 0,17 |
| `CSC-00569-01` | `CSC-00569` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 55 kW | 0,18 |
| `CSC-00569-02` | `CSC-00569` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 55 kW | 0,18 |
| `CVD-00006-01` | `CVD-00006` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 55 kW | 0,18 |
| `CVD-00006-02` | `CVD-00006` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 55 kW | 0,18 |
| `AMT-00042-01` | `AMT-00042` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| … | … | … | … | … | +173 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] Corrente de 600 A declarada
- **Regra:** `max_current = 600 A`, valor cru já observado como placeholder em conectores DC.
- **Afetados:** 8 de 1392 linhas de conector (0,6%). Exemplos: `PBL-00043-01`, `PBL-00043`, `PBL-00043-02`, `PBL-00044-01`, `PBL-00044`.
- **Evidência:**

| point_id | site_external_id | tomada | V | I (A) | P |
|---|---|---|---|---|---|
| `PBL-00043-01` | `PBL-00043` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `PBL-00043-02` | `PBL-00043` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `PBL-00044-01` | `PBL-00044` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `PBL-00044-02` | `PBL-00044` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `PBL-00045-01` | `PBL-00045` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `PBL-00045-02` | `PBL-00045` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `PBL-00046-01` | `PBL-00046` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `PBL-00046-02` | `PBL-00046` | iec62196T2COMBO | 1000 | 600 | 600 kW |
- **Veredito:** suspeito — 600 A é a corrente máxima teórica do padrão, não a do equipamento instalado.

### [MÉDIO] Teto de potência da tomada DC excedido
- **Regra:** `chademo` 400 kW; `iec62196T1COMBO`/`iec62196T2COMBO`/`tesla*` 500 kW; `pantograph*` 1500 kW.
- **Afetados:** 8 de 1392 linhas de conector (0,6%). Exemplos: `PBL-00043-01`, `PBL-00043`, `PBL-00043-02`, `PBL-00044-01`, `PBL-00044`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | P | teto |
|---|---|---|---|---|---|
| `PBL-00043-01` | `PBL-00043` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `PBL-00043-02` | `PBL-00043` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `PBL-00044-01` | `PBL-00044` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `PBL-00044-02` | `PBL-00044` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `PBL-00045-01` | `PBL-00045` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `PBL-00045-02` | `PBL-00045` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `PBL-00046-01` | `PBL-00046` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `PBL-00046-02` | `PBL-00046` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
- **Veredito:** suspeito — acima do que a tomada DC debita em Portugal; pode ser a potência do posto ou um erro de introdução.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 8 de 604 sites (1,3%). Exemplos: `FIG-00024`, `VFR-00080`, `BRR-00130`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `FIG-00024` | 8200-127 | Figueira da Foz | Albufeira |
| `VFR-00080` | 3700-534 | Santa Maria da Feira | São João da Madeira |
| `BRR-00130` | 2835-807 | Barreiro | Moita |
| `BRR-00131` | 2835-807 | Barreiro | Moita |
| `LSB-00661` | 2700-312 | Lisboa | Amadora |
| `CHV-80001` | 1800-028 | Chaves | Lisboa |
| `SLV-80002` | 8005-194 | Silves | Faro |
| `LRS-00239` | 2680-576 | Loures | Camarate |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [MÉDIO] `connector_format` sem convenção com o modo
- **Regra:** `socket` com `mode4DC`/`ccs`: tomada sem cabo num modo que exige cabo fixo. `cableMode3` em DC é a convenção de cabo fixo do feed e não é contada.
- **Afetados:** 2 de 1392 linhas de conector (0,1%). Exemplos: `SNS-00014-01`, `SNS-00014`, `PRT-00228-02`, `PRT-00228`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato |
|---|---|---|---|---|
| `SNS-00014-01` | `SNS-00014` | iec62196T2COMBO | mode4DC | socket |
| `PRT-00228-02` | `PRT-00228` | iec62196T2COMBO | mode4DC | socket |
- **Veredito:** suspeito — formato e modo não têm convenção documentada neste cruzamento.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 604 de 604 sites (100,0%). Exemplos: `AVR-00049`, `LRS-00098`, `CHV-00017`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `AVR-00049` | ATLA | Atlante | Atlante Infra Portugal S.A.; Atlante Infra Portugal S.a; Atlante Infra Portugal S.a.; Atlante Infra Portugal, S.A; Atlante Portugal |
| … | … | … | +603 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 49 de 1392 linhas de conector (3,5%). Exemplos: `MTS-00202-01`, `MTS-00202`, `MTS-00202-02`, `MTS-00203-01`, `MTS-00203`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `MTS-00202-01` | `MTS-00202` | iec62196T2COMBO |
| `MTS-00202-02` | `MTS-00202` | iec62196T2COMBO |
| `MTS-00203-01` | `MTS-00203` | iec62196T2COMBO |
| `MTS-00203-02` | `MTS-00203` | iec62196T2COMBO |
| `MTS-00204-01` | `MTS-00204` | iec62196T2COMBO |
| `MTS-00204-02` | `MTS-00204` | iec62196T2COMBO |
| `MTS-00205-01` | `MTS-00205` | iec62196T2COMBO |
| `MTS-00205-02` | `MTS-00205` | iec62196T2COMBO |
| `MTS-00206-01` | `MTS-00206` | iec62196T2COMBO |
| … | … | +40 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ATLA)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

### [BAIXO] `postcode` fora do formato CP7
- **Regra:** `postcode` não vazio que não casa `NNNN-NNN`.
- **Afetados:** 1 de 604 sites (0,2%). Exemplos: `ALQ-00017`, `AVR-00049-01`, `AVR-00049`.
- **Evidência:**

| site_external_id | postcode | cidade |
|---|---|---|
| `ALQ-00017` | 2580 | Alenquer |
- **Veredito:** suspeito — formato duvidoso; a CTT muda códigos e as grafias variam, por isso nunca CRÍTICO.

[↑ índice](#indice)

</details>

<a id="opc-EPKS"></a>

<details open>
<summary><b>EPKS — Telpark (44 sites, 437 pontos)</b> · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 376 de 437 linhas de conector (86,0%). Exemplos: `1FD08045-720C-4C64-BC6A-334D7BC462DD`, `LSB-01482`, `A9D88587-778D-47AD-873F-FE54C74B11BD`, `C207ED1C-47EC-4E82-BE0A-2B8E3058973E`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `1FD08045-720C-4C64-BC6A-334D7BC462DD` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 43 A / 30 kW | 1,74 |
| `A9D88587-778D-47AD-873F-FE54C74B11BD` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 43 A / 30 kW | 1,74 |
| `C207ED1C-47EC-4E82-BE0A-2B8E3058973E` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 43 A / 30 kW | 1,74 |
| `FB81FC9D-CC5A-477E-B885-DDB1AFC1F812` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 43 A / 30 kW | 1,74 |
| `08930350-7946-4048-AD20-A5C5770681FE` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 144 A / 100 kW | 1,74 |
| `38B59398-023C-4D04-B5CC-3F1F7BC6D5D2` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 144 A / 100 kW | 1,74 |
| `5EBE8A0A-BC75-4C9B-900D-08387AEE9892` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 144 A / 100 kW | 1,74 |
| `9DB3D8F0-76BF-4385-8D00-BC63F7BED40B` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 144 A / 100 kW | 1,74 |
| `BBDEEE91-B585-47C7-BF34-BED48982EA9A` | `LSB-01482` | iec62196T2COMBO | mode4DC | 400 V / 144 A / 100 kW | 1,74 |
| … | … | … | … | … | +367 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EPKS)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 28 de 437 linhas de conector (6,4%). Exemplos: `33D21560-9A31-4E25-95B3-06EE396C5A66`, `LSB-01470`, `707D9623-DAA9-4371-B7BE-CCF03A640C2A`, `CSC-00577`, `7952E4B9-4B3F-4B8D-B16A-0DE1988520B5`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `33D21560-9A31-4E25-95B3-06EE396C5A66` | `LSB-01470` | iec62196T2COMBO | mode4DC | 1000 V / 80 A / 30 kW | 0,38 |
| `707D9623-DAA9-4371-B7BE-CCF03A640C2A` | `CSC-00577` | iec62196T2COMBO | mode4DC | 1000 V / 80 A / 30 kW | 0,38 |
| `7952E4B9-4B3F-4B8D-B16A-0DE1988520B5` | `LSB-01470` | iec62196T2COMBO | mode4DC | 1000 V / 80 A / 30 kW | 0,38 |
| `D27A1C94-DA6E-4DD7-A14F-3F6D06499AF6` | `LSB-01470` | iec62196T2COMBO | mode4DC | 1000 V / 80 A / 30 kW | 0,38 |
| `D69EF9D0-A45E-4E68-A21E-4744B7ABF65B` | `CSC-00577` | iec62196T2COMBO | mode4DC | 1000 V / 80 A / 30 kW | 0,38 |
| `D95918FA-1CEB-4408-A2EB-E994A97540AC` | `CBR-00167` | iec62196T2COMBO | mode4DC | 1000 V / 80 A / 30 kW | 0,38 |
| `E007B85C-DA33-4EE7-BC2F-E912E5D10695` | `CBR-00167` | iec62196T2COMBO | mode4DC | 1000 V / 80 A / 30 kW | 0,38 |
| `1E67BD51-9F31-4F89-A350-FD990F3E01BB` | `LSB-01456` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 172 kW | 0,43 |
| `A69487F9-4606-4582-8B92-004926D71AB6` | `LSB-01456` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 172 kW | 0,43 |
| … | … | … | … | … | +19 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EPKS)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 437 de 437 linhas de conector (100,0%). Exemplos: `044BDB0B-FFBA-4C02-8F73-2504699AC85F`, `PRT-00372`, `29FA5C24-A4C3-47B8-853D-196766AB06BD`, `3464669A-1C87-4466-B359-D1C4B2DF1FB3`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `044BDB0B-FFBA-4C02-8F73-2504699AC85F` | `PRT-00372` | iec62196T2 |
| `29FA5C24-A4C3-47B8-853D-196766AB06BD` | `PRT-00372` | iec62196T2 |
| `3464669A-1C87-4466-B359-D1C4B2DF1FB3` | `PRT-00372` | iec62196T2 |
| `3C6D90D1-801C-4160-80BB-B21BB312B560` | `PRT-00372` | iec62196T2 |
| `50D0133E-9133-4B6B-BAA7-A990F3928AED` | `PRT-00372` | iec62196T2 |
| `554B93E7-9AF7-40F5-9E5C-D017C20BAF78` | `PRT-00372` | iec62196T2 |
| `64016E5A-2708-4957-AD78-DC4D6EB1E40F` | `PRT-00372` | iec62196T2 |
| `69256D8B-312C-48D6-BDC1-1250B1111E05` | `PRT-00372` | iec62196T2 |
| `69AAED3D-03EE-42FD-B0F5-6103548D392A` | `PRT-00372` | iec62196T2 |
| … | … | +428 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EPKS)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-CONT"></a>

<details open>
<summary><b>CONT — Modelo Continente Hipermercados, S.A. (443 sites, 940 pontos)</b> · 4 BAIXO, 2 CRÍTICO, 2 MÉDIO, 1 ALTO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 236 de 940 linhas de conector (25,1%). Exemplos: `0002PL0007.01`, `0002PL0007`, `0002PL0007.02`, `0002PL0008.01`, `0002PL0008`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `0002PL0007.01` | `0002PL0007` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0007.02` | `0002PL0007` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0008.01` | `0002PL0008` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0008.02` | `0002PL0008` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0011.01` | `0002PL0011` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0011.02` | `0002PL0011` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0012.01` | `0002PL0012` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0012.02` | `0002PL0012` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0002PL0013.01` | `0002PL0013` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| … | … | … | … | … | +227 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [CRÍTICO] Tensão ou corrente a zero
- **Regra:** `voltage <= 0` ou `max_current <= 0` com `max_power_w` positivo.
- **Afetados:** 48 de 940 linhas de conector (5,1%). Exemplos: `0001PR0013.01`, `0001PR0013`, `0001PR0013.02`, `0002PR0020.01`, `0002PR0020`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | V | I (A) | P |
|---|---|---|---|---|---|---|
| `0001PR0013.01` | `0001PR0013` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0001PR0013.02` | `0001PR0013` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0002PR0020.01` | `0002PR0020` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0002PR0020.02` | `0002PR0020` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0004PR0004.01` | `0004PR0004` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0004PR0004.02` | `0004PR0004` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0004PR0005.01` | `0004PR0005` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0004PR0005.02` | `0004PR0005` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0107PR0005.01` | `0107PR0005` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| … | … | … | … | … | … | +39 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** impossível — a tomada não debita potência com tensão e corrente a zero; é um marcador por preencher.

### [ALTO] Coordenadas fora de Portugal
- **Regra:** coordenadas fora das caixas do continente, Açores e Madeira.
- **Afetados:** 35 de 443 sites (7,9%). Exemplos: `0107PR0005`, `0460PL0001`, `E071PL0001`.
- **Evidência:**

| site_external_id | cidade | latitude | longitude | nuts1 |
|---|---|---|---|---|
| `0107PR0005` | — | 18,55 | -68,35 | — |
| `0460PL0001` | — | 36,85 | 10,34 | — |
| `E071PL0001` | — | 32,33 | -64,71 | — |
| `E071PL0002` | — | 40,18 | -64,71 | — |
| `E071PL0003` | — | 40,18 | -64,71 | — |
| `E071PL0004` | — | 32,33 | -64,71 | — |
| `E071PL0006` | — | 32,33 | -64,71 | — |
| `E071PL0007` | — | 32,33 | -64,71 | — |
| `E071PL0008` | — | 32,33 | -64,71 | — |
| … | … | … | … | +26 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** suspeito — coordenadas fora de Portugal; provável erro de geocodificação.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 234 de 940 linhas de conector (24,9%). Exemplos: `1704PR0002.01`, `1704PR0002`, `1704PR0003.01`, `1704PR0003`, `0211PR0002.01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `1704PR0002.01` | `1704PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 133 A / 40 kW | 0,30 |
| `1704PR0003.01` | `1704PR0003` | iec62196T2COMBO | mode4DC | 1000 V / 133 A / 40 kW | 0,30 |
| `0211PR0002.01` | `0211PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `0211PR0002.02` | `0211PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `0279PR0002.01` | `0279PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `0279PR0002.02` | `0279PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `0280PR0002.01` | `0280PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `0280PR0002.02` | `0280PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `0293PR0002.01` | `0293PR0002` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| … | … | … | … | … | +225 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 124 de 443 sites (28,0%). Exemplos: `1004PR0002`, `0215PR0001`, `0215PR0002`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `1004PR0002` | 4465-675 | Leça do Balio | Matosinhos |
| `0215PR0001` | 2005-181 | Santarem | Santarém |
| `0215PR0002` | 2005-181 | Santarem | Santarém |
| `0215PR0004` | 2005-181 | Santarem | Santarém |
| `0255PL0001` | 2955-189 | Pinhal Novo | Palmela |
| `0255PR0002` | 2955-189 | Pinhal Novo | Palmela |
| `0256PL0001` | 2975-333 | Quinta do Conde | Sesimbra |
| `0256PR0002` | 2975-333 | Quinta do Conde | Sesimbra |
| `0256PR0003` | 2975-333 | Quinta do Conde | Sesimbra |
| … | … | … | +115 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 940 de 940 linhas de conector (100,0%). Exemplos: `1004PR0002.01`, `1004PR0002`, `1004PR0002.02`, `0001PR0013.01`, `0001PR0013`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `1004PR0002.01` | `1004PR0002` | iec62196T2COMBO |
| `1004PR0002.02` | `1004PR0002` | iec62196T2COMBO |
| `0001PR0013.01` | `0001PR0013` | iec62196T2COMBO |
| `0001PR0013.02` | `0001PR0013` | iec62196T2COMBO |
| `0001PR0030.01` | `0001PR0030` | iec62196T2COMBO |
| `0001PR0030.02` | `0001PR0030` | iec62196T2COMBO |
| `0001PR0031.01` | `0001PR0031` | iec62196T2COMBO |
| `0001PR0031.02` | `0001PR0031` | iec62196T2COMBO |
| `0001PR0032.01` | `0001PR0032` | iec62196T2COMBO |
| … | … | +931 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

### [BAIXO] `brands_accepted` vazio
- **Regra:** `brands_accepted` vazio ou nulo.
- **Afetados:** 940 de 940 linhas de conector (100,0%). Exemplos: `1004PR0002.01`, `1004PR0002`, `1004PR0002.02`, `0001PR0013.01`, `0001PR0013`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `1004PR0002.01` | `1004PR0002` | iec62196T2COMBO |
| `1004PR0002.02` | `1004PR0002` | iec62196T2COMBO |
| `0001PR0013.01` | `0001PR0013` | iec62196T2COMBO |
| `0001PR0013.02` | `0001PR0013` | iec62196T2COMBO |
| `0001PR0030.01` | `0001PR0030` | iec62196T2COMBO |
| `0001PR0030.02` | `0001PR0030` | iec62196T2COMBO |
| `0001PR0031.01` | `0001PR0031` | iec62196T2COMBO |
| `0001PR0031.02` | `0001PR0031` | iec62196T2COMBO |
| `0001PR0032.01` | `0001PR0032` | iec62196T2COMBO |
| … | … | +931 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** metadado em falta — a lista é global CEME e não discrimina o operador.

### [BAIXO] `city` em falta
- **Regra:** `city` vazio ou nulo.
- **Afetados:** 53 de 443 sites (12,0%). Exemplos: `0107PR0005`, `0213PL0001`, `0232PL0001`.
- **Evidência:**

| site_external_id | postcode | cidade |
|---|---|---|
| `0107PR0005` | — | — |
| `0213PL0001` | 2350-537 | — |
| `0232PL0001` | 2725-537 | — |
| `0232PL0002` | 2725-537 | — |
| `0232PR0003` | 2725-537 | — |
| `0246PR0003` | 2710-140 | — |
| `0250PR0002` | — | — |
| `0261PL0001` | — | — |
| `0261PR0002` | — | — |
| … | … | +44 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** suspeito — metadado em falta; não impede o carregamento.

### [BAIXO] `postcode` em falta
- **Regra:** `postcode` vazio ou nulo.
- **Afetados:** 52 de 443 sites (11,7%). Exemplos: `0107PR0005`, `0250PR0002`, `0261PL0001`.
- **Evidência:**

| site_external_id | cidade | postcode |
|---|---|---|
| `0107PR0005` | — | — |
| `0250PR0002` | — | — |
| `0261PL0001` | — | — |
| `0261PR0002` | — | — |
| `0375PR0002` | Leiria | — |
| `1943PL0001` | Penafiel | — |
| `1943PR0002` | Penafiel | — |
| `6174PL0001` | — | — |
| `6174PR0002` | — | — |
| … | … | +43 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CONT)) |
- **Veredito:** suspeito — metadado em falta; não impede o carregamento.

[↑ índice](#indice)

</details>

<a id="opc-REPS"></a>

<details open>
<summary><b>REPS — REPSOL Portuguesa Lda (226 sites, 586 pontos)</b> · 4 MÉDIO, 3 CRÍTICO, 2 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 187 de 586 linhas de conector (31,9%). Exemplos: `AVR-00038-03`, `AVR-00038`, `AVR-00038-01`, `AVR-00038-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `AVR-00038-03` | `AVR-00038` | iec62196T2 | mode3AC3p | 230 V / 63 A / 999,99 kW | 39,84 |
| `AVR-00038-01` | `AVR-00038` | chademo | mode4DC | 400 V / 125 A / 999,99 kW | 20,00 |
| `AVR-00038-02` | `AVR-00038` | iec62196T2COMBO | mode4DC | 400 V / 150 A / 999,99 kW | 16,67 |
| `VNG-00101-03` | `VNG-00101` | iec62196T2 | mode3AC3p | 230 V / 32 A / 43 kW | 3,37 |
| `MAI-00100-03` | `MAI-00100` | iec62196T2 | mode2AC1p | 230 V / 32 A / 22 kW | 2,99 |
| `MAI-00101-03` | `MAI-00101` | iec62196T2 | mode2AC1p | 230 V / 32 A / 22 kW | 2,99 |
| `MCV-00011-01` | `MCV-00011` | iec62196T2 | mode2AC1p | 230 V / 32 A / 22 kW | 2,99 |
| `MCV-00011-02` | `MCV-00011` | iec62196T2 | mode2AC1p | 230 V / 32 A / 22 kW | 2,99 |
| `MTS-00195-03` | `MTS-00195` | iec62196T2 | mode2AC1p | 230 V / 32 A / 22 kW | 2,99 |
| … | … | … | … | … | +178 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [CRÍTICO] Teto de potência da tomada AC excedido
- **Regra:** `max_power_w` acima do teto da família: domestic 7,4 kW; CEE/`iec60309x2*` 125 kW; `iec62196T1`/`yazaki` 20 kW; `iec62196T2` 50 kW; `iec62196T3*` 25 kW.
- **Afetados:** 1 de 586 linhas de conector (0,2%). Exemplos: `AVR-00038-03`, `AVR-00038`, `AVR-00038-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | P | teto |
|---|---|---|---|---|---|
| `AVR-00038-03` | `AVR-00038` | iec62196T2 | mode3AC3p | 999,99 kW | 50 kW |
- **Veredito:** impossível — a tomada AC não debita acima do teto da família; o valor é, quase sempre, a potência do posto.

### [CRÍTICO] Conector incompatível com o modo de carga
- **Regra:** tipos só-DC (`chademo`, `iec62196T1COMBO`, `iec62196T2COMBO`, `pantograph*`) em `mode1*`/`mode2*`/`mode3*`, ou tipos só-AC (`domestic*`, `cee*`, `iec60309x2*`, `iec62196T1`, `yazaki`, `iec62196T2`, `iec62196T3*`) em `mode4DC`/`ccs`.
- **Afetados:** 1 de 586 linhas de conector (0,2%). Exemplos: `VRL-00066-02`, `VRL-00066`, `VRL-00066-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato | P |
|---|---|---|---|---|---|
| `VRL-00066-02` | `VRL-00066` | iec62196T2COMBO | mode2AC1p | cableMode3 | 60 kW |
- **Veredito:** impossível — a tomada não suporta o modo declarado.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 26 de 586 linhas de conector (4,4%). Exemplos: `GMR-00164-02`, `GMR-00164`, `PRT-00140-02`, `PRT-00140`, `SNT-00073-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `GMR-00164-02` | `GMR-00164` | chademo | mode4DC | 800 V / 175 A / 60 kW | 0,43 |
| `PRT-00140-02` | `PRT-00140` | iec62196T2COMBO | mode4DC | 920 V / 150 A / 60 kW | 0,43 |
| `SNT-00073-02` | `SNT-00073` | iec62196T2COMBO | mode4DC | 920 V / 150 A / 60 kW | 0,43 |
| `STB-00023-02` | `STB-00023` | iec62196T2COMBO | mode4DC | 920 V / 150 A / 60 kW | 0,43 |
| `SCR-00026-01` | `SCR-00026` | iec62196T2COMBO | mode4DC | 800 V / 325 A / 120 kW | 0,46 |
| `SCR-00026-02` | `SCR-00026` | iec62196T2COMBO | mode4DC | 800 V / 325 A / 120 kW | 0,46 |
| `VRL-00067-01` | `VRL-00067` | iec62196T2COMBO | mode4DC | 800 V / 325 A / 120 kW | 0,46 |
| `VRL-00067-02` | `VRL-00067` | iec62196T2COMBO | mode4DC | 800 V / 325 A / 120 kW | 0,46 |
| `ODV-00012-02` | `ODV-00012` | iec62196T2COMBO | mode4DC | 750 V / 80 A / 30 kW | 0,50 |
| … | … | … | … | … | +17 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 7 de 226 sites (3,1%). Exemplos: `TNV-00003`, `CBR-00084`, `VIS-00085`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `TNV-00003` | 2840-166 | Torres Novas | Seixal |
| `CBR-00084` | 3130-200 | Coimbra | Soure |
| `VIS-00085` | 5370-205 | Viseu | Mirandela |
| `VIS-00086` | 5370-205 | Viseu | Mirandela |
| `BRR-00128` | 2835-490 | Barreiro | Moita |
| `OAZ-00008` | 3700-766 | Oliveira de Azeméis | São João da Madeira |
| `PRD-00046` | 4440-104 | Paredes | Valongo |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [MÉDIO] Teto de potência da tomada DC excedido
- **Regra:** `chademo` 400 kW; `iec62196T1COMBO`/`iec62196T2COMBO`/`tesla*` 500 kW; `pantograph*` 1500 kW.
- **Afetados:** 2 de 586 linhas de conector (0,3%). Exemplos: `AVR-00038-01`, `AVR-00038`, `AVR-00038-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | P | teto |
|---|---|---|---|---|---|
| `AVR-00038-01` | `AVR-00038` | chademo | mode4DC | 999,99 kW | 400 kW |
| `AVR-00038-02` | `AVR-00038` | iec62196T2COMBO | mode4DC | 999,99 kW | 500 kW |
- **Veredito:** suspeito — acima do que a tomada DC debita em Portugal; pode ser a potência do posto ou um erro de introdução.

### [MÉDIO] Sufixo eMI3 diferente do `point_id`
- **Regra:** último segmento do `point_external_id` não coincide, int-normalizado, com o sufixo de tomada do `point_id` (`…-01`/`….01`); ids nus, UUID e sufixos com mais de dois dígitos (tomada MOBI.E) ficam de fora.
- **Afetados:** 2 de 586 linhas de conector (0,3%). Exemplos: `OER-00279-01`, `OER-00279`, `OER-00279-02`.
- **Evidência:**

| point_id | point_external_id | site_external_id | sufixos |
|---|---|---|---|
| `OER-00279-01` | `PT*REP*E17563*2` | `OER-00279` | 2 ≠ 1 |
| `OER-00279-02` | `PT*REP*E17563*1` | `OER-00279` | 1 ≠ 2 |
- **Veredito:** suspeito — sufixo de tomada trocado; não impede o carregamento.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 226 de 226 sites (100,0%). Exemplos: `PRT-00097`, `LSB-00408`, `LSB-00552`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `PRT-00097` | REPS | REPSOL PORTUGUESA LDA | REPSOL Portuguesa Lda |
| … | … | … | +225 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 18 de 586 linhas de conector (3,1%). Exemplos: `STR-00078-01`, `STR-00078`, `STR-00078-02`, `STR-00078-03`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `STR-00078-01` | `STR-00078` | iec62196T2 |
| `STR-00078-02` | `STR-00078` | iec62196T2COMBO |
| `STR-00078-03` | `STR-00078` | chademo |
| `VRL-00066-01` | `VRL-00066` | iec62196T2COMBO |
| `VRL-00066-02` | `VRL-00066` | iec62196T2COMBO |
| `VRL-00067-01` | `VRL-00067` | iec62196T2COMBO |
| `VRL-00067-02` | `VRL-00067` | iec62196T2COMBO |
| `VCT-00076-01` | `VCT-00076` | iec62196T2 |
| `VCT-00076-02` | `VCT-00076` | iec62196T2COMBO |
| … | … | +9 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REPS)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-GLPP"></a>

<details open>
<summary><b>GLPP — Galp Power OPC (1636 sites, 3497 pontos)</b> · 3 CRÍTICO, 3 MÉDIO, 3 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 142 de 3499 linhas de conector (4,1%). Exemplos: `LGS-00013-02`, `LGS-00013`, `LGS-00014-02`, `LGS-00014`, `TVD-00028-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LGS-00013-02` | `LGS-00013` | iec62196T2 | mode2AC1p | 240 V / 32 A / 22 kW | 2,87 |
| `LGS-00014-02` | `LGS-00014` | iec62196T2 | mode2AC1p | 240 V / 32 A / 22 kW | 2,87 |
| `TVD-00028-02` | `TVD-00028` | iec62196T2COMBO | mode4DC | 500 V / 120 A / 120 kW | 2,00 |
| `TVD-00029-02` | `TVD-00029` | iec62196T2COMBO | mode4DC | 500 V / 120 A / 120 kW | 2,00 |
| `TVD-00030-02` | `TVD-00030` | iec62196T2COMBO | mode4DC | 500 V / 120 A / 120 kW | 2,00 |
| `LLE-00256-01` | `LLE-00256` | iec62196T2 | mode3AC3p | 400 V / 16 A / 22 kW | 1,99 |
| `PRT-00098-03` | `PRT-00098` | iec62196T2 | mode3AC3p | 400 V / 32 A / 43 kW | 1,94 |
| `PRT-00099-03` | `PRT-00099` | iec62196T2 | mode3AC3p | 400 V / 32 A / 43 kW | 1,94 |
| `VFR-00075-03` | `VFR-00075` | iec62196T2 | mode3AC3p | 400 V / 32 A / 43 kW | 1,94 |
| … | … | … | … | … | +133 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [CRÍTICO] Conector incompatível com o modo de carga
- **Regra:** tipos só-DC (`chademo`, `iec62196T1COMBO`, `iec62196T2COMBO`, `pantograph*`) em `mode1*`/`mode2*`/`mode3*`, ou tipos só-AC (`domestic*`, `cee*`, `iec60309x2*`, `iec62196T1`, `yazaki`, `iec62196T2`, `iec62196T3*`) em `mode4DC`/`ccs`.
- **Afetados:** 10 de 3499 linhas de conector (0,3%). Exemplos: `STB-00035-01`, `STB-00035`, `STB-00035-03`, `SSB-00009-01`, `SSB-00009`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato | P |
|---|---|---|---|---|---|
| `STB-00035-01` | `STB-00035` | chademo | mode3AC3p | cableMode3 | 50 kW |
| `STB-00035-03` | `STB-00035` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
| `SSB-00009-01` | `SSB-00009` | chademo | mode3AC3p | cableMode3 | 50 kW |
| `LSB-00655-01` | `LSB-00655` | chademo | mode3AC3p | cableMode3 | 50 kW |
| `ODV-00047-01` | `ODV-00047` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
| `AMD-00110-01` | `AMD-00110` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
| `CSC-00413-01` | `CSC-00413` | chademo | mode3AC3p | cableMode3 | 50 kW |
| `OVR-00032-01` | `OVR-00032` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
| `VNG-00199-03` | `VNG-00199` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
| `CTB-00057-01` | `CTB-00057` | iec62196T2 | mode4DC | cableMode3 | 22 kW |
- **Veredito:** impossível — a tomada não suporta o modo declarado.

### [CRÍTICO] Conector duplicado no mesmo ponto
- **Regra:** mesma chave `(site_id, point_id, connector_type)` repetida em mais de uma linha.
- **Afetados:** 1 de 3497 pontos (0,0%). Exemplos: `ABF-00061-01`, `ABF-00061`, `ABF-00061-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | linhas |
|---|---|---|---|---|
| `ABF-00061-01` | `ABF-00061` | iec62196T2COMBO | mode4DC | 3 |
- **Veredito:** impossível — chave duplicada; duas linhas para o mesmo conector.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 492 de 3499 linhas de conector (14,1%). Exemplos: `LSB-01124-01`, `LSB-01124`, `LSB-01124-02`, `CBR-00164-01`, `CBR-00164`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LSB-01124-01` | `LSB-01124` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 50 kW | 0,12 |
| `LSB-01124-02` | `LSB-01124` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 50 kW | 0,12 |
| `CBR-00164-01` | `CBR-00164` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `CBR-00164-02` | `CBR-00164` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `GDM-00078-01` | `GDM-00078` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `GDM-00078-02` | `GDM-00078` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `LOU-00025-01` | `LOU-00025` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `LOU-00025-02` | `LOU-00025` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `LSB-01122-01` | `LSB-01122` | iec62196T2COMBO | mode4DC | 950 V / 300 A / 60 kW | 0,21 |
| … | … | … | … | … | +483 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 34 de 1636 sites (2,1%). Exemplos: `TVD-00026`, `VFR-00064`, `VFR-00058`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `TVD-00026` | 4460-841 | Torres Vedras | Matosinhos |
| `VFR-00064` | 3700-000 | Santa Maria da Feira | São João da Madeira |
| `VFR-00058` | 3700-738 | Santa Maria da Feira | São João da Madeira |
| `VFR-00065` | 3700-000 | Santa Maria da Feira | São João da Madeira |
| `LRS-90025` | 2680-122 | Loures | Camarate |
| `FAR-90003` | 8900-201 | Faro | Vila Real de Santo António |
| `VCT-90005` | 3500-233 | Viana do Castelo | Viseu |
| `TNV-00004` | 4460-841 | Torres Novas | Matosinhos |
| `VFR-00034` | 4500-762 | Santa Maria da Feira | Espinho |
| … | … | … | +25 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [MÉDIO] `connector_format` sem convenção com o modo
- **Regra:** `socket` com `mode4DC`/`ccs`: tomada sem cabo num modo que exige cabo fixo. `cableMode3` em DC é a convenção de cabo fixo do feed e não é contada.
- **Afetados:** 2 de 3499 linhas de conector (0,1%). Exemplos: `VFX-00066-01`, `VFX-00066`, `VFX-00067-01`, `VFX-00067`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato |
|---|---|---|---|---|
| `VFX-00066-01` | `VFX-00066` | chademo | mode4DC | socket |
| `VFX-00067-01` | `VFX-00067` | chademo | mode4DC | socket |
- **Veredito:** suspeito — formato e modo não têm convenção documentada neste cruzamento.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 1636 de 1636 sites (100,0%). Exemplos: `VNC-90001`, `VNF-90007`, `CLD-90001`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `VNC-90001` | GLPP | Galp Power | Galp Power OPC |
| … | … | … | +1635 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 137 de 3499 linhas de conector (3,9%). Exemplos: `LRS-00236-01`, `LRS-00236`, `LRS-00236-02`, `LRS-00237-01`, `LRS-00237`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `LRS-00236-01` | `LRS-00236` | iec62196T2 |
| `LRS-00236-02` | `LRS-00236` | iec62196T2 |
| `LRS-00237-01` | `LRS-00237` | iec62196T2 |
| `LRS-00237-02` | `LRS-00237` | iec62196T2 |
| `LRS-00238-01` | `LRS-00238` | iec62196T2 |
| `LRS-00238-02` | `LRS-00238` | iec62196T2 |
| `MTJ-00128-01` | `MTJ-00128` | iec62196T2COMBO |
| `MTJ-00128-02` | `MTJ-00128` | iec62196T2COMBO |
| `MTJ-00129-01` | `MTJ-00129` | iec62196T2COMBO |
| … | … | +128 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPP)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

### [BAIXO] `postcode` fora do formato CP7
- **Regra:** `postcode` não vazio que não casa `NNNN-NNN`.
- **Afetados:** 3 de 1636 sites (0,2%). Exemplos: `OER-00064`, `LNH-00037`, `OVR-00054`.
- **Evidência:**

| site_external_id | postcode | cidade |
|---|---|---|
| `OER-00064` | 2740 | Oeiras |
| `LNH-00037` | 0 | Lourinhã |
| `OVR-00054` | 380-225 | Ovar |
- **Veredito:** suspeito — formato duvidoso; a CTT muda códigos e as grafias variam, por isso nunca CRÍTICO.

[↑ índice](#indice)

</details>

<a id="sec-sem-opc-no-nap-135-sites-284-pontos"></a>

<details>
<summary><b>Sem OPC no NAP (135 sites, 284 pontos)</b> · 5 BAIXO, 2 CRÍTICO, 2 MÉDIO, 1 ALTO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 126 de 284 linhas de conector (44,4%). Exemplos: `0001PL0002.01`, `0001PL0002`, `0001PL0002.02`, `0001PL0003.01`, `0001PL0003`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `0001PL0002.01` | `0001PL0002` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0002.02` | `0001PL0002` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0003.01` | `0001PL0003` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0003.02` | `0001PL0003` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0004.01` | `0001PL0004` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0004.02` | `0001PL0004` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0005.01` | `0001PL0005` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0005.02` | `0001PL0005` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `0001PL0006.01` | `0001PL0006` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| … | … | … | … | … | +117 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [CRÍTICO] Tensão ou corrente a zero
- **Regra:** `voltage <= 0` ou `max_current <= 0` com `max_power_w` positivo.
- **Afetados:** 8 de 284 linhas de conector (2,8%). Exemplos: `0281PR0002.01`, `0281PR0002`, `0281PR0002.02`, `0289PR0003.01`, `0289PR0003`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | V | I (A) | P |
|---|---|---|---|---|---|---|
| `0281PR0002.01` | `0281PR0002` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0281PR0002.02` | `0281PR0002` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0289PR0003.01` | `0289PR0003` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `0289PR0003.02` | `0289PR0003` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `1057PR0003.01` | `1057PR0003` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `1057PR0003.02` | `1057PR0003` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `1415PR0002.01` | `1415PR0002` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
| `1415PR0002.02` | `1415PR0002` | iec62196T2COMBO | mode4DC | 0 | 0 | 120 kW |
- **Veredito:** impossível — a tomada não debita potência com tensão e corrente a zero; é um marcador por preencher.

### [ALTO] Coordenadas fora de Portugal
- **Regra:** coordenadas fora das caixas do continente, Açores e Madeira.
- **Afetados:** 1 de 135 sites (0,7%). Exemplos: `0001PR0009`, `0001PL0002.01`, `0001PL0002`.
- **Evidência:**

| site_external_id | cidade | latitude | longitude | nuts1 |
|---|---|---|---|---|
| `0001PR0009` | Matosinhos | 50,41 | -24,64 | PT1 |
- **Veredito:** suspeito — coordenadas fora de Portugal; provável erro de geocodificação.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 46 de 284 linhas de conector (16,2%). Exemplos: `0461PR0003.01`, `0461PR0003`, `0461PR0003.02`, `1504PR0003.01`, `1504PR0003`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `0461PR0003.01` | `0461PR0003` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `0461PR0003.02` | `0461PR0003` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 120 kW | 0,34 |
| `1504PR0003.01` | `1504PR0003` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 90 kW | 0,36 |
| `1504PR0003.02` | `1504PR0003` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 90 kW | 0,36 |
| `1504PR0005.01` | `1504PR0005` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 90 kW | 0,36 |
| `1504PR0005.02` | `1504PR0005` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 90 kW | 0,36 |
| `6874PR0001.01` | `6874PR0001` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 90 kW | 0,36 |
| `6874PR0001.02` | `6874PR0001` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 90 kW | 0,36 |
| `0239PR0003.01` | `0239PR0003` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 120 kW | 0,60 |
| … | … | … | … | … | +37 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 23 de 135 sites (17,0%). Exemplos: `3466PL0001`, `6173PL0001`, `0278PL0001`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `3466PL0001` | 2815-894 | Sobreda | Almada |
| `6173PL0001` | 2610-001 | Alfragide | Amadora |
| `0278PL0001` | 2860-004 | Alhos Vedros | Moita |
| `0278PR0002` | 2860-004 | Alhos Vedros | Moita |
| `0289PL0001` | 2615-382 | Alverca | Vila Franca de Xira |
| `0289PR0002` | 2615-382 | Alverca | Vila Franca de Xira |
| `0289PR0003` | 2615-382 | Alverca | Vila Franca de Xira |
| `0842PL0001` | 9050-299 | Cancela | Funchal |
| `0842PR0002` | 9050-299 | Cancela | Funchal |
| … | … | … | +14 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-)) |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 284 de 284 linhas de conector (100,0%). Exemplos: `0001PL0002.01`, `0001PL0002`, `0001PL0002.02`, `0001PL0003.01`, `0001PL0003`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `0001PL0002.01` | `0001PL0002` | iec62196T2 |
| `0001PL0002.02` | `0001PL0002` | iec62196T2 |
| `0001PL0003.01` | `0001PL0003` | iec62196T2 |
| `0001PL0003.02` | `0001PL0003` | iec62196T2 |
| `0001PL0004.01` | `0001PL0004` | iec62196T2 |
| `0001PL0004.02` | `0001PL0004` | iec62196T2 |
| `0001PL0005.01` | `0001PL0005` | iec62196T2 |
| `0001PL0005.02` | `0001PL0005` | iec62196T2 |
| `0001PL0006.01` | `0001PL0006` | iec62196T2 |
| … | … | +275 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

### [BAIXO] `brands_accepted` vazio
- **Regra:** `brands_accepted` vazio ou nulo.
- **Afetados:** 284 de 284 linhas de conector (100,0%). Exemplos: `0001PL0002.01`, `0001PL0002`, `0001PL0002.02`, `0001PL0003.01`, `0001PL0003`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `0001PL0002.01` | `0001PL0002` | iec62196T2 |
| `0001PL0002.02` | `0001PL0002` | iec62196T2 |
| `0001PL0003.01` | `0001PL0003` | iec62196T2 |
| `0001PL0003.02` | `0001PL0003` | iec62196T2 |
| `0001PL0004.01` | `0001PL0004` | iec62196T2 |
| `0001PL0004.02` | `0001PL0004` | iec62196T2 |
| `0001PL0005.01` | `0001PL0005` | iec62196T2 |
| `0001PL0005.02` | `0001PL0005` | iec62196T2 |
| `0001PL0006.01` | `0001PL0006` | iec62196T2 |
| … | … | +275 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-)) |
- **Veredito:** metadado em falta — a lista é global CEME e não discrimina o operador.

### [BAIXO] Operador em falta no NAP
- **Regra:** `operator_id` e `operator_name` nulos no site e nos pontos.
- **Afetados:** 135 de 135 sites (100,0%). Exemplos: `0001PL0002`, `0001PL0003`, `0001PL0004`.
- **Evidência:**

| site_external_id | cidade |
|---|---|
| `0001PL0002` | Matosinhos |
| `0001PL0003` | Matosinhos |
| `0001PL0004` | Matosinhos |
| `0001PL0005` | Matosinhos |
| `0001PL0006` | Matosinhos |
| `0001PL0007` | Matosinhos |
| `0001PL0008` | Matosinhos |
| `0001PR0009` | Matosinhos |
| `0001PR0010` | Matosinhos |
| … | +126 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-)) |
- **Veredito:** metadado em falta — o site não é atribuível a um OPC no NAP.

### [BAIXO] `postcode` em falta
- **Regra:** `postcode` vazio ou nulo.
- **Afetados:** 6 de 135 sites (4,4%). Exemplos: `0446PR0003`, `3778PL0001`, `3778PR0002`.
- **Evidência:**

| site_external_id | cidade | postcode |
|---|---|---|
| `0446PR0003` | Loulé | — |
| `3778PL0001` | — | — |
| `3778PR0002` | — | — |
| `4873PL0001` | Montemor-O-Velho | — |
| `4873PR0002` | Montemor-O-Velho | — |
| `0001PL0014` | — | — |
- **Veredito:** suspeito — metadado em falta; não impede o carregamento.

### [BAIXO] `city` em falta
- **Regra:** `city` vazio ou nulo.
- **Afetados:** 4 de 135 sites (3,0%). Exemplos: `3778PL0001`, `3778PR0002`, `0001PL0014`.
- **Evidência:**

| site_external_id | postcode | cidade |
|---|---|---|
| `3778PL0001` | — | — |
| `3778PR0002` | — | — |
| `0001PL0014` | — | — |
| `3387PL0001` | 2580-351 | — |
- **Veredito:** suspeito — metadado em falta; não impede o carregamento.

[↑ índice](#indice)

</details>

<a id="opc-TRUE"></a>

<details>
<summary><b>TRUE — WOWPLUG (788 sites, 1577 pontos)</b> · 2 MÉDIO, 1 CRÍTICO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 48 de 1578 linhas de conector (3,0%). Exemplos: `CSC-00552-01`, `CSC-00552`, `CSC-00552-02`, `CSC-00557-01`, `CSC-00557`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `CSC-00552-01` | `CSC-00552` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `CSC-00552-02` | `CSC-00552` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `CSC-00557-01` | `CSC-00557` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `CSC-00557-02` | `CSC-00557` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `CSC-00567-01` | `CSC-00567` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `CSC-00567-02` | `CSC-00567` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSA-00012-01` | `LSA-00012` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSA-00012-02` | `LSA-00012` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-00967-01` | `LSB-00967` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| … | … | … | … | … | +39 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TRUE)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 25 de 788 sites (3,2%). Exemplos: `BRR-00021`, `BRR-00022`, `BRR-00030`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `BRR-00021` | 2835-493 | Barreiro | Moita |
| `BRR-00022` | 2835-337 | Barreiro | Moita |
| `BRR-00030` | 2835-516 | Barreiro | Moita |
| `BRR-00028` | 2835-314 | Barreiro | Moita |
| `BRR-00102` | 2835-490 | Barreiro | Moita |
| `BRR-00085` | 2835-319 | Barreiro | Moita |
| `BRR-00084` | 2835-446 | Barreiro | Moita |
| `BRR-00083` | 2835-412 | Barreiro | Moita |
| `BRR-00079` | 2835-345 | Barreiro | Moita |
| … | … | … | +16 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TRUE)) |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 10 de 1578 linhas de conector (0,6%). Exemplos: `OFR-00008-01`, `OFR-00008`, `OFR-00008-02`, `PCV-00006-01`, `PCV-00006`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `OFR-00008-01` | `OFR-00008` | iec62196T2COMBO | mode4DC | 1000 V / 428 A / 150 kW | 0,35 |
| `OFR-00008-02` | `OFR-00008` | iec62196T2COMBO | mode4DC | 1000 V / 428 A / 150 kW | 0,35 |
| `PCV-00006-01` | `PCV-00006` | iec62196T2COMBO | mode4DC | 1000 V / 428 A / 150 kW | 0,35 |
| `PCV-00006-02` | `PCV-00006` | iec62196T2COMBO | mode4DC | 1000 V / 428 A / 150 kW | 0,35 |
| `STC-00012-01` | `STC-00012` | iec62196T2COMBO | mode4DC | 1000 V / 428 A / 150 kW | 0,35 |
| `STC-00012-02` | `STC-00012` | iec62196T2COMBO | mode4DC | 1000 V / 428 A / 150 kW | 0,35 |
| `SRN-00003-01` | `SRN-00003` | iec62196T2COMBO | mode4DC | 950 V / 288 A / 150 kW | 0,55 |
| `SRN-00003-02` | `SRN-00003` | iec62196T2COMBO | mode4DC | 950 V / 288 A / 150 kW | 0,55 |
| `CSC-00339-01` | `CSC-00339` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 150 kW | 0,60 |
| `CSC-00339-02` | `CSC-00339` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 150 kW | 0,60 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 62 de 1578 linhas de conector (3,9%). Exemplos: `CSC-00573-01`, `CSC-00573`, `CSC-00573-02`, `LSB-01382-01`, `LSB-01382`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `CSC-00573-01` | `CSC-00573` | iec62196T2 |
| `CSC-00573-02` | `CSC-00573` | iec62196T2 |
| `LSB-01382-01` | `LSB-01382` | iec62196T2 |
| `LSB-01382-02` | `LSB-01382` | iec62196T2 |
| `LSB-01383-01` | `LSB-01383` | iec62196T2 |
| `LSB-01383-02` | `LSB-01383` | iec62196T2 |
| `LSB-01384-01` | `LSB-01384` | iec62196T2 |
| `LSB-01384-02` | `LSB-01384` | iec62196T2 |
| `LSB-01387-01` | `LSB-01387` | iec62196T2 |
| … | … | +53 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TRUE)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-HORZ"></a>

<details>
<summary><b>HORZ — Powerdot, S.A (806 sites, 2209 pontos)</b> · 2 MÉDIO, 2 BAIXO, 1 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 35 de 2209 linhas de conector (1,6%). Exemplos: `PMS-00003-01`, `PMS-00003`, `PMS-00003-02`, `ALM-00062-01`, `ALM-00062`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `PMS-00003-01` | `PMS-00003` | iec62196T2 | mode2AC1p | 230 V / 16 A / 7,40 kW | 2,01 |
| `PMS-00003-02` | `PMS-00003` | iec62196T2 | mode2AC1p | 230 V / 16 A / 7,40 kW | 2,01 |
| `ALM-00062-01` | `ALM-00062` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `ALM-00062-02` | `ALM-00062` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `AMD-00092-01` | `AMD-00092` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `BRG-00104-01` | `BRG-00104` | iec62196T2 | mode3AC3p | 230 V / 16 A / 11 kW | 1,73 |
| `BRG-00104-02` | `BRG-00104` | iec62196T2 | mode3AC3p | 230 V / 16 A / 11 kW | 1,73 |
| `BRG-00115-01` | `BRG-00115` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `BRG-00116-01` | `BRG-00116` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| … | … | … | … | … | +26 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 445 de 2209 linhas de conector (20,1%). Exemplos: `ASL-00037-01`, `ASL-00037`, `MTA-00025-01`, `MTA-00025`, `MTA-00025-03`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `ASL-00037-01` | `ASL-00037` | iec62196T2COMBO | mode4DC | 800250 V / 250 A / 200 kW | 0,00 |
| `MTA-00025-01` | `MTA-00025` | iec62196T2COMBO | mode4DC | 920 V / 400 A / 50 kW | 0,14 |
| `MTA-00025-03` | `MTA-00025` | iec62196T2COMBO | mode4DC | 920 V / 400 A / 50 kW | 0,14 |
| `OFR-00009-01` | `OFR-00009` | iec62196T2COMBO | mode4DC | 920 V / 400 A / 60 kW | 0,16 |
| `ORM-00043-01` | `ORM-00043` | iec62196T2COMBO | mode4DC | 920 V / 400 A / 60 kW | 0,16 |
| `ORM-00043-03` | `ORM-00043` | iec62196T2COMBO | mode4DC | 920 V / 400 A / 60 kW | 0,16 |
| `OFR-00009-04` | `OFR-00009` | iec62196T2COMBO | mode4DC | 800 V / 400 A / 60 kW | 0,19 |
| `VNG-00094-01` | `VNG-00094` | iec62196T2COMBO | mode4DC | 925 V / 250 A / 49 kW | 0,21 |
| `VNG-00094-03` | `VNG-00094` | iec62196T2COMBO | mode4DC | 925 V / 250 A / 49 kW | 0,21 |
| … | … | … | … | … | +436 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 29 de 806 sites (3,6%). Exemplos: `AGN-90001`, `VFX-90001`, `BTL-90003`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `AGN-90001` | 3300-013 | Arganil | Coimbra |
| `VFX-90001` | 1600-233 | Vila Franca de Xira | Lisboa |
| `BTL-90003` | 2495-032 | Batalha | Ourém |
| `AFE-90001` | 1600-233 | Alfândega da Fé | Lisboa |
| `MTJ-00011` | 2005-273 | Montijo | Santarém |
| `OER-00063` | 3840-401 | Oeiras | Vagos |
| `CBR-00073` | 3140-563 | Coimbra | Montemor-o-Velho |
| `TMC-90001` | 2580-234 | Torre de Moncorvo | Alenquer |
| `LRS-90032` | 2680-332 | Loures | Camarate |
| … | … | … | +20 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 126 de 2209 linhas de conector (5,7%). Exemplos: `MLD-00052-01`, `MLD-00052`, `MLD-00052-02`, `MLD-00052-03`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `MLD-00052-01` | `MLD-00052` | iec62196T2COMBO |
| `MLD-00052-02` | `MLD-00052` | iec62196T2COMBO |
| `MLD-00052-03` | `MLD-00052` | iec62196T2 |
| `MLD-00052-04` | `MLD-00052` | iec62196T2COMBO |
| `MLD-00052-05` | `MLD-00052` | iec62196T2COMBO |
| `ORM-00043-01` | `ORM-00043` | iec62196T2COMBO |
| `ORM-00043-02` | `ORM-00043` | iec62196T2 |
| `ORM-00043-03` | `ORM-00043` | iec62196T2COMBO |
| `MAI-00110-01` | `MAI-00110` | iec62196T2COMBO |
| … | … | +117 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HORZ)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

### [BAIXO] `auth_methods` vazio
- **Regra:** `auth_methods` vazio ou nulo.
- **Afetados:** 3 de 806 sites (0,4%). Exemplos: `NLS-00005`, `NLS-00006`, `NLS-00007`.
- **Evidência:**

| site_external_id | operator_id |
|---|---|
| `NLS-00005` | HORZ |
| `NLS-00006` | HORZ |
| `NLS-00007` | HORZ |
- **Veredito:** metadado em falta — pode afetar a elegibilidade de acesso.

[↑ índice](#indice)

</details>

<a id="opc-HEXA"></a>

<details>
<summary><b>HEXA — HEXAGONAL OCEAN, LDA (38 sites, 76 pontos)</b> · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 34 de 76 linhas de conector (44,7%). Exemplos: `CSC-00074-01`, `CSC-00074`, `CSC-00074-02`, `CSC-00075-01`, `CSC-00075`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `CSC-00074-01` | `CSC-00074` | iec62196T2 | mode2AC1p | 240 V / 32 A / 20 kW | 2,60 |
| `CSC-00074-02` | `CSC-00074` | iec62196T2 | mode2AC1p | 240 V / 32 A / 20 kW | 2,60 |
| `CSC-00075-01` | `CSC-00075` | iec62196T2 | mode2AC1p | 240 V / 32 A / 20 kW | 2,60 |
| `CSC-00075-02` | `CSC-00075` | iec62196T2 | mode2AC1p | 240 V / 32 A / 20 kW | 2,60 |
| `LSB-00820-01` | `LSB-00820` | iec62196T2 | mode3AC3p | 240 V / 16 A / 11 kW | 1,65 |
| `LSB-00820-02` | `LSB-00820` | iec62196T2 | mode3AC3p | 240 V / 16 A / 11 kW | 1,65 |
| `LSB-00821-01` | `LSB-00821` | iec62196T2 | mode3AC3p | 240 V / 16 A / 11 kW | 1,65 |
| `LSB-00821-02` | `LSB-00821` | iec62196T2 | mode3AC3p | 240 V / 16 A / 11 kW | 1,65 |
| `LSB-00822-01` | `LSB-00822` | iec62196T2 | mode3AC3p | 240 V / 16 A / 11 kW | 1,65 |
| … | … | … | … | … | +25 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HEXA)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 38 sites (2,6%). Exemplos: `GMR-00088`, `CSC-00074-01`, `CSC-00074`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `GMR-00088` | 4815-131 | Guimarães | Vizela |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 38 de 38 sites (100,0%). Exemplos: `CSC-00074`, `GMR-00066`, `GMR-00057`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `CSC-00074` | HEXA | HEXAGONAL OCEAN, LDA | Hexagonal Ocean |
| … | … | … | +37 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HEXA)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-EMEL"></a>

<details>
<summary><b>EMEL — EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. (94 sites, 206 pontos)</b> · 2 BAIXO, 1 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 32 de 206 linhas de conector (15,5%). Exemplos: `LSB-00938-01`, `LSB-00938`, `LSB-00938-02`, `LSB-01021-01`, `LSB-01021`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LSB-00938-01` | `LSB-00938` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-00938-02` | `LSB-00938` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-01021-01` | `LSB-01021` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-01021-02` | `LSB-01021` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-01022-01` | `LSB-01022` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-01022-02` | `LSB-01022` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-01023-01` | `LSB-01023` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-01023-02` | `LSB-01023` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `LSB-01032-01` | `LSB-01032` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| … | … | … | … | … | +23 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EMEL)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 94 de 94 sites (100,0%). Exemplos: `LSB-00360`, `LSB-00361`, `LSB-00104`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `LSB-00360` | EMEL | EMEL | EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. |
| … | … | … | +93 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EMEL)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 26 de 206 linhas de conector (12,6%). Exemplos: `LSB-01446-01`, `LSB-01446`, `LSB-01446-02`, `LSB-01452-01`, `LSB-01452`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `LSB-01446-01` | `LSB-01446` | iec62196T2 |
| `LSB-01446-02` | `LSB-01446` | iec62196T2 |
| `LSB-01452-01` | `LSB-01452` | iec62196T2 |
| `LSB-01452-02` | `LSB-01452` | iec62196T2 |
| `LSB-01453-01` | `LSB-01453` | iec62196T2 |
| `LSB-01453-02` | `LSB-01453` | iec62196T2 |
| `LSB-01495-01` | `LSB-01495` | iec62196T2 |
| `LSB-01495-02` | `LSB-01495` | iec62196T2 |
| `LSB-01496-01` | `LSB-01496` | iec62196T2 |
| … | … | +17 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EMEL)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-EDPC"></a>

<details>
<summary><b>EDPC — EDP Comercial (1693 sites, 3564 pontos)</b> · 3 MÉDIO, 1 CRÍTICO, 1 ALTO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 13 de 3564 linhas de conector (0,4%). Exemplos: `PT-EDP-EALM-00165-1`, `ALM-00165`, `PT-EDP-EALM-00165-2`, `PT-EDP-EALM-00180-1`, `ALM-00180`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `PT-EDP-EALM-00165-1` | `ALM-00165` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EALM-00165-2` | `ALM-00165` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EALM-00180-1` | `ALM-00180` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EALM-00180-2` | `ALM-00180` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EALM-00186-1` | `ALM-00186` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EALM-00186-2` | `ALM-00186` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EFIG-00074-1` | `FIG-00074` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EFIG-00074-2` | `FIG-00074` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `PT-EDP-EFIG-00075-1` | `FIG-00075` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| … | … | … | … | … | +4 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [ALTO] Conector sem tipo, modo ou formato
- **Regra:** `connector_type`, `charging_mode` ou `connector_format` nulos ou fora do enum do schema; `P`, `V` e `I` também nulos nestas linhas.
- **Afetados:** 12 de 3564 linhas de conector (0,3%). Exemplos: `SMG-00008-01`, `SMG-00008`, `SMG-00008-02`, `MOBI-BRG-00047-01`, `MOBI-BRG-00047`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato |
|---|---|---|---|---|
| `SMG-00008-01` | `SMG-00008` | — | — | — |
| `SMG-00008-02` | `SMG-00008` | — | — | — |
| `MOBI-BRG-00047-01` | `MOBI-BRG-00047` | — | — | — |
| `MOBI-BRG-00047-02` | `MOBI-BRG-00047` | — | — | — |
| `ETR-00019-01` | `ETR-00019` | — | — | — |
| `ETR-00019-02` | `ETR-00019` | — | — | — |
| `ETR-00020-01` | `ETR-00020` | — | — | — |
| `ETR-00020-02` | `ETR-00020` | — | — | — |
| `PT-EDP-EPLM-00059-1` | `PLM-00059` | — | — | — |
| … | … | … | … | +3 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |
- **Veredito:** suspeito — metadado omisso; impede validar física e compatibilidade.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 771 de 3564 linhas de conector (21,6%). Exemplos: `PT-EDP-EBRG-00143-1`, `BRG-00143`, `PT-EDP-EBRG-00143-2`, `ILH-00032-01`, `ILH-00032`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `PT-EDP-EBRG-00143-1` | `BRG-00143` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `PT-EDP-EBRG-00143-2` | `BRG-00143` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `ILH-00032-01` | `ILH-00032` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| `ILH-00032-02` | `ILH-00032` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| `LRA-00129-01` | `LRA-00129` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| `LRA-00129-02` | `LRA-00129` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| `PT-EDP-EABF-00115-1` | `ABF-00115` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| `PT-EDP-EABF-00115-2` | `ABF-00115` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| `PT-EDP-EABF-00178-1` | `ABF-00178` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| … | … | … | … | … | +762 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 37 de 1693 sites (2,2%). Exemplos: `MRA-90001`, `OHP-90002`, `PNC-90001`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `MRA-90001` | 1600-233 | Moura | Lisboa |
| `OHP-90002` | 6270-497 | Oliveira do Hospital | Seia |
| `PNC-90001` | 1600-233 | Penamacor | Lisboa |
| `TBR-00003` | 4850-054 | Terras de Bouro | Vieira do Minho |
| `ETR-00007` | 3800-524 | Estarreja | Aveiro |
| `ADL-90001` | 1600-233 | Alandroal | Lisboa |
| `STB-00051` | 2845-415 | Setúbal | Seixal |
| `FAR-00032` | 8700-207 | Faro | Olhão |
| `ARC-00004` | 3730-282 | Arouca | Vale de Cambra |
| … | … | … | +28 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [MÉDIO] Corrente de 600 A declarada
- **Regra:** `max_current = 600 A`, valor cru já observado como placeholder em conectores DC.
- **Afetados:** 36 de 3564 linhas de conector (1,0%). Exemplos: `PT-EDP-ELRS-00225-1`, `LRS-00225`, `PT-EDP-ELRS-00225-2`, `PT-EDP-ELRS-00226-1`, `LRS-00226`.
- **Evidência:**

| point_id | site_external_id | tomada | V | I (A) | P |
|---|---|---|---|---|---|
| `PT-EDP-ELRS-00225-1` | `LRS-00225` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-ELRS-00225-2` | `LRS-00225` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-ELRS-00226-1` | `LRS-00226` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-ELRS-00226-2` | `LRS-00226` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-EGDL-00066-1` | `GDL-00066` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-EGDL-00066-2` | `GDL-00066` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-EGDL-00068-1` | `GDL-00068` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-EGDL-00068-2` | `GDL-00068` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `PT-EDP-EGDL-00069-1` | `GDL-00069` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| … | … | … | … | … | +27 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |
- **Veredito:** suspeito — 600 A é a corrente máxima teórica do padrão, não a do equipamento instalado.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 111 de 3564 linhas de conector (3,1%). Exemplos: `PT-EDP-EGDL-00066-1`, `GDL-00066`, `PT-EDP-EGDL-00066-2`, `PT-EDP-EGDL-00068-1`, `GDL-00068`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `PT-EDP-EGDL-00066-1` | `GDL-00066` | iec62196T2COMBO |
| `PT-EDP-EGDL-00066-2` | `GDL-00066` | iec62196T2COMBO |
| `PT-EDP-EGDL-00068-1` | `GDL-00068` | iec62196T2COMBO |
| `PT-EDP-EGDL-00068-2` | `GDL-00068` | iec62196T2COMBO |
| `PT-EDP-EGDL-00069-1` | `GDL-00069` | iec62196T2COMBO |
| `PT-EDP-EGDL-00069-2` | `GDL-00069` | iec62196T2COMBO |
| `PT-EDP-EGDL-00070-1` | `GDL-00070` | iec62196T2COMBO |
| `PT-EDP-EGDL-00070-2` | `GDL-00070` | iec62196T2COMBO |
| `PT-EDP-EGDL-00071-1` | `GDL-00071` | iec62196T2COMBO |
| … | … | +102 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-EDPC)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-TSLA"></a>

<details>
<summary><b>TSLA — Tesla (9 sites, 192 pontos)</b> · 4 BAIXO, 2 CRÍTICO, 2 MÉDIO</summary>

### [CRÍTICO] Teto de potência da tomada AC excedido
- **Regra:** `max_power_w` acima do teto da família: domestic 7,4 kW; CEE/`iec60309x2*` 125 kW; `iec62196T1`/`yazaki` 20 kW; `iec62196T2` 50 kW; `iec62196T3*` 25 kW.
- **Afetados:** 8 de 200 linhas de conector (4,0%). Exemplos: `3aaeef54-74d5-45cd-8571-5cd73bb30c74`, `fff4f058-9075-4833-96f5-e021cb263344`, `3bab25ab-ac08-4895-9c94-82f2d8cc23a1`, `8d4b1f08-d4e6-4e17-a608-61e12e70431d`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | P | teto |
|---|---|---|---|---|---|
| `3aaeef54-74d5-45cd-8571-5cd73bb30c74` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
| `3bab25ab-ac08-4895-9c94-82f2d8cc23a1` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
| `8d4b1f08-d4e6-4e17-a608-61e12e70431d` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
| `0856060b-4ca9-4e4a-9b8a-8c034b597041` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
| `ff72e603-df69-4a2c-b776-9272d56fe079` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
| `9dcda0c5-682a-4ece-9846-c2b6eab81e31` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
| `5c93e69d-805b-449f-9366-8fd0a9b90600` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
| `242afec9-6629-4743-b765-382073448432` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | 150 kW | 50 kW |
- **Veredito:** impossível — a tomada AC não debita acima do teto da família; o valor é, quase sempre, a potência do posto.

### [CRÍTICO] Conector incompatível com o modo de carga
- **Regra:** tipos só-DC (`chademo`, `iec62196T1COMBO`, `iec62196T2COMBO`, `pantograph*`) em `mode1*`/`mode2*`/`mode3*`, ou tipos só-AC (`domestic*`, `cee*`, `iec60309x2*`, `iec62196T1`, `yazaki`, `iec62196T2`, `iec62196T3*`) em `mode4DC`/`ccs`.
- **Afetados:** 8 de 200 linhas de conector (4,0%). Exemplos: `3aaeef54-74d5-45cd-8571-5cd73bb30c74`, `fff4f058-9075-4833-96f5-e021cb263344`, `3bab25ab-ac08-4895-9c94-82f2d8cc23a1`, `8d4b1f08-d4e6-4e17-a608-61e12e70431d`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato | P |
|---|---|---|---|---|---|
| `3aaeef54-74d5-45cd-8571-5cd73bb30c74` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
| `3bab25ab-ac08-4895-9c94-82f2d8cc23a1` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
| `8d4b1f08-d4e6-4e17-a608-61e12e70431d` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
| `0856060b-4ca9-4e4a-9b8a-8c034b597041` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
| `ff72e603-df69-4a2c-b776-9272d56fe079` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
| `9dcda0c5-682a-4ece-9846-c2b6eab81e31` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
| `5c93e69d-805b-449f-9366-8fd0a9b90600` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
| `242afec9-6629-4743-b765-382073448432` | `fff4f058-9075-4833-96f5-e021cb263344` | iec62196T2 | mode4DC | cableMode3 | 150 kW |
- **Veredito:** impossível — a tomada não suporta o modo declarado.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 184 de 200 linhas de conector (92,0%). Exemplos: `38614388-c8e4-4c97-a76e-240b4e9cd850`, `0cf4786b-f469-4eab-a793-fdc5b01e45a5`, `503dfb31-c794-43fa-87ee-682e83720b29`, `84a24e53-57aa-42eb-9e56-4f295238492d`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `38614388-c8e4-4c97-a76e-240b4e9cd850` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `503dfb31-c794-43fa-87ee-682e83720b29` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `84a24e53-57aa-42eb-9e56-4f295238492d` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `bd1f901c-9204-4af1-9724-6227213e0bd0` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `cdb13be2-ad49-47d8-81ba-853cdf6dcec7` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `cf6c1538-e801-4364-8181-af8ba5882b9e` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `e38a0b9c-e865-418d-9ed9-17afe8544602` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `ed38e3a8-1ff3-4ebb-9cd7-dbdc50fc42ee` | `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | iec62196T2COMBO | mode4DC | 1000 V / 1000 A / 500 kW | 0,50 |
| `00711859-da1d-4a63-893b-6cc8fc274e86` | `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4` | iec62196T2COMBO | mode4DC | 470 V / 1000 A / 250 kW | 0,53 |
| … | … | … | … | … | +175 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 3 de 9 sites (33,3%). Exemplos: `d9df0db6-7829-4f68-be57-13dbb28dbae1`, `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4`, `381a4acf-82a3-4799-bd23-291aa7c319a6`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `d9df0db6-7829-4f68-be57-13dbb28dbae1` | 8135 | Almancil | Loulé |
| `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4` | 7580 | Alcacer do Sal | Alcácer do Sal |
| `381a4acf-82a3-4799-bd23-291aa7c319a6` | 2495 | Fátima | Ourém |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 200 de 200 linhas de conector (100,0%). Exemplos: `e7f7e126-f76e-4fba-af26-e450a019abed`, `d9df0db6-7829-4f68-be57-13dbb28dbae1`, `6fc9b1f4-4320-41fd-88ad-59ec13797817`, `7f549948-e3f1-453f-b052-f17ae41eb5f8`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `e7f7e126-f76e-4fba-af26-e450a019abed` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `6fc9b1f4-4320-41fd-88ad-59ec13797817` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `7f549948-e3f1-453f-b052-f17ae41eb5f8` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `b3b6effb-9d56-43a4-b558-537be7aaf69a` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `f453a59c-cf37-4dd6-8b69-2b9aecc65cc6` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `03f9f115-bff1-4586-b74c-1a6b6a8649c6` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `83777200-4a38-4a6f-9ef5-385e3dda24d3` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `9acd8ecc-4b18-4cb0-9bdb-e5dd4dc4bc6c` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `ba061d70-7850-46ef-96cf-74ec11ce3517` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| … | … | +191 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

### [BAIXO] `brands_accepted` vazio
- **Regra:** `brands_accepted` vazio ou nulo.
- **Afetados:** 200 de 200 linhas de conector (100,0%). Exemplos: `e7f7e126-f76e-4fba-af26-e450a019abed`, `d9df0db6-7829-4f68-be57-13dbb28dbae1`, `6fc9b1f4-4320-41fd-88ad-59ec13797817`, `7f549948-e3f1-453f-b052-f17ae41eb5f8`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `e7f7e126-f76e-4fba-af26-e450a019abed` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `6fc9b1f4-4320-41fd-88ad-59ec13797817` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `7f549948-e3f1-453f-b052-f17ae41eb5f8` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `b3b6effb-9d56-43a4-b558-537be7aaf69a` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `f453a59c-cf37-4dd6-8b69-2b9aecc65cc6` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `03f9f115-bff1-4586-b74c-1a6b6a8649c6` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `83777200-4a38-4a6f-9ef5-385e3dda24d3` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `9acd8ecc-4b18-4cb0-9bdb-e5dd4dc4bc6c` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| `ba061d70-7850-46ef-96cf-74ec11ce3517` | `d9df0db6-7829-4f68-be57-13dbb28dbae1` | iec62196T2COMBO |
| … | … | +191 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-TSLA)) |
- **Veredito:** metadado em falta — a lista é global CEME e não discrimina o operador.

### [BAIXO] `postcode` fora do formato CP7
- **Regra:** `postcode` não vazio que não casa `NNNN-NNN`.
- **Afetados:** 9 de 9 sites (100,0%). Exemplos: `d9df0db6-7829-4f68-be57-13dbb28dbae1`, `eddf8de0-ea2f-4d4a-90d4-f0e5639662a1`, `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4`.
- **Evidência:**

| site_external_id | postcode | cidade |
|---|---|---|
| `d9df0db6-7829-4f68-be57-13dbb28dbae1` | 8135 | Almancil |
| `eddf8de0-ea2f-4d4a-90d4-f0e5639662a1` | 3050 | Mealhada |
| `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4` | 7580 | Alcacer do Sal |
| `85086418-c731-4784-86cc-e0d004445db5` | 4870 | Ribeira de Pena |
| `381a4acf-82a3-4799-bd23-291aa7c319a6` | 2495 | Fátima |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | 6000 | Castelo Branco |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | 6300 | Guarda |
| `fe9fc57f-14eb-42a4-aa2e-14e270053cab` | 4450 | Matosinhos |
| `fff4f058-9075-4833-96f5-e021cb263344` | 7050 | Montemor-o-Novo |
- **Veredito:** suspeito — formato duvidoso; a CTT muda códigos e as grafias variam, por isso nunca CRÍTICO.

### [BAIXO] `auth_methods` vazio
- **Regra:** `auth_methods` vazio ou nulo.
- **Afetados:** 9 de 9 sites (100,0%). Exemplos: `d9df0db6-7829-4f68-be57-13dbb28dbae1`, `eddf8de0-ea2f-4d4a-90d4-f0e5639662a1`, `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4`.
- **Evidência:**

| site_external_id | operator_id |
|---|---|
| `d9df0db6-7829-4f68-be57-13dbb28dbae1` | TSLA |
| `eddf8de0-ea2f-4d4a-90d4-f0e5639662a1` | TSLA |
| `b798e614-a4b7-45ba-9a5f-8b1dfbc009b4` | TSLA |
| `85086418-c731-4784-86cc-e0d004445db5` | TSLA |
| `381a4acf-82a3-4799-bd23-291aa7c319a6` | TSLA |
| `24a78962-ea22-4aa2-ad71-7413f8a68166` | TSLA |
| `0cf4786b-f469-4eab-a793-fdc5b01e45a5` | TSLA |
| `fe9fc57f-14eb-42a4-aa2e-14e270053cab` | TSLA |
| `fff4f058-9075-4833-96f5-e021cb263344` | TSLA |
- **Veredito:** metadado em falta — pode afetar a elegibilidade de acesso.

[↑ índice](#indice)

</details>

<a id="opc-MOON"></a>

<details>
<summary><b>MOON — MOON (26 sites, 48 pontos)</b> · 1 CRÍTICO, 1 MÉDIO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 8 de 51 linhas de conector (15,7%). Exemplos: `AZB-00016-26510829`, `AZB-00016`, `AZB-00021-27398580`, `AZB-00021`, `AMT-00007-1`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `AZB-00016-26510829` | `AZB-00016` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22,08 kW | 1,73 |
| `AZB-00021-27398580` | `AZB-00021` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22,08 kW | 1,73 |
| `AMT-00007-1` | `AMT-00007` | iec62196T2COMBO | mode4DC | 400 V / 32 A / 22 kW | 1,72 |
| `MOBI-CTB-00004-01` | `MOBI-CTB-00004` | iec62196T2COMBO | mode4DC | 400 V / 40 A / 24 kW | 1,50 |
| `MOBI-PRT-00089-01` | `MOBI-PRT-00089` | iec62196T2COMBO | mode4DC | 400 V / 125 A / 75 kW | 1,50 |
| `MOBI-PRT-00089-02` | `MOBI-PRT-00089` | chademo | mode4DC | 400 V / 125 A / 75 kW | 1,50 |
| `PRT-00160-01` | `PRT-00160` | iec62196T2COMBO | mode4DC | 500 V / 250 A / 180 kW | 1,44 |
| `STC-00007-1` | `STC-00007` | iec62196T2COMBO | mode4DC | 500 V / 32 A / 22 kW | 1,38 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 9 de 51 linhas de conector (17,6%). Exemplos: `LSB-00704-01`, `LSB-00704`, `LRS-00152-02`, `LRS-00152`, `LRA-00047-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LSB-00704-01` | `LSB-00704` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 75 kW | 0,15 |
| `LRS-00152-02` | `LRS-00152` | iec62196T2 | mode3AC3p | 400 V / 64 A / 22 kW | 0,50 |
| `LRA-00047-01` | `LRA-00047` | iec62196T2COMBO | mode4DC | 800 V / 250 A / 100 kW | 0,50 |
| `LRA-00047-02` | `LRA-00047` | iec62196T2COMBO | mode4DC | 800 V / 250 A / 100 kW | 0,50 |
| `PNF-00017-03` | `PNF-00017` | iec62196T2 | mode3AC3p | 400 V / 63 A / 22 kW | 0,50 |
| `LSB-00703-01` | `LSB-00703` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 180 kW | 0,51 |
| `PNF-00017-02` | `PNF-00017` | chademo | mode4DC | 500 V / 250 A / 75 kW | 0,60 |
| `LSB-00704-01` | `LSB-00704` | chademo | mode4DC | 500 V / 200 A / 63 kW | 0,63 |
| `SEI-00010-01` | `SEI-00010` | iec62196T2 | mode3AC3p | 400 V / 64 A / 30 kW | 0,68 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-MLTR"></a>

<details>
<summary><b>MLTR — Galp | Mobiletric (108 sites, 222 pontos)</b> · 2 MÉDIO, 1 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 5 de 222 linhas de conector (2,3%). Exemplos: `CSC-00086-01`, `CSC-00086`, `TVD-00017-01`, `TVD-00017`, `TVD-00018-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `CSC-00086-01` | `CSC-00086` | iec62196T2 | mode2AC1p | 240 V / 16 A / 11 kW | 2,87 |
| `TVD-00017-01` | `TVD-00017` | iec62196T2 | mode2AC1p | 240 V / 32 A / 22 kW | 2,87 |
| `TVD-00018-01` | `TVD-00018` | iec62196T2 | mode2AC1p | 240 V / 32 A / 22 kW | 2,87 |
| `LSB-00296-02` | `LSB-00296` | iec62196T2 | mode3AC3p | 400 V / 16 A / 22 kW | 1,99 |
| `OER-00088-01` | `OER-00088` | iec62196T2COMBO | mode4DC | 500 V / 200 A / 180 kW | 1,80 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 19 de 222 linhas de conector (8,6%). Exemplos: `OER-00088-02`, `OER-00088`, `OER-00099-01`, `OER-00099`, `OER-00099-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `OER-00088-02` | `OER-00088` | chademo | mode4DC | 920 V / 200 A / 50 kW | 0,27 |
| `OER-00099-01` | `OER-00099` | iec62196T2COMBO | mode4DC | 950 V / 195 A / 60 kW | 0,32 |
| `OER-00099-02` | `OER-00099` | iec62196T2COMBO | mode4DC | 950 V / 195 A / 60 kW | 0,32 |
| `MTA-00004-01` | `MTA-00004` | iec62196T2COMBO | mode4DC | 950 V / 195 A / 90 kW | 0,49 |
| `MTA-00004-02` | `MTA-00004` | iec62196T2COMBO | mode4DC | 950 V / 195 A / 90 kW | 0,49 |
| `MTA-00005-02` | `MTA-00005` | iec62196T2COMBO | mode4DC | 950 V / 195 A / 90 kW | 0,49 |
| `OER-00037-02` | `OER-00037` | iec62196T2COMBO | mode4DC | 920 V / 350 A / 160 kW | 0,50 |
| `OER-00038-02` | `OER-00038` | iec62196T2COMBO | mode4DC | 920 V / 350 A / 160 kW | 0,50 |
| `OER-00057-02` | `OER-00057` | iec62196T2COMBO | mode4DC | 920 V / 350 A / 160 kW | 0,50 |
| … | … | … | … | … | +10 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MLTR)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 2 de 108 sites (1,9%). Exemplos: `MFR-00012`, `MFR-00011`, `PRT-00001-01`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `MFR-00012` | 4460-841 | Mafra | Matosinhos |
| `MFR-00011` | 4460-841 | Mafra | Matosinhos |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-CEPS"></a>

<details>
<summary><b>CEPS — Moeve (38 sites, 77 pontos)</b> · 2 MÉDIO, 1 CRÍTICO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 4 de 77 linhas de conector (5,2%). Exemplos: `MTJ-00139-01`, `MTJ-00139`, `MTJ-00139-02`, `VLG-00063-01`, `VLG-00063`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `MTJ-00139-01` | `MTJ-00139` | iec62196T2COMBO | mode4DC | 400 V / 375 A / 300 kW | 2,00 |
| `MTJ-00139-02` | `MTJ-00139` | iec62196T2COMBO | mode4DC | 400 V / 375 A / 300 kW | 2,00 |
| `VLG-00063-01` | `VLG-00063` | iec62196T2COMBO | mode4DC | 400 V / 375 A / 300 kW | 2,00 |
| `VLG-00063-02` | `VLG-00063` | iec62196T2COMBO | mode4DC | 400 V / 375 A / 300 kW | 2,00 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 57 de 77 linhas de conector (74,0%). Exemplos: `VCT-00079-01`, `VCT-00079`, `VCT-00079-02`, `ABT-00017-01`, `ABT-00017`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `VCT-00079-01` | `VCT-00079` | iec62196T2COMBO | mode4DC | 300000 V / 500 A / 300 kW | 0,00 |
| `VCT-00079-02` | `VCT-00079` | iec62196T2COMBO | mode4DC | 300000 V / 500 A / 300 kW | 0,00 |
| `ABT-00017-01` | `ABT-00017` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `ABT-00017-02` | `ABT-00017` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `ABT-00018-01` | `ABT-00018` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `ABT-00018-02` | `ABT-00018` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `FND-00013-01` | `FND-00013` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `FND-00013-02` | `FND-00013` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `FND-00014-01` | `FND-00014` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| … | … | … | … | … | +48 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CEPS)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 3 de 38 sites (7,9%). Exemplos: `FAR-00063`, `LSB-01077`, `SPS-00010`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `FAR-00063` | 8400-450 | Faro | Lagoa, Faro |
| `LSB-01077` | 2685-252 | Lisboa | Loures |
| `SPS-00010` | 4510-429 | São Pedro do Sul | Gondomar |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 20 de 77 linhas de conector (26,0%). Exemplos: `ADV-00019-01`, `ADV-00019`, `ADV-00019-02`, `ADV-00019-03`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `ADV-00019-01` | `ADV-00019` | iec62196T2COMBO |
| `ADV-00019-02` | `ADV-00019` | iec62196T2COMBO |
| `ADV-00019-03` | `ADV-00019` | iec62196T2COMBO |
| `ADV-00019-04` | `ADV-00019` | iec62196T2COMBO |
| `ADV-00019-05` | `ADV-00019` | iec62196T2COMBO |
| `ADV-00019-06` | `ADV-00019` | iec62196T2COMBO |
| `ADV-00020-01` | `ADV-00020` | iec62196T2COMBO |
| `ADV-00020-02` | `ADV-00020` | iec62196T2COMBO |
| `ADV-00020-03` | `ADV-00020` | iec62196T2COMBO |
| … | … | +11 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CEPS)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-ACCI"></a>

<details>
<summary><b>ACCI — ACCIONA (16 sites, 29 pontos)</b> · 3 BAIXO, 1 CRÍTICO, 1 MÉDIO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 3 de 29 linhas de conector (10,3%). Exemplos: `57`, `VLG-00064`, `58`, `CBR-00175`, `59`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `57` | `VLG-00064` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `58` | `CBR-00175` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `59` | `CBR-00176` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 10 de 29 linhas de conector (34,5%). Exemplos: `40`, `VRL-00064`, `41`, `19`, `PRT-00361`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `40` | `VRL-00064` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 200 kW | 0,50 |
| `41` | `VRL-00064` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 200 kW | 0,50 |
| `19` | `PRT-00361` | iec62196T2COMBO | mode4DC | 920 V / 375 A / 175 kW | 0,51 |
| `20` | `LSB-01319` | iec62196T2COMBO | mode4DC | 920 V / 375 A / 175 kW | 0,51 |
| `21` | `VRL-00062` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 200 kW | 0,67 |
| `22` | `VRL-00062` | iec62196T2COMBO | mode4DC | 1000 V / 300 A / 200 kW | 0,67 |
| `27` | `VRL-00063` | iec62196T2COMBO | mode4DC | 1000 V / 215 A / 150 kW | 0,70 |
| `28` | `VRL-00063` | iec62196T2COMBO | mode4DC | 1000 V / 215 A / 150 kW | 0,70 |
| `29` | `VRL-00061` | iec62196T2COMBO | mode4DC | 1000 V / 215 A / 150 kW | 0,70 |
| `30` | `VRL-00061` | iec62196T2COMBO | mode4DC | 1000 V / 215 A / 150 kW | 0,70 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 16 de 29 linhas de conector (55,2%). Exemplos: `48`, `CRS-00005`, `49`, `46`, `SJP-00004`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `48` | `CRS-00005` | iec62196T2 |
| `49` | `CRS-00005` | iec62196T2 |
| `46` | `SJP-00004` | iec62196T2 |
| `44` | `SJP-00005` | iec62196T2 |
| `45` | `SJP-00005` | iec62196T2 |
| `42` | `CRS-00006` | iec62196T2 |
| `43` | `CRS-00006` | iec62196T2 |
| `52` | `TBU-00011` | iec62196T2 |
| `53` | `TBU-00011` | iec62196T2 |
| … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ACCI)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 16 de 16 sites (100,0%). Exemplos: `GRD-00044`, `PRT-00361`, `LSB-01319`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `GRD-00044` | ACCI | ACCIONA | Acciona Recarga Portugal |
| … | … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ACCI)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `postcode` fora do formato CP7
- **Regra:** `postcode` não vazio que não casa `NNNN-NNN`.
- **Afetados:** 2 de 16 sites (12,5%). Exemplos: `CRS-00005`, `CRS-00006`, `10`.
- **Evidência:**

| site_external_id | postcode | cidade |
|---|---|---|
| `CRS-00005` | 3430 | Carregal do Sal |
| `CRS-00006` | 3430 | Carregal do Sal |
- **Veredito:** suspeito — formato duvidoso; a CTT muda códigos e as grafias variam, por isso nunca CRÍTICO.

[↑ índice](#indice)

</details>

<a id="opc-NRGS"></a>

<details>
<summary><b>NRGS — Original Sunenergy, Lda (7 sites, 16 pontos)</b> · 2 MÉDIO, 1 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 3 de 16 linhas de conector (18,8%). Exemplos: `MDB-00004-03`, `MDB-00004`, `MDB-00004-04`, `GRD-00021-02`, `GRD-00021`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `MDB-00004-03` | `MDB-00004` | iec60309x2single16 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `MDB-00004-04` | `MDB-00004` | iec60309x2single16 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `GRD-00021-02` | `GRD-00021` | chademo | mode4DC | 500 V / 150 A / 100 kW | 1,33 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 1 de 16 linhas de conector (6,2%). Exemplos: `PLM-00025-02`, `PLM-00025`, `PLM-00025-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `PLM-00025-02` | `PLM-00025` | chademo | mode4DC | 920 V / 200 A / 120 kW | 0,65 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 7 sites (14,3%). Exemplos: `VRL-00016`, `PLM-00025-01`, `PLM-00025`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `VRL-00016` | 2965-557 | Vila Real | Palmela |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-ECOI"></a>

<details>
<summary><b>ECOI — Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda (62 sites, 155 pontos)</b> · 2 MÉDIO, 2 BAIXO, 1 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 155 linhas de conector (1,3%). Exemplos: `ORM-00046-01`, `ORM-00046`, `ORM-00046-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `ORM-00046-01` | `ORM-00046` | iec62196T2COMBO | mode4DC | 400 V / 193 A / 120 kW | 1,55 |
| `ORM-00046-02` | `ORM-00046` | iec62196T2COMBO | mode4DC | 400 V / 193 A / 120 kW | 1,55 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 25 de 155 linhas de conector (16,1%). Exemplos: `ACN-00013-01`, `ACN-00013`, `ACN-00013-03`, `MGR-00025-01`, `MGR-00025`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `ACN-00013-01` | `ACN-00013` | iec62196T2COMBO | mode4DC | 920 V / 250 A / 60 kW | 0,26 |
| `ACN-00013-03` | `ACN-00013` | iec62196T2COMBO | mode4DC | 920 V / 250 A / 60 kW | 0,26 |
| `MGR-00025-01` | `MGR-00025` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 100 kW | 0,40 |
| `MGR-00025-02` | `MGR-00025` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 100 kW | 0,40 |
| `RMZ-00003-01` | `RMZ-00003` | iec62196T2COMBO | mode4DC | 920 V / 150 A / 60 kW | 0,43 |
| `RMZ-00003-02` | `RMZ-00003` | iec62196T2COMBO | mode4DC | 920 V / 150 A / 60 kW | 0,43 |
| `CLD-00025-01` | `CLD-00025` | iec62196T2COMBO | mode4DC | 920 V / 125 A / 60 kW | 0,52 |
| `CLD-00025-02` | `CLD-00025` | iec62196T2COMBO | mode4DC | 920 V / 125 A / 60 kW | 0,52 |
| `STB-00059-01` | `STB-00059` | iec62196T2COMBO | mode4DC | 920 V / 125 A / 60 kW | 0,52 |
| … | … | … | … | … | +16 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ECOI)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 2 de 62 sites (3,2%). Exemplos: `BRG-00090`, `BRG-00093`, `RMZ-00003-01`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `BRG-00090` | 4820-121 | Braga | Fafe |
| `BRG-00093` | 4820-121 | Braga | Fafe |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 62 de 62 sites (100,0%). Exemplos: `RMZ-00003`, `RMZ-00004`, `MTS-00045`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `RMZ-00003` | ECOI | ECOINSIDE | Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda |
| … | … | … | +61 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ECOI)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 14 de 155 linhas de conector (9,0%). Exemplos: `ACN-00016-01`, `ACN-00016`, `ACN-00016-02`, `ACN-00017-01`, `ACN-00017`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `ACN-00016-01` | `ACN-00016` | iec62196T2 |
| `ACN-00016-02` | `ACN-00016` | iec62196T2 |
| `ACN-00017-01` | `ACN-00017` | iec62196T2 |
| `ACN-00017-02` | `ACN-00017` | iec62196T2 |
| `ACN-00018-01` | `ACN-00018` | iec62196T2 |
| `ACN-00018-02` | `ACN-00018` | iec62196T2 |
| `ORM-00046-01` | `ORM-00046` | iec62196T2COMBO |
| `ORM-00046-02` | `ORM-00046` | iec62196T2COMBO |
| `ORM-00047-01` | `ORM-00047` | iec62196T2 |
| … | … | +5 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ECOI)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-GLPG"></a>

<details>
<summary><b>GLPG — Galpgeste (116 sites, 298 pontos)</b> · 2 MÉDIO, 1 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 298 linhas de conector (0,7%). Exemplos: `VCT-00029-01`, `VCT-00029`, `VCT-00030-01`, `VCT-00030`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `VCT-00029-01` | `VCT-00029` | iec62196T2COMBO | mode4DC | 500 V / 120 A / 120 kW | 2,00 |
| `VCT-00030-01` | `VCT-00030` | iec62196T2COMBO | mode4DC | 500 V / 120 A / 120 kW | 2,00 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 69 de 298 linhas de conector (23,2%). Exemplos: `MTS-00092-01`, `MTS-00092`, `MAI-00034-01`, `MAI-00034`, `MAI-00034-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `MTS-00092-01` | `MTS-00092` | iec62196T2COMBO | mode4DC | 950 V / 250 A / 90 kW | 0,38 |
| `MAI-00034-01` | `MAI-00034` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| `MAI-00034-02` | `MAI-00034` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| `MTS-00047-01` | `MTS-00047` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| `MTS-00047-02` | `MTS-00047` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| `MTS-00048-01` | `MTS-00048` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| `MTS-00048-02` | `MTS-00048` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| `MTS-00092-02` | `MTS-00092` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| `MTS-00093-02` | `MTS-00093` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 90 kW | 0,47 |
| … | … | … | … | … | +60 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GLPG)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 4 de 116 sites (3,4%). Exemplos: `MAI-00036`, `SNT-00046`, `LRA-00016`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `MAI-00036` | 4445-000 | Maia | Valongo |
| `SNT-00046` | 4250-152 | Sintra | Porto |
| `LRA-00016` | 4250-152 | Leiria | Porto |
| `TRF-00012` | 4910-430 | Trofa | Caminha |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-GOLD"></a>

<details>
<summary><b>GOLD — Gold Energy (11 sites, 20 pontos)</b> · 2 BAIXO, 1 CRÍTICO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 20 linhas de conector (10,0%). Exemplos: `01a22cfe-3f3b-711c-ba7a-b431198ec860`, `VRL-00073`, `01a22cfe-3f6b-7318-a434-dfd21dfa70b2`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `01a22cfe-3f3b-711c-ba7a-b431198ec860` | `VRL-00073` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
| `01a22cfe-3f6b-7318-a434-dfd21dfa70b2` | `VRL-00073` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 11 de 11 sites (100,0%). Exemplos: `VRL-00014`, `BCL-00023`, `VRL-00050`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `VRL-00014` | GOLD | Gold Energy | Goldenergy |
| … | … | … | +10 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GOLD)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 4 de 20 linhas de conector (20,0%). Exemplos: `01a22cc4-24f9-705d-815e-107315549c06`, `VRL-00072`, `01a22cc4-253d-72e4-b121-d9e7d38a6a0b`, `01a22cfe-3f3b-711c-ba7a-b431198ec860`, `VRL-00073`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `01a22cc4-24f9-705d-815e-107315549c06` | `VRL-00072` | iec62196T2COMBO |
| `01a22cc4-253d-72e4-b121-d9e7d38a6a0b` | `VRL-00072` | iec62196T2COMBO |
| `01a22cfe-3f3b-711c-ba7a-b431198ec860` | `VRL-00073` | iec62196T2 |
| `01a22cfe-3f6b-7318-a434-dfd21dfa70b2` | `VRL-00073` | iec62196T2 |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-FCTO"></a>

<details>
<summary><b>FCTO — Iberdrola | BP Pulse (339 sites, 795 pontos)</b> · 4 MÉDIO, 2 CRÍTICO, 2 BAIXO</summary>

### [CRÍTICO] Teto de potência da tomada AC excedido
- **Regra:** `max_power_w` acima do teto da família: domestic 7,4 kW; CEE/`iec60309x2*` 125 kW; `iec62196T1`/`yazaki` 20 kW; `iec62196T2` 50 kW; `iec62196T3*` 25 kW.
- **Afetados:** 1 de 795 linhas de conector (0,1%). Exemplos: `752`, `VFX-00152`, `751`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | P | teto |
|---|---|---|---|---|---|
| `752` | `VFX-00152` | domesticG | mode4DC | 1000 kW | 7,40 kW |
- **Veredito:** impossível — a tomada AC não debita acima do teto da família; o valor é, quase sempre, a potência do posto.

### [CRÍTICO] Conector incompatível com o modo de carga
- **Regra:** tipos só-DC (`chademo`, `iec62196T1COMBO`, `iec62196T2COMBO`, `pantograph*`) em `mode1*`/`mode2*`/`mode3*`, ou tipos só-AC (`domestic*`, `cee*`, `iec60309x2*`, `iec62196T1`, `yazaki`, `iec62196T2`, `iec62196T3*`) em `mode4DC`/`ccs`.
- **Afetados:** 1 de 795 linhas de conector (0,1%). Exemplos: `752`, `VFX-00152`, `751`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | formato | P |
|---|---|---|---|---|---|
| `752` | `VFX-00152` | domesticG | mode4DC | cableMode3 | 1000 kW |
- **Veredito:** impossível — a tomada não suporta o modo declarado.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 414 de 795 linhas de conector (52,1%). Exemplos: `445`, `STS-00026`, `447`, `101`, `ACB-00033`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `445` | `STS-00026` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 130 kW | 0,26 |
| `447` | `STS-00026` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 130 kW | 0,26 |
| `101` | `ACB-00033` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `102` | `ACB-00034` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `104` | `ACB-00034` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `105` | `ACB-00046` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `107` | `ACB-00046` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `108` | `ACB-00047` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `110` | `ACB-00047` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| … | … | … | … | … | +405 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] Corrente de 600 A declarada
- **Regra:** `max_current = 600 A`, valor cru já observado como placeholder em conectores DC.
- **Afetados:** 26 de 795 linhas de conector (3,3%). Exemplos: `465`, `SXL-00076`, `466`, `467`, `SXL-00077`.
- **Evidência:**

| point_id | site_external_id | tomada | V | I (A) | P |
|---|---|---|---|---|---|
| `465` | `SXL-00076` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `466` | `SXL-00076` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `467` | `SXL-00077` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `468` | `SXL-00077` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `751` | `VFX-00152` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `754` | `VFX-00153` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `755` | `VFX-00154` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `756` | `VFX-00154` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| `757` | `VFX-00155` | iec62196T2COMBO | 1000 | 600 | 600 kW |
| … | … | … | … | … | +17 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |
- **Veredito:** suspeito — 600 A é a corrente máxima teórica do padrão, não a do equipamento instalado.

### [MÉDIO] Teto de potência da tomada DC excedido
- **Regra:** `chademo` 400 kW; `iec62196T1COMBO`/`iec62196T2COMBO`/`tesla*` 500 kW; `pantograph*` 1500 kW.
- **Afetados:** 26 de 795 linhas de conector (3,3%). Exemplos: `465`, `SXL-00076`, `466`, `467`, `SXL-00077`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | P | teto |
|---|---|---|---|---|---|
| `465` | `SXL-00076` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `466` | `SXL-00076` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `467` | `SXL-00077` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `468` | `SXL-00077` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `751` | `VFX-00152` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `754` | `VFX-00153` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `755` | `VFX-00154` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `756` | `VFX-00154` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| `757` | `VFX-00155` | iec62196T2COMBO | mode4DC | 600 kW | 500 kW |
| … | … | … | … | … | +17 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |
- **Veredito:** suspeito — acima do que a tomada DC debita em Portugal; pode ser a potência do posto ou um erro de introdução.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 3 de 339 sites (0,9%). Exemplos: `LRA-00127`, `BRR-00150`, `BRR-00151`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `LRA-00127` | 2495-183 | Leiria | Ourém |
| `BRR-00150` | 2835-315 | Barreiro | Moita |
| `BRR-00151` | 2835-315 | Barreiro | Moita |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 339 de 339 sites (100,0%). Exemplos: `GDL-00017`, `LRA-00117`, `BJA-00031`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `GDL-00017` | FCTO | Iberdrola \| BP Pulse | Iberdrola \| bp pulse |
| … | … | … | +338 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 137 de 795 linhas de conector (17,2%). Exemplos: `629`, `CTB-00081`, `630`, `673`, `STB-00124`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `629` | `CTB-00081` | iec62196T2COMBO |
| `630` | `CTB-00081` | iec62196T2COMBO |
| `673` | `STB-00124` | iec62196T2COMBO |
| `674` | `STB-00124` | iec62196T2COMBO |
| `675` | `STB-00125` | iec62196T2COMBO |
| `676` | `STB-00125` | iec62196T2COMBO |
| `677` | `STB-00126` | iec62196T2COMBO |
| `678` | `STB-00126` | iec62196T2COMBO |
| `679` | `MTJ-00136` | iec62196T2COMBO |
| … | … | +128 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-FCTO)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-KLCS"></a>

<details>
<summary><b>KLCS — KLC (88 sites, 109 pontos)</b> · 2 MÉDIO, 1 CRÍTICO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 1 de 109 linhas de conector (0,9%). Exemplos: `331`, `LSB-01565`, `KLS-LSB-01565`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `331` | `LSB-01565` | iec62196T2 | mode3AC3p | 230 V / 11 A / 7,40 kW | 1,69 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 1 de 109 linhas de conector (0,9%). Exemplos: `CLB-00010-01`, `CLB-00010`, `KLS-CLB-00010`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `CLB-00010-01` | `CLB-00010` | iec62196T2 | mode3AC3p | 400 V / 32 A / 7,40 kW | 0,33 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 88 sites (1,1%). Exemplos: `FAR-00100`, `OER-00150-1`, `OER-00150`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `FAR-00100` | 8950-191 | Faro | Castro Marim |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 11 de 109 linhas de conector (10,1%). Exemplos: `SRP-00009-01`, `SRP-00009`, `SRP-00010-01`, `SRP-00010`, `FAR-00100-01`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `SRP-00009-01` | `SRP-00009` | iec62196T2 |
| `SRP-00010-01` | `SRP-00010` | iec62196T2 |
| `FAR-00100-01` | `FAR-00100` | iec62196T2 |
| `LOU-00022-01` | `LOU-00022` | iec62196T2 |
| `LOU-00023-01` | `LOU-00023` | iec62196T2 |
| `LOU-00024-01` | `LOU-00024` | iec62196T2 |
| `LSB-01442-01` | `LSB-01442` | iec62196T2 |
| `CPV-00007-01` | `CPV-00007` | iec62196T2 |
| `MTL-00005-01` | `MTL-00005` | iec62196T2 |
| … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-KLCS)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-EVIO"></a>

<details>
<summary><b>EVIO — EVIO - Electrical Mobility (20 sites, 31 pontos)</b> · 1 CRÍTICO, 1 MÉDIO, 1 BAIXO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 1 de 31 linhas de conector (3,2%). Exemplos: `TNV-00029-01`, `TNV-00029`, `EVI-TNV-00029`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `TNV-00029-01` | `TNV-00029` | iec62196T2 | mode3AC3p | 230 V / 32 A / 22 kW | 1,73 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 7 de 31 linhas de conector (22,6%). Exemplos: `ETZ-00029-01`, `ETZ-00029`, `ETZ-00029-02`, `ETZ-00030-01`, `ETZ-00030`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `ETZ-00029-01` | `ETZ-00029` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `ETZ-00029-02` | `ETZ-00029` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `ETZ-00030-01` | `ETZ-00030` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `ETZ-00030-02` | `ETZ-00030` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `TNV-00027-02` | `TNV-00027` | iec62196T2COMBO | mode4DC | 800 V / 150 A / 60 kW | 0,50 |
| `PRT-00364-1` | `PRT-00364` | iec62196T2 | mode3AC3p | 230 V / 32 A / 7,40 kW | 0,58 |
| `PRT-00365-1` | `PRT-00365` | iec62196T2 | mode3AC3p | 230 V / 32 A / 7,40 kW | 0,58 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 5 de 31 linhas de conector (16,1%). Exemplos: `OER-00298-1`, `OER-00298`, `OER-00299-1`, `OER-00299`, `MTS-00211-1`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `OER-00298-1` | `OER-00298` | iec62196T2 |
| `OER-00299-1` | `OER-00299` | iec62196T2 |
| `MTS-00211-1` | `MTS-00211` | iec62196T2 |
| `MTS-00212-1` | `MTS-00212` | iec62196T2 |
| `MTS-00213-1` | `MTS-00213` | iec62196T2 |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-ALFA"></a>

<details>
<summary><b>ALFA — Alfa Energia (13 sites, 25 pontos)</b> · 1 CRÍTICO, 1 MÉDIO</summary>

### [CRÍTICO] Conector duplicado no mesmo ponto
- **Regra:** mesma chave `(site_id, point_id, connector_type)` repetida em mais de uma linha.
- **Afetados:** 1 de 25 pontos (4,0%). Exemplos: `FLG-00022-01`, `FLG-00022`, `ALF-FLG-00022`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | linhas |
|---|---|---|---|---|
| `FLG-00022-01` | `FLG-00022` | iec62196T2 | mode3AC3p | 2 |
- **Veredito:** impossível — chave duplicada; duas linhas para o mesmo conector.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 26 linhas de conector (7,7%). Exemplos: `AND-00014-01`, `AND-00014`, `AND-00014-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `AND-00014-01` | `AND-00014` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 40 kW | 0,20 |
| `AND-00014-02` | `AND-00014` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 40 kW | 0,20 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-PARI"></a>

<details>
<summary><b>PARI — Parinox Energia (7 sites, 8 pontos)</b> · 1 CRÍTICO, 1 MÉDIO</summary>

### [CRÍTICO] Potência declarada acima da física (sobre-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 1 de 8 linhas de conector (12,5%). Exemplos: `VFX-00165-01`, `VFX-00165`, `PAR-VFX-00165`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `VFX-00165-01` | `VFX-00165` | iec62196T2COMBO | mode4DC | 400 V / 50 A / 30 kW | 1,50 |
- **Veredito:** impossível — a potência declarada excede V × I; pode ser a potência do posto herdada pelo conector ou um erro de introdução.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 1 de 8 linhas de conector (12,5%). Exemplos: `AGD-00040-01`, `AGD-00040`, `PAR-AGD-00040`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `AGD-00040-01` | `AGD-00040` | iec62196T2COMBO | mode4DC | 1000 V / 50 A / 30 kW | 0,60 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-EVGR"></a>

<details>
<summary><b>EVGR — Green Evolut, LDA (6 sites, 10 pontos)</b> · 1 CRÍTICO</summary>

### [CRÍTICO] Conector duplicado no mesmo ponto
- **Regra:** mesma chave `(site_id, point_id, connector_type)` repetida em mais de uma linha.
- **Afetados:** 1 de 10 pontos (10,0%). Exemplos: `TVR-00024-01`, `TVR-00024`, `EGR-TVR-00024`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | linhas |
|---|---|---|---|---|
| `TVR-00024-01` | `TVR-00024` | iec62196T2 | mode3AC3p | 2 |
- **Veredito:** impossível — chave duplicada; duas linhas para o mesmo conector.

[↑ índice](#indice)

</details>

<a id="opc-MOTA"></a>

<details>
<summary><b>MOTA — Mota-Engil Renewing (203 sites, 368 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 186 de 368 linhas de conector (50,5%). Exemplos: `CBC-00021-02`, `CBC-00021`, `GDM-00054-02`, `GDM-00054`, `GMR-00142-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `CBC-00021-02` | `CBC-00021` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 30 kW | 0,06 |
| `GDM-00054-02` | `GDM-00054` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 50 kW | 0,10 |
| `GMR-00142-01` | `GMR-00142` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 60 kW | 0,12 |
| `GMR-00142-02` | `GMR-00142` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 60 kW | 0,12 |
| `TVD-00053-02` | `TVD-00053` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 90 kW | 0,23 |
| `TVD-00054-01` | `TVD-00054` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 90 kW | 0,23 |
| `TVD-00054-02` | `TVD-00054` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 90 kW | 0,23 |
| `TVD-00056-01` | `TVD-00056` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 90 kW | 0,23 |
| `TVD-00056-02` | `TVD-00056` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 90 kW | 0,23 |
| … | … | … | … | … | +177 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MOTA)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 25 de 368 linhas de conector (6,8%). Exemplos: `VNG-00257-01`, `VNG-00257`, `VNG-00258-01`, `VNG-00258`, `VNG-00258-02`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `VNG-00257-01` | `VNG-00257` | iec62196T2COMBO |
| `VNG-00258-01` | `VNG-00258` | iec62196T2 |
| `VNG-00258-02` | `VNG-00258` | iec62196T2 |
| `CBC-00021-01` | `CBC-00021` | iec62196T2COMBO |
| `CBC-00021-02` | `CBC-00021` | iec62196T2COMBO |
| `FAR-00108-01` | `FAR-00108` | iec62196T2COMBO |
| `FAR-00108-02` | `FAR-00108` | iec62196T2COMBO |
| `FAR-00109-01` | `FAR-00109` | iec62196T2COMBO |
| `FAR-00109-02` | `FAR-00109` | iec62196T2COMBO |
| … | … | +16 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-MOTA)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-HELX"></a>

<details>
<summary><b>HELX — Helexia II Energy Services, Lda. (238 sites, 457 pontos)</b> · 2 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 168 de 457 linhas de conector (36,8%). Exemplos: `OBD-00010-01`, `OBD-00010`, `STR-00046-01`, `STR-00046`, `OBD-00013-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `OBD-00010-01` | `OBD-00010` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 50 kW | 0,10 |
| `STR-00046-01` | `STR-00046` | iec62196T2COMBO | mode4DC | 920 V / 60 A / 11 kW | 0,20 |
| `OBD-00013-01` | `OBD-00013` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `OBD-00016-01` | `OBD-00016` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 100 kW | 0,20 |
| `TVD-00089-01` | `TVD-00089` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `TVD-00089-02` | `TVD-00089` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `GDL-00059-01` | `GDL-00059` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 100 kW | 0,27 |
| `GDL-00059-02` | `GDL-00059` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 100 kW | 0,27 |
| `GMR-00162-01` | `GMR-00162` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 100 kW | 0,27 |
| … | … | … | … | … | +159 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HELX)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 5 de 238 sites (2,1%). Exemplos: `ALB-00003`, `STB-00076`, `STB-00078`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `ALB-00003` | 4460-841 | Albergaria-a-Velha | Matosinhos |
| `STB-00076` | 3850-079 | Setúbal | Albergaria-a-Velha |
| `STB-00078` | 3850-089 | Setúbal | Albergaria-a-Velha |
| `STB-00077` | 3850-089 | Setúbal | Albergaria-a-Velha |
| `BRG-00146` | 4400-625 | Braga | Vila Nova de Gaia |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 17 de 457 linhas de conector (3,7%). Exemplos: `NLS-00012-01`, `NLS-00012`, `NLS-00012-02`, `CHV-00035-01`, `CHV-00035`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `NLS-00012-01` | `NLS-00012` | iec62196T2COMBO |
| `NLS-00012-02` | `NLS-00012` | iec62196T2COMBO |
| `CHV-00035-01` | `CHV-00035` | iec62196T2COMBO |
| `CHV-00035-02` | `CHV-00035` | iec62196T2COMBO |
| `BTC-00002-01` | `BTC-00002` | iec62196T2COMBO |
| `BTC-00002-02` | `BTC-00002` | iec62196T2COMBO |
| `FZZ-00006-01` | `FZZ-00006` | iec62196T2COMBO |
| `FZZ-00006-02` | `FZZ-00006` | iec62196T2COMBO |
| `OAZ-00029-01` | `OAZ-00029` | iec62196T2COMBO |
| … | … | +8 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-HELX)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-PRIO"></a>

<details>
<summary><b>PRIO — Prio.E Mobility Solutions, Lda (162 sites, 294 pontos)</b> · 2 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 126 de 321 linhas de conector (39,3%). Exemplos: `BRR-00159-01`, `BRR-00159`, `BRR-00159-02`, `GMR-00168-01`, `GMR-00168`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `BRR-00159-01` | `BRR-00159` | iec62196T2COMBO | mode4DC | 950 V / 300 A / 60 kW | 0,21 |
| `BRR-00159-02` | `BRR-00159` | iec62196T2COMBO | mode4DC | 950 V / 300 A / 60 kW | 0,21 |
| `GMR-00168-01` | `GMR-00168` | iec62196T2COMBO | mode4DC | 950 V / 250 A / 60 kW | 0,25 |
| `GMR-00168-02` | `GMR-00168` | iec62196T2COMBO | mode4DC | 950 V / 250 A / 60 kW | 0,25 |
| `OHP-00021-02` | `OHP-00021` | iec62196T2COMBO | mode4DC | 950 V / 250 A / 60 kW | 0,25 |
| `PRT-00359-02` | `PRT-00359` | iec62196T2COMBO | mode4DC | 950 V / 250 A / 60 kW | 0,25 |
| `LSB-00862-01` | `LSB-00862` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 60 kW | 0,32 |
| `LSB-00862-02` | `LSB-00862` | iec62196T2COMBO | mode4DC | 950 V / 200 A / 60 kW | 0,32 |
| `PRT-00358-01` | `PRT-00358` | iec62196T2COMBO | mode4DC | 950 V / 300 A / 90 kW | 0,32 |
| … | … | … | … | … | +117 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-PRIO)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 10 de 162 sites (6,2%). Exemplos: `OBD-00019`, `OBD-00020`, `STB-00032`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `OBD-00019` | 2500-001 | Óbidos | Caldas da Rainha |
| `OBD-00020` | 2500-001 | Óbidos | Caldas da Rainha |
| `STB-00032` | 2720-167 | Setúbal | Amadora |
| `MTJ-00019` | 2780-000 | Montijo | Oeiras |
| `LSB-00215` | 2625-717 | Lisboa | Vila Franca de Xira |
| `STB-00031` | 2720-167 | Setúbal | Amadora |
| `STC-00016` | 7520-221 | Santiago do Cacém | Sines |
| `STB-00102` | 2950-536 | Setúbal | Palmela |
| `VFR-00099` | 3700-411 | Santa Maria da Feira | São João da Madeira |
| `VCT-00075` | 4990-075 | Viana do Castelo | Ponte de Lima |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 2 de 321 linhas de conector (0,6%). Exemplos: `VIS-00136-01`, `VIS-00136`, `VIS-00136-02`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `VIS-00136-01` | `VIS-00136` | iec62196T2COMBO |
| `VIS-00136-02` | `VIS-00136` | iec62196T2COMBO |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-SEGM"></a>

<details>
<summary><b>SEGM — SEGMA - Serviços de Engenharia Gestão e Manutenção Lda (73 sites, 134 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 73 sites (1,4%). Exemplos: `RGR-00003`, `AGH-00003-01`, `AGH-00003`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `RGR-00003` | 9500-370 | Ribeira Grande | Ponta Delgada |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 73 de 73 sites (100,0%). Exemplos: `AGH-00003`, `PDL-00007`, `VFC-00001`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `AGH-00003` | SEGM | SEGMA - Serviços de Engenharia Gestão e Manutenção Lda | SEGMA – Serviços de Engenharia Gestão e Manutenção Lda; Segma |
| … | … | … | +72 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-HIGH"></a>

<details>
<summary><b>HIGH — HighGreenPower (47 sites, 49 pontos)</b> · 4 BAIXO, 1 MÉDIO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 47 sites (2,1%). Exemplos: `VNG-HOTEL-REBELLO-00131`, `LRA-00036-01`, `LRA-00036`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `VNG-HOTEL-REBELLO-00131` | 4400-245 | Vila Nova de Gais | Vila Nova de Gaia |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 47 de 47 sites (100,0%). Exemplos: `LRA-00036`, `VLG-00030`, `VLG-00031`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `LRA-00036` | HIGH | High Green Power, Unipessoal Lda. | HighGreenPower |
| … | … | … | +46 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `brands_accepted` vazio
- **Regra:** `brands_accepted` vazio ou nulo.
- **Afetados:** 25 de 50 linhas de conector (50,0%). Exemplos: `254`, `LRA-HOTEL-EUROSOL-C01`, `162`, `VRS-HOTEL-ROBINSON-C01`, `160`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `254` | `LRA-HOTEL-EUROSOL-C01` | iec62196T2 |
| `162` | `VRS-HOTEL-ROBINSON-C01` | iec62196T2 |
| `160` | `VRS-HOTEL-ROBINSON-C02` | iec62196T2 |
| `175` | `VRS-HOTEL-MONTE-REI-C01` | iec62196T2 |
| `183` | `PTM-OCEANO-ATLANTICO-APT-C01` | iec62196T2 |
| `184` | `PTM-OCEANO-ATLANTICO-APT-C02` | iec62196T2 |
| `189` | `MCN-HOTEL-CASAL_SILVA-C01` | iec62196T2 |
| `190` | `MCN-HOTEL-CASAL_SILVA-C02` | iec62196T2 |
| `202` | `FAR-HOTEL-OCCIDENTAL-FARO-C01` | iec62196T2 |
| … | … | +16 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado em falta — a lista é global CEME e não discrimina o operador.

### [BAIXO] `site_external_id` fora do padrão operador-código-número
- **Regra:** `site_external_id` que não casa `^[A-Z]{2,5}-[A-Z0-9]+-?\d+$`; exclui os ids numéricos/sem prefixo do CONT, que são a limitação documentada.
- **Afetados:** 24 de 47 sites (51,1%). Exemplos: `LRA-HOTEL-EUROSOL-C01`, `VRS-HOTEL-ROBINSON-C01`, `VRS-HOTEL-ROBINSON-C02`.
- **Evidência:**

| site_external_id | operator_id | formato |
|---|---|---|
| `LRA-HOTEL-EUROSOL-C01` | HIGH | fora do padrão |
| `VRS-HOTEL-ROBINSON-C01` | HIGH | fora do padrão |
| `VRS-HOTEL-ROBINSON-C02` | HIGH | fora do padrão |
| `VRS-HOTEL-MONTE-REI-C01` | HIGH | fora do padrão |
| `PTM-OCEANO-ATLANTICO-APT-C01` | HIGH | fora do padrão |
| `PTM-OCEANO-ATLANTICO-APT-C02` | HIGH | fora do padrão |
| `MCN-HOTEL-CASAL_SILVA-C01` | HIGH | fora do padrão |
| `MCN-HOTEL-CASAL_SILVA-C02` | HIGH | fora do padrão |
| `FAR-HOTEL-OCCIDENTAL-FARO-C01` | HIGH | fora do padrão |
| … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado duvidoso — formato fora do padrão; não impede o carregamento.

### [BAIXO] `postcode` em falta
- **Regra:** `postcode` vazio ou nulo.
- **Afetados:** 1 de 47 sites (2,1%). Exemplos: `VRS-HOTEL-MONTE-REI-C02`, `LRA-00036-01`, `LRA-00036`.
- **Evidência:**

| site_external_id | cidade | postcode |
|---|---|---|
| `VRS-HOTEL-MONTE-REI-C02` | Vila Real de Santo António | — |
- **Veredito:** suspeito — metadado em falta; não impede o carregamento.

[↑ índice](#indice)

</details>

<a id="opc-DTEI"></a>

<details>
<summary><b>DTEI — DTE, Instalacoes Especiais (87 sites, 205 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 46 de 205 linhas de conector (22,4%). Exemplos: `AGD-00020-01`, `AGD-00020`, `AGD-00020-02`, `AGD-00021-01`, `AGD-00021`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `AGD-00020-01` | `AGD-00020` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00020-02` | `AGD-00020` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00021-01` | `AGD-00021` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00021-02` | `AGD-00021` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00022-01` | `AGD-00022` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00023-01` | `AGD-00023` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00023-02` | `AGD-00023` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00026-01` | `AGD-00026` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| `AGD-00026-02` | `AGD-00026` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 60 kW | 0,40 |
| … | … | … | … | … | +37 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-DTEI)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 18 de 205 linhas de conector (8,8%). Exemplos: `CVL-00059-01`, `CVL-00059`, `CVL-00059-02`, `CVL-00059-03`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `CVL-00059-01` | `CVL-00059` | chademo |
| `CVL-00059-02` | `CVL-00059` | iec62196T2 |
| `CVL-00059-03` | `CVL-00059` | iec62196T2COMBO |
| `CVL-00060-01` | `CVL-00060` | chademo |
| `CVL-00060-02` | `CVL-00060` | iec62196T2 |
| `CVL-00060-03` | `CVL-00060` | iec62196T2COMBO |
| `BMT-00006-01` | `BMT-00006` | iec62196T2 |
| `BMT-00006-02` | `BMT-00006` | iec62196T2 |
| `BMT-00007-01` | `BMT-00007` | iec62196T2 |
| … | … | +9 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-DTEI)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-IBRD"></a>

<details>
<summary><b>IBRD — Iberdrola Clientes Portugal, Unipessoal, Lda (197 sites, 392 pontos)</b> · 2 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 15 de 392 linhas de conector (3,8%). Exemplos: `LMG-00027-01`, `LMG-00027`, `LMG-00027-02`, `MTS-00037-01`, `MTS-00037`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LMG-00027-01` | `LMG-00027` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 50 kW | 0,33 |
| `LMG-00027-02` | `LMG-00027` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 50 kW | 0,33 |
| `MTS-00037-01` | `MTS-00037` | chademo | mode4DC | 500 V / 120 A / 20 kW | 0,33 |
| `MTS-00037-02` | `MTS-00037` | iec62196T2COMBO | mode4DC | 500 V / 120 A / 20 kW | 0,33 |
| `VNG-00207-01` | `VNG-00207` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 50 kW | 0,33 |
| `VNG-00207-02` | `VNG-00207` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 50 kW | 0,33 |
| `VPA-00005-01` | `VPA-00005` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 50 kW | 0,33 |
| `VPA-00005-02` | `VPA-00005` | iec62196T2COMBO | mode4DC | 1000 V / 150 A / 50 kW | 0,33 |
| `GDL-00077-01` | `GDL-00077` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 100 kW | 0,40 |
| … | … | … | … | … | +6 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-IBRD)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 5 de 197 sites (2,5%). Exemplos: `GMR-00019`, `OER-00132`, `FLG-00004`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `GMR-00019` | 8500-308 | Guimarães | Portimão |
| `OER-00132` | 2735-521 | Oeiras | Sintra |
| `FLG-00004` | 4440-452 | Felgueiras | Valongo |
| `GDM-00037` | 4850-403 | Gondomar | Vieira do Minho |
| `OER-00257` | 2735-521 | Oeiras | Sintra |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 36 de 392 linhas de conector (9,2%). Exemplos: `BRG-00171-01`, `BRG-00171`, `BRG-00171-02`, `MTA-00102-01`, `MTA-00102`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `BRG-00171-01` | `BRG-00171` | iec62196T2 |
| `BRG-00171-02` | `BRG-00171` | iec62196T2 |
| `MTA-00102-01` | `MTA-00102` | iec62196T2 |
| `MTA-00102-02` | `MTA-00102` | iec62196T2 |
| `PNF-00065-01` | `PNF-00065` | iec62196T2 |
| `PNF-00065-02` | `PNF-00065` | iec62196T2 |
| `BCL-00051-01` | `BCL-00051` | iec62196T2 |
| `BCL-00051-02` | `BCL-00051` | iec62196T2 |
| `VRL-00065-01` | `VRL-00065` | iec62196T2 |
| … | … | +27 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-IBRD)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-REMO"></a>

<details>
<summary><b>REMO — REMO (16 sites, 38 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 38 de 38 linhas de conector (100,0%). Exemplos: `BCL-00050-01`, `BCL-00050`, `CNF-00009-01`, `CNF-00009`, `CNF-00009-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `BCL-00050-01` | `BCL-00050` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 120 kW | 0,24 |
| `CNF-00009-01` | `CNF-00009` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `CNF-00009-02` | `CNF-00009` | iec62196T2COMBO | mode4DC | 1000 V / 250 A / 60 kW | 0,24 |
| `CNF-00010-01` | `CNF-00010` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 120 kW | 0,30 |
| `CNF-00010-02` | `CNF-00010` | iec62196T2COMBO | mode4DC | 1000 V / 400 A / 120 kW | 0,30 |
| `GMR-00167-01` | `GMR-00167` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `GMR-00167-02` | `GMR-00167` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `MNC-00015-01` | `MNC-00015` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| `MNC-00015-02` | `MNC-00015` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 150 kW | 0,30 |
| … | … | … | … | … | +29 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-REMO)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 16 sites (6,2%). Exemplos: `AMT-00043`, `FLG-00030-01`, `FLG-00030`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `AMT-00043` | 4615-669 | Amarante | Felgueiras |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-LOUL"></a>

<details>
<summary><b>LOUL — Loulé Concelho Global, EM (33 sites, 70 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 3 de 70 linhas de conector (4,3%). Exemplos: `LLE-00196-01`, `LLE-00196`, `LLE-00058-03`, `LLE-00058`, `LLE-00196-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LLE-00196-01` | `LLE-00196` | iec62196T2COMBO | mode4DC | 900 V / 250 A / 100 kW | 0,44 |
| `LLE-00058-03` | `LLE-00058` | iec62196T2 | mode3AC3p | 400 V / 125 A / 43 kW | 0,50 |
| `LLE-00196-02` | `LLE-00196` | chademo | mode4DC | 500 V / 200 A / 50 kW | 0,50 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 33 de 33 sites (100,0%). Exemplos: `LLE-00068`, `LLE-00043`, `LLE-00022`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `LLE-00068` | LOUL | Loulé Concelho Global | Loulé Concelho Global, EM |
| … | … | … | +32 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-LOUL)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-ENBL"></a>

<details>
<summary><b>ENBL — Enable Mobility Solutions, S.A. (24 sites, 53 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 24 de 53 linhas de conector (45,3%). Exemplos: `AVR-00101-01`, `AVR-00101`, `AVR-00101-02`, `AVR-00102-01`, `AVR-00102`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `AVR-00101-01` | `AVR-00101` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `AVR-00101-02` | `AVR-00101` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `AVR-00102-01` | `AVR-00102` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `AVR-00102-02` | `AVR-00102` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `AVR-00103-01` | `AVR-00103` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `AVR-00103-02` | `AVR-00103` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `AVR-00104-01` | `AVR-00104` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `AVR-00104-02` | `AVR-00104` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `ODV-00054-01` | `ODV-00054` | iec62196T2COMBO | mode4DC | 1000 V / 350 A / 150 kW | 0,43 |
| … | … | … | … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-ENBL)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 2 de 53 linhas de conector (3,8%). Exemplos: `SNT-00237-01`, `SNT-00237`, `SNT-00237-02`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `SNT-00237-01` | `SNT-00237` | iec62196T2COMBO |
| `SNT-00237-02` | `SNT-00237` | iec62196T2COMBO |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-GENJ"></a>

<details>
<summary><b>GENJ — Generation Journey Lda (21 sites, 41 pontos)</b> · 2 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 3 de 41 linhas de conector (7,3%). Exemplos: `GMR-00103-01`, `GMR-00103`, `GMR-00103-02`, `GMR-00104-1`, `GMR-00104`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `GMR-00103-01` | `GMR-00103` | iec62196T2 | mode2AC1p | 240 V / 50 A / 7,40 kW | 0,62 |
| `GMR-00103-02` | `GMR-00103` | iec62196T2 | mode2AC1p | 240 V / 50 A / 7,40 kW | 0,62 |
| `GMR-00104-1` | `GMR-00104` | iec62196T2 | mode2AC1p | 240 V / 50 A / 7,40 kW | 0,62 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 2 de 21 sites (9,5%). Exemplos: `GMR-00078`, `GMR-00098`, `GMR-00075-01`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `GMR-00078` | 4815-137 | Guimarães | Vizela |
| `GMR-00098` | 4765-527 | Guimarães | Vila Nova de Famalicão |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 21 de 21 sites (100,0%). Exemplos: `GMR-00075`, `GMR-00077`, `GMR-00085`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `GMR-00075` | GENJ | Generation Journey | Generation Journey Lda |
| … | … | … | +20 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-GENJ)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-VIAV"></a>

<details>
<summary><b>VIAV — Via Verde Transição Energética, S.A. (12 sites, 29 pontos)</b> · 3 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 18 de 29 linhas de conector (62,1%). Exemplos: `615`, `OER-00285`, `616`, `617`, `OER-00286`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `615` | `OER-00285` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `616` | `OER-00285` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `617` | `OER-00286` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `618` | `OER-00286` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `619` | `OER-00287` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `620` | `OER-00287` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `651` | `TRF-00023` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `653` | `TRF-00023` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| `654` | `TRF-00024` | iec62196T2COMBO | mode4DC | 1000 V / 600 A / 400 kW | 0,67 |
| … | … | … | … | … | +9 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-VIAV)) |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] Corrente de 600 A declarada
- **Regra:** `max_current = 600 A`, valor cru já observado como placeholder em conectores DC.
- **Afetados:** 18 de 29 linhas de conector (62,1%). Exemplos: `615`, `OER-00285`, `616`, `617`, `OER-00286`.
- **Evidência:**

| point_id | site_external_id | tomada | V | I (A) | P |
|---|---|---|---|---|---|
| `615` | `OER-00285` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `616` | `OER-00285` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `617` | `OER-00286` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `618` | `OER-00286` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `619` | `OER-00287` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `620` | `OER-00287` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `651` | `TRF-00023` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `653` | `TRF-00023` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| `654` | `TRF-00024` | iec62196T2COMBO | 1000 | 600 | 400 kW |
| … | … | … | … | … | +9 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-VIAV)) |
- **Veredito:** suspeito — 600 A é a corrente máxima teórica do padrão, não a do equipamento instalado.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 4 de 12 sites (33,3%). Exemplos: `OER-00285`, `OER-00286`, `OER-00287`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `OER-00285` | 2870-000 | Oeiras | Montijo |
| `OER-00286` | 2870-000 | Oeiras | Montijo |
| `OER-00287` | 2870-000 | Oeiras | Montijo |
| `OER-00288` | 2870-000 | Oeiras | Montijo |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 14 de 29 linhas de conector (48,3%). Exemplos: `651`, `TRF-00023`, `652`, `653`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `651` | `TRF-00023` | iec62196T2COMBO |
| `652` | `TRF-00023` | chademo |
| `653` | `TRF-00023` | iec62196T2COMBO |
| `654` | `TRF-00024` | iec62196T2COMBO |
| `655` | `TRF-00024` | iec62196T2COMBO |
| `656` | `TRF-00025` | iec62196T2COMBO |
| `657` | `TRF-00025` | iec62196T2COMBO |
| `658` | `TRF-00026` | iec62196T2COMBO |
| `659` | `TRF-00026` | chademo |
| … | … | +5 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-VIAV)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-ZUNP"></a>

<details>
<summary><b>ZUNP — Zunder Portugal (13 sites, 25 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 24 de 25 linhas de conector (96,0%). Exemplos: `EPS-00041-01`, `EPS-00041`, `EPS-00041-02`, `EPS-00042-01`, `EPS-00042`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `EPS-00041-01` | `EPS-00041` | iec62196T2COMBO |
| `EPS-00041-02` | `EPS-00041` | iec62196T2COMBO |
| `EPS-00042-01` | `EPS-00042` | iec62196T2COMBO |
| `EPS-00042-02` | `EPS-00042` | iec62196T2COMBO |
| `MTS-00207-01` | `MTS-00207` | iec62196T2COMBO |
| `MTS-00207-02` | `MTS-00207` | iec62196T2COMBO |
| `MTS-00208-01` | `MTS-00208` | iec62196T2COMBO |
| `MTS-00208-02` | `MTS-00208` | iec62196T2COMBO |
| `MTS-00209-01` | `MTS-00209` | iec62196T2COMBO |
| … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-CIRC"></a>

<details>
<summary><b>CIRC — Circuitos Energy Solutions, Lda. (12 sites, 22 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 4 de 22 linhas de conector (18,2%). Exemplos: `PRD-00007-01`, `PRD-00007`, `MDB-00003-1`, `MDB-00003`, `PRD-00007-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `PRD-00007-01` | `PRD-00007` | iec62196T2COMBO | mode4DC | 920 V / 250 A / 50 kW | 0,22 |
| `MDB-00003-1` | `MDB-00003` | iec62196T2COMBO | mode4DC | 920 V / 72 A / 24 kW | 0,36 |
| `PRD-00007-02` | `PRD-00007` | chademo | mode4DC | 500 V / 250 A / 50 kW | 0,40 |
| `LSB-00273-1` | `LSB-00273` | iec62196T2 | mode3AC3p | 230 V / 32 A / 7,40 kW | 0,58 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 12 de 12 sites (100,0%). Exemplos: `LSB-00276`, `PRD-00005`, `PRD-00016`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `LSB-00276` | CIRC | Circuitos Energy Solutions, Lda. | Circuitos de Inovação |
| … | … | … | +11 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md#opc-CIRC)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-GREE"></a>

<details>
<summary><b>GREE — GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA (16 sites, 17 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 16 de 16 sites (100,0%). Exemplos: `OER-00153`, `OER-00154`, `OER-00146`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `OER-00153` | GREE | GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA | Green Charge - Mobilidade Eletrica |
| … | … | … | +15 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-CAPW"></a>

<details>
<summary><b>CAPW — Capwatt Services (14 sites, 74 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 14 de 14 sites (100,0%). Exemplos: `LSB-00380`, `PRT-00161`, `LSB-00379`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `LSB-00380` | CAPW | Capwatt Services | Capwatt Services, S.A. |
| … | … | … | +13 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-LOGI"></a>

<details>
<summary><b>LOGI — uCharge (26 sites, 35 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 10 de 26 sites (38,5%). Exemplos: `MTS-00126`, `MTS-00125`, `LSB-00613`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `MTS-00126` | 7000-661 | Matosinhos | Évora |
| `MTS-00125` | 7000-661 | Matosinhos | Évora |
| `LSB-00613` | 7000-661 | Lisboa | Évora |
| `OER-00180` | 7000-661 | Oeiras | Évora |
| `PRT-00215` | 7000-661 | Porto | Évora |
| `OER-00181` | 7000-661 | Oeiras | Évora |
| `MTS-00127` | 7000-661 | Matosinhos | Évora |
| `LSB-00614` | 7000-661 | Lisboa | Évora |
| `OER-00182` | 7000-661 | Oeiras | Évora |
| `OER-00183` | 7000-661 | Oeiras | Évora |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 35 linhas de conector (5,7%). Exemplos: `CSC-00126-01`, `CSC-00126`, `CSC-00126-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `CSC-00126-01` | `CSC-00126` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
| `CSC-00126-02` | `CSC-00126` | iec62196T2COMBO | mode4DC | 1000 V / 375 A / 150 kW | 0,40 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-IONY"></a>

<details>
<summary><b>IONY — IONITY GmbH (20 sites, 106 pontos)</b> · 1 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 20 sites (5,0%). Exemplos: `OBD-00025`, `ALB-00019-01`, `ALB-00019`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `OBD-00025` | 2540 | Óbidos | Bombarral |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `postcode` fora do formato CP7
- **Regra:** `postcode` não vazio que não casa `NNNN-NNN`.
- **Afetados:** 9 de 20 sites (45,0%). Exemplos: `ADV-00017`, `ADV-00018`, `BCL-00027`.
- **Evidência:**

| site_external_id | postcode | cidade |
|---|---|---|
| `ADV-00017` | 7700 | Almodôvar |
| `ADV-00018` | 7700 | Almodôvar |
| `BCL-00027` | 4750 | Barcelos |
| `BCL-00028` | 4750 | Barcelos |
| `ETZ-00025` | 7100 | Estremoz |
| `ETZ-00026` | 7100 | Estremoz |
| `LRA-00115` | 2420 | Leiria |
| `LRA-00116` | 2420 | Leiria |
| `OBD-00025` | 2540 | Óbidos |
- **Veredito:** suspeito — formato duvidoso; a CTT muda códigos e as grafias variam, por isso nunca CRÍTICO.

[↑ índice](#indice)

</details>

<a id="opc-CSCP"></a>

<details>
<summary><b>CSCP — Cascais Proxima (8 sites, 16 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 8 de 8 sites (100,0%). Exemplos: `CSC-00109`, `CSC-00106`, `CSC-00108`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `CSC-00109` | CSCP | Cascais Proxima | Cascais Próxima |
| … | … | … | +7 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

[↑ índice](#indice)

</details>

<a id="opc-BBGE"></a>

<details>
<summary><b>BBGE — Morenergy (3 sites, 4 pontos)</b> · 3 BAIXO</summary>

### [BAIXO] `brands_accepted` vazio
- **Regra:** `brands_accepted` vazio ou nulo.
- **Afetados:** 4 de 4 linhas de conector (100,0%). Exemplos: `VVRPUB11`, `VVRPUB1`, `VVRPUB12`, `CBRPUB11`, `CBRPUB1`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `VVRPUB11` | `VVRPUB1` | iec62196T2 |
| `VVRPUB12` | `VVRPUB1` | iec62196T2 |
| `CBRPUB11` | `CBRPUB1` | iec62196T2 |
| `PTLPUB51` | `PTLPUB5` | iec62196T2 |
- **Veredito:** metadado em falta — a lista é global CEME e não discrimina o operador.

### [BAIXO] Grafias fragmentadas do operador
- **Regra:** mesmo `operator_id` com mais de um `operator_name` no snapshot.
- **Afetados:** 3 de 3 sites (100,0%). Exemplos: `VVRPUB1`, `CBRPUB1`, `PTLPUB5`.
- **Evidência:**

| site_external_id | operator_id | operator_name | outras grafias do mesmo id |
|---|---|---|---|
| `VVRPUB1` | BBGE | BBG Energia Unipessoal, Lda | Morenergy |
| … | … | … | +2 restantes ([CSV](./anomalias-evidence.csv) · [detalhe](./anomalias-details.md)) |
- **Veredito:** metadado duvidoso — parte a identidade do OPC em relatórios e junções por nome.

### [BAIXO] `site_external_id` fora do padrão operador-código-número
- **Regra:** `site_external_id` que não casa `^[A-Z]{2,5}-[A-Z0-9]+-?\d+$`; exclui os ids numéricos/sem prefixo do CONT, que são a limitação documentada.
- **Afetados:** 3 de 3 sites (100,0%). Exemplos: `VVRPUB1`, `CBRPUB1`, `PTLPUB5`.
- **Evidência:**

| site_external_id | operator_id | formato |
|---|---|---|
| `VVRPUB1` | BBGE | fora do padrão |
| `CBRPUB1` | BBGE | fora do padrão |
| `PTLPUB5` | BBGE | fora do padrão |
- **Veredito:** metadado duvidoso — formato fora do padrão; não impede o carregamento.

[↑ índice](#indice)

</details>

<a id="opc-LUSI"></a>

<details>
<summary><b>LUSI — LUSIADAENERGIA, S.A. (15 sites, 26 pontos)</b> · 2 MÉDIO, 1 BAIXO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 26 linhas de conector (7,7%). Exemplos: `LGA-00047-01`, `LGA-00047`, `LGA-00047-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LGA-00047-01` | `LGA-00047` | iec62196T2COMBO | mode4DC | 1000 V / 190 A / 120 kW | 0,63 |
| `LGA-00047-02` | `LGA-00047` | iec62196T2COMBO | mode4DC | 1000 V / 190 A / 120 kW | 0,63 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 15 sites (6,7%). Exemplos: `LGA-00049`, `LLE-00072-01`, `LLE-00072`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `LGA-00049` | 8200-428 | Lagoa, Faro | Albufeira |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 4 de 26 linhas de conector (15,4%). Exemplos: `ABF-00193-01`, `ABF-00193`, `ABF-00194-01`, `ABF-00194`, `LGA-00049-01`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `ABF-00193-01` | `ABF-00193` | iec62196T2 |
| `ABF-00194-01` | `ABF-00194` | iec62196T2 |
| `LGA-00049-01` | `LGA-00049` | iec62196T2 |
| `LLE-00266-01` | `LLE-00266` | iec62196T2 |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-FRTR"></a>

<details>
<summary><b>FRTR — FRONTROW, LDA (5 sites, 8 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 4 de 8 linhas de conector (50,0%). Exemplos: `BJA-00065-01`, `BJA-00065`, `BJA-00065-02`, `CNT-00038-01`, `CNT-00038`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `BJA-00065-01` | `BJA-00065` | iec62196T2COMBO | mode4DC | 950 V / 133 A / 50 kW | 0,40 |
| `BJA-00065-02` | `BJA-00065` | iec62196T2COMBO | mode4DC | 950 V / 133 A / 50 kW | 0,40 |
| `CNT-00038-01` | `CNT-00038` | iec62196T2COMBO | mode4DC | 950 V / 133 A / 50 kW | 0,40 |
| `CNT-00038-02` | `CNT-00038` | iec62196T2COMBO | mode4DC | 950 V / 133 A / 50 kW | 0,40 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 5 sites (20,0%). Exemplos: `AVR-00068`, `LOU-00006-01`, `LOU-00006`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `AVR-00068` | 3750-041 | Aveiro | Águeda |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-EVCE"></a>

<details>
<summary><b>EVCE — EVCE POWER, LDA. / MOBISMART (53 sites, 93 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 3 de 93 linhas de conector (3,2%). Exemplos: `PVL-00005-1`, `PVL-00005`, `GMR-00114-01`, `GMR-00114`, `GMR-00114-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `PVL-00005-1` | `PVL-00005` | iec62196T2 | mode3AC3p | 230 V / 16 A / 3,70 kW | 0,58 |
| `GMR-00114-01` | `GMR-00114` | iec62196T2COMBO | mode4DC | 500 V / 125 A / 40 kW | 0,64 |
| `GMR-00114-02` | `GMR-00114` | chademo | mode4DC | 500 V / 125 A / 40 kW | 0,64 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 53 sites (1,9%). Exemplos: `ORQ-00002`, `BRG-00052-01`, `BRG-00052`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `ORQ-00002` | 3050-352 | Ourique | Mealhada |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-IHOM"></a>

<details>
<summary><b>IHOM — iHome Lda (6 sites, 10 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 4 de 10 linhas de conector (40,0%). Exemplos: `ABF-00050-01`, `ABF-00050`, `ABF-00051-01`, `ABF-00051`, `ABF-00050-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `ABF-00050-01` | `ABF-00050` | iec62196T2COMBO | mode4DC | 920 V / 375 A / 120 kW | 0,35 |
| `ABF-00051-01` | `ABF-00051` | iec62196T2COMBO | mode4DC | 920 V / 200 A / 90 kW | 0,49 |
| `ABF-00050-02` | `ABF-00050` | chademo | mode4DC | 500 V / 200 A / 50 kW | 0,50 |
| `ABF-00051-02` | `ABF-00051` | chademo | mode4DC | 500 V / 200 A / 50 kW | 0,50 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-PTER"></a>

<details>
<summary><b>PTER — PETROTERMICA ENERGIA, S.A. (2 sites, 4 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 3 de 4 linhas de conector (75,0%). Exemplos: `EPS-00040-01`, `EPS-00040`, `EPS-00040-02`, `VFR-00078-02`, `VFR-00078`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `EPS-00040-01` | `EPS-00040` | iec62196T2COMBO | mode4DC | 950 V / 120 A / 60 kW | 0,53 |
| `EPS-00040-02` | `EPS-00040` | iec62196T2COMBO | mode4DC | 950 V / 120 A / 60 kW | 0,53 |
| `VFR-00078-02` | `VFR-00078` | iec62196T2COMBO | mode4DC | 950 V / 120 A / 60 kW | 0,53 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 2 sites (50,0%). Exemplos: `VFR-00078`, `VFR-00078-01`, `VFR-00078-02`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `VFR-00078` | 3700-530 | Santa Maria da Feira | São João da Madeira |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-EMAC"></a>

<details>
<summary><b>EMAC — EMACOM - Telecomunicações da Madeira, Unipessoal, Lda (25 sites, 45 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 45 linhas de conector (4,4%). Exemplos: `SCR-00023-03`, `SCR-00023`, `MCH-00002-03`, `MCH-00002`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `SCR-00023-03` | `SCR-00023` | iec62196T2COMBO | mode4DC | 950 V / 125 A / 60 kW | 0,51 |
| `MCH-00002-03` | `MCH-00002` | iec62196T2COMBO | mode4DC | 950 V / 120 A / 60 kW | 0,53 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 25 sites (4,0%). Exemplos: `PST-00008`, `RAM-CML-00001-01`, `RAM-CML-00001`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `PST-00008` | 9580-209 | Porto Santo | Vila do Porto |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-BINT"></a>

<details>
<summary><b>BINT — Bluint (2 sites, 4 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 2 de 2 sites (100,0%). Exemplos: `VCT-00051`, `MOBI-VCT-00010`, `VCT-00051-01`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `VCT-00051` | 4960-000 | Viana do Castelo | Melgaço |
| `MOBI-VCT-00010` | 4960-000 | Viana do Castelo | Melgaço |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-BRIG"></a>

<details>
<summary><b>BRIG — Brightcity S.A. (2 sites, 4 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 4 linhas de conector (50,0%). Exemplos: `MTS-00192-01`, `MTS-00192`, `MTS-00192-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `MTS-00192-01` | `MTS-00192` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
| `MTS-00192-02` | `MTS-00192` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 60 kW | 0,30 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-CMEL"></a>

<details>
<summary><b>CMEL — CME (22 sites, 23 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 2 de 23 linhas de conector (8,7%). Exemplos: `OER-00300-01`, `OER-00300`, `OER-00301-01`, `OER-00301`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `OER-00300-01` | `OER-00300` | iec62196T2 |
| `OER-00301-01` | `OER-00301` | iec62196T2 |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-PLUG"></a>

<details>
<summary><b>PLUG — e-Plug, Lda (31 sites, 62 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 2 de 31 sites (6,5%). Exemplos: `LLE-00053`, `MTJ-00012`, `TMR-00009-01`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `LLE-00053` | 8400-561 | Loulé | Lagoa, Faro |
| `MTJ-00012` | 2350-051 | Montijo | Torres Novas |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-PQTJ"></a>

<details>
<summary><b>PQTJ — Parques Tejo, E.M. (2 sites, 2 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 2 de 2 linhas de conector (100,0%). Exemplos: `OER-00296-01`, `OER-00296`, `OER-00297-01`, `OER-00297`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `OER-00296-01` | `OER-00296` | iec62196T2 |
| `OER-00297-01` | `OER-00297` | iec62196T2 |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

<a id="opc-SFAF"></a>

<details>
<summary><b>SFAF — Superfafe- supermercados,lda (2 sites, 6 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 6 linhas de conector (33,3%). Exemplos: `FAF-00004-01`, `FAF-00004`, `FAF-00004-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `FAF-00004-01` | `FAF-00004` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 90 kW | 0,45 |
| `FAF-00004-02` | `FAF-00004` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 90 kW | 0,45 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-SGMR"></a>

<details>
<summary><b>SGMR — Superguimarães - Supermercados,lda (2 sites, 6 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 6 linhas de conector (33,3%). Exemplos: `GMR-00022-01`, `GMR-00022`, `GMR-00022-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `GMR-00022-01` | `GMR-00022` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 120 kW | 0,60 |
| `GMR-00022-02` | `GMR-00022` | iec62196T2COMBO | mode4DC | 1000 V / 200 A / 120 kW | 0,60 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-VEIM"></a>

<details>
<summary><b>VEIM — Veimonte Lda (20 sites, 35 pontos)</b> · 2 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 1 de 35 linhas de conector (2,9%). Exemplos: `MMN-00004-03`, `MMN-00004`, `MMN-00004-01`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `MMN-00004-03` | `MMN-00004` | iec62196T2 | mode3AC3p | 400 V / 125 A / 43 kW | 0,50 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 20 sites (5,0%). Exemplos: `VND-00005`, `EVR-00023-01`, `EVR-00023`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `VND-00005` | 7090-031 | Vendas Novas | Viana do Alentejo |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-WENE"></a>

<details>
<summary><b>WENE — WENEA SERVICES SPAIN S.L. (2 sites, 4 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 4 linhas de conector (50,0%). Exemplos: `LSB-00611-01`, `LSB-00611`, `LSB-00611-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `LSB-00611-01` | `LSB-00611` | iec62196T2 | mode2AC1p | 240 V / 63 A / 7,40 kW | 0,49 |
| `LSB-00611-02` | `LSB-00611` | iec62196T2 | mode2AC1p | 240 V / 63 A / 7,40 kW | 0,49 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-ZUND"></a>

<details>
<summary><b>ZUND — Zunder (1 sites, 2 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] Potência declarada abaixo da física (sub-declaração)
- **Regra:** `ratio = max_power_w / (V × I)` (monofásico AC e DC) ou `ratio = max_power_w / (√3 × V × I)` em `mode3AC3p`; `ratio > 1,25` (sobre) ou `ratio < 0,75` (sub).
- **Afetados:** 2 de 2 linhas de conector (100,0%). Exemplos: `BRG-00085-01`, `BRG-00085`, `BRG-00085-02`.
- **Evidência:**

| point_id | site_external_id | tomada | modo | tensão / corrente / declarada | ratio |
|---|---|---|---|---|---|
| `BRG-00085-01` | `BRG-00085` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 23 kW | 0,05 |
| `BRG-00085-02` | `BRG-00085` | iec62196T2COMBO | mode4DC | 1000 V / 500 A / 23 kW | 0,05 |
- **Veredito:** suspeito — derating superior a 25% ou potência do posto declarada no conector em vez da potência da tomada.

[↑ índice](#indice)

</details>

<a id="opc-CARG"></a>

<details>
<summary><b>CARG — Cargga Inteligente (6 sites, 12 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 6 sites (16,7%). Exemplos: `PTL-00006`, `VCT-00018-01`, `VCT-00018`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `PTL-00006` | 4900-347 | Ponte de Lima | Viana do Castelo |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-FACT"></a>

<details>
<summary><b>FACT — FactorENERGIA (38 sites, 76 pontos)</b> · 1 MÉDIO</summary>

### [MÉDIO] CP4 incoerente com a cidade
- **Regra:** agrupa sites pelo CP4 (primeiros 4 dígitos) e toma a `city` modal dos CP4 com ≥5 sites; pares (CP4 → city) diferentes da moda.
- **Afetados:** 1 de 38 sites (2,6%). Exemplos: `PTS-00001`, `STN-00002-01`, `STN-00002`.
- **Evidência:**

| site_external_id | postcode | cidade | cidade modal do CP4 |
|---|---|---|---|
| `PTS-00001` | 9000-638 | Ponta do Sol | Funchal |
- **Veredito:** suspeito — código postal trocado ou localidade errada; nunca CRÍTICO porque a CTT muda códigos e as grafias variam.

[↑ índice](#indice)

</details>

<a id="opc-MOBI"></a>

<details>
<summary><b>MOBI — MOBIE (6 sites, 11 pontos)</b> · 1 BAIXO</summary>

### [BAIXO] `usage_type` em falta ou fora do enum
- **Regra:** `usage_type` nulo ou fora de `ChargingPointUsageTypeEnum`.
- **Afetados:** 1 de 11 linhas de conector (9,1%). Exemplos: `MOBI-LSB-02327-01`, `MOBI-LSB-02327`, `MOB-MOBI-LSB-02327`.
- **Evidência:**

| point_id | site_external_id | tomada |
|---|---|---|
| `MOBI-LSB-02327-01` | `MOBI-LSB-02327` | iec62196T2 |
- **Veredito:** metadado em falta — não impede o carregamento, mas empobrece os filtros de uso.

[↑ índice](#indice)

</details>

[↑ índice](#indice)

</details>

## Mudanças de OPCs (desde 2026-11-30)

Nada mudou entre o censo anterior e o de 2026-12-03: os mesmos 92 OPC, sem OPCs novos ou saídos e sem variações de pontos de pelo menos 20 e 20% em simultâneo.

## Metodologia

- Ficheiros: `data/nap_static_sites.csv` e `data/nap_static_points.csv` (ETL `scripts/nap_etl.py`); evidência exaustiva de potência em `Agents-outputs/anomalias-evidence.csv` (máquina) e `Agents-outputs/anomalias-details.md` (leitura), gerada por `scripts/anomalias_evidence.py`; pré-agregação em `data/agents-summary.json` (`scripts/anomalias_summary.py`); censo em `Agents-outputs/opc-census.json`.
- Script deste relatório: `scripts/anomalias_report.py` (regras, contagens e tabelas por OPC); validação: `scripts/anomalias_check.py`.
- Potência: `esperada = V × I` (monofásico AC e DC), `√3 × V × I` em `mode3AC3p`; `ratio = declarada / esperada`; `> 1,25` = sobre-declaração CRÍTICO, `< 0,75` = sub-declaração MÉDIO. As contagens por OPC batem com `anomalias-evidence.csv`.
- Tetos por tomada: domestic 7,4 kW; CEE/`iec60309x2*` 125 kW; `iec62196T1`/`yazaki` 20 kW; `iec62196T2` 50 kW; `iec62196T3A`/`T3C` 25 kW; `chademo` 400 kW; CCS/`tesla*` 500 kW; `pantograph*` 1500 kW. Teto global: 1500 kW. Acima do teto de uma tomada AC o veredito é CRÍTICO; acima do de uma DC, MÉDIO.
- Os valores de `charging_mode`, `connector_format` e as famílias de tomada seguem o schema `assets/schemas/energyInfrastructure.xsd` (DATEX II 3.3). Duplicados pela chave `(site_id, point_id, connector_type)`; eMI3 pelo sufixo de tomada `…-01`/`….01` (uuid, id nu e sufixos com mais de dois dígitos fora); CP7 pelo formato `NNNN-NNN`; CP4 pela cidade modal do CP4 (grupos ≥5 sites); coordenadas pelas caixas de Portugal.
- Agrupamento por `operator_id` do NAP (o tracker PCVE não foi sincronizado nesta corrida, por isso não há PartyId); os sites sem `operator_id` formam o grupo «Sem OPC no NAP».
- Cada tabela de Evidência mostra no máximo 10 linhas; quando trunca, a última linha diz quantas faltam e liga o CSV exaustivo e o detalhe (com a âncora do OPC quando ela existe). As contagens de **Afetados** são linhas de conector (ou sites, nas categorias de site), não somas de categorias.
- Quando uma categoria afeta menos de três objetos, a linha `Exemplos` cita ainda um ponto vizinho do mesmo site ou o `site_id` do objeto: são todos ids reais dos CSVs, não há três ids das duas formas para um objeto único.

## Não-anomalias verificadas

- Sites com `n_points = 0`: 0; `n_points` declarado ≠ pontos reais: 0; sites sem linhas de ponto: 0. A cauda é 40 tomadas num único site (`eddf8de0-ea2f-4d4a-90d4-f0e5639662a1`, TSLA), plausível.
- Tomadas por ponto: o máximo é 3 (`iec62196T2COMBO`) no ponto `ABF-00061-01`; não há ponto com lista de conectores extremo.
- Teto global de 1500 kW: 0 linhas. O máximo observado é 1000 kW; `available_charging_power` acima de 1500 kW: 0 (máximo 400 kW). `voltage` 1200/3600 V: 0/0; potência nula: 12 (as mesmas 12 linhas sem conector); potência ≤0: 0.
- `voltage`/`max_current` a zero estão na categoria V/I=0; `country` ≠ PT: 0; `last_updated` em falta/no futuro/antes de 2020: 0/0/0; `is_green_energy` nulo: 0.
- `auth_methods` vazio: 12 sites; `applicable_vehicles` vazio: 8954 sites (lacuna do feed, não um erro por OPC); `usage_type` nulo: 2744 linhas (categoria BAIXO por OPC). `station_ids` nunca está vazio.
- `available_charging_power` aparece em 338 linhas (337 pontos), com valores de 7 a 400 000: 319 abaixo de 1000 (7–400, só plausíveis como kW) e 18 entre 1250 e 400 000, misturando W e kW num campo tipado `Watt`; como a unidade e o âmbito (ponto vs. posto) variam, a comparação com `max_power_w` não é conclusiva e só o teto global de 1500 kW é aplicado (0 casos).
- O 2.º segmento do EVSE ID é o código eMI3 (`GLP`, `CPS`), não o PartyId (`GLPP`, `CEPS`), e cada `operator_id` usa um único código eMI3, por isso a igualdade direta não é aplicável. `point_id` repetido em sites diferentes é a colisão documentada (ids nus como `19`, `160`, `331`; a chave é `(site_id, point_id)`) e não é tratada como erro.
- `connector_format` só tem dois valores no feed: `socket` e `cableMode3`; `otherCable` e `cableMode2` nunca aparecem. `cableMode3` em `mode4DC`, `mode3AC3p` e `mode2AC1p` é a convenção de cabo fixo do feed e não é contada; só `socket` + `mode4DC` fica na categoria de formato.
- O 3.º segmento do EVSE ID não é um código de local estável: o `E` vem colado ao código (`PT*EDP*ECRT*00002*1`) ou como segmento próprio (`PT*FCT*E*GDL*00017*01`), e varia por tomada. Reportá-lo como código de local trocado encheria o relatório de ruído, por isso só o sufixo de tomada é testado.
- `site_external_id` não tem padrão único (`AMD-00051`, `0002PL0007`, `MOBI-…`, UUID nos 9 sites TSLA); os ids numéricos ou sem prefixo do CONT (`0001PL0002`, `A0098PL0001`) são a limitação documentada e não são contados como erro. Só os formatos descritivos do HIGH e do BBGE ficam na categoria BAIXO.
- Preços (`min_fee`, `pricePerDeliveryUnit`) ficam fora deste âmbito (feed dinâmico/tarifários); `min_fee = 0` não é anomalia.
