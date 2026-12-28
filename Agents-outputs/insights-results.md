# Destaques da semana — Postos PT (2026-12-28)

Snapshot: `2026-12-28T03:00:03.271Z` · Modelo: `opencode/deepseek-v4.1-flash-free`

## Resumo (PT)

A semana é marcada pelo salto de name_fragmentation no Atlante (+85, para 211) e por subidas de ohm_under (+86) e usage_missing (+83); 554 pontos continuam com classe 800 V errada e o Continente concentra os 172 missing_operator da rede.

## Summary (EN)

The week is marked by a jump in name fragmentation at Atlante (+85, to 211) and rises in ohm_under (+86) and usage_missing (+83); 554 points still have the wrong 800 V class and Continente accounts for all 172 missing_operator cases network-wide.

## Insights

### [HIGH] Atlante: nomes fragmentados sobem +85 e ohm_over chega a 417 pontos (Padrão sistémico)
*Atlante: name fragmentation jumps +85 and ohm_over reaches 417 points (Systemic pattern)*

- **OPCs:** `ATLA` · **Sites:** `CSC-00518`, `ALR-80001`
- **PT:** O Atlante (`ATLA`) registou +85 ocorrências de name_fragmentation numa semana, passando para 211, a maior regressão do briefing. Ao mesmo tempo, 417 dos 1404 pontos do OPC continuam em ohm_over crítico, com exemplos como `CSC-00518` e `ALR-80001`. O padrão aponta para variantes de nomenclatura e valores de resistência fora de norma em áreas distintas, não para avarias isoladas.
- **EN:** Atlante (`ATLA`) recorded +85 name_fragmentation occurrences in one week, rising to 211, the largest regression in the briefing. At the same time, 417 of the OPC's 1404 points remain in critical ohm_over, with examples such as `CSC-00518` and `ALR-80001`. The pattern points to naming variants and out-of-spec resistance values across different areas, not isolated faults.
- **Evidência:** ATLA: name_fragmentation +85 (211 total); ohm_over 417/1404; examples CSC-00518 and ALR-80001.

### [HIGH] Continente concentra todos os 172 erros missing_operator da rede (Padrão sistémico)
*Continente accounts for all 172 missing_operator errors network-wide (Systemic pattern)*

- **OPCs:** `CONT` · **Sites:** `0001PL0011`, `0001PR0013`, `E071PL0001`
- **PT:** O Continente (`CONT`) é o único OPC com missing_operator no briefing: 172 ocorrências, mais 7 do que na semana anterior. O usage_missing subiu +16 para 173 e o ohm_over mantém 352 dos 1234 pontos, enquanto `E071PL0001` aparece como o único caso outside_pt. A combinação sugere um template de importação incompleto que afeta metadados de operador e utilização em lote.
- **EN:** Continente (`CONT`) is the only OPC with missing_operator in the briefing: 172 occurrences, 7 more than the previous week. usage_missing rose by 16 to 173 and ohm_over still affects 352 of 1234 points, while `E071PL0001` is the sole outside_pt case. The combination points to an incomplete import template affecting operator and usage metadata in bulk.
- **Evidência:** CONT: missing_operator 172/172 network-wide (+7); usage_missing 173 (+16); ohm_over 352/1234; outside_pt at E071PL0001.

### [HIGH] 554 pontos com classe 800 V errada; Continente e REPSOL lideram (Impacto no condutor)
*554 points with wrong 800 V class; Continente and REPSOL lead (Driver impact)*

- **OPCs:** `CONT`, `REPS` · **Sites:** `VIS-VIS-00021`, `REP-CSC-00077`, `REP-ABF-00035`
- **PT:** O briefing identifica 554 pontos com classe 800 V errada, 253 no Continente e 82 na REPSOL; o Alpitronic HYC_50 (176) e o Volt-E ST36STAT (83) são os modelos mais afetados. Em `VIS-VIS-00021` o NAP indica 500 V contra 750 V no OSM, e em `REP-CSC-00077` são 400 V contra 750 V, ambos com equipamento Volt-E. Para condutores de veículos de 800 V, a classificação errada pode levar a esperas ou carregamentos abaixo da potência esperada em `REP-ABF-00035` e noutros postos do lote.
- **EN:** The briefing identifies 554 points with the wrong 800 V class, 253 at Continente and 82 at REPSOL; Alpitronic HYC_50 (176) and Volt-E ST36STAT (83) are the most affected models. At `VIS-VIS-00021` NAP reports 500 V against 750 V in OSM, and at `REP-CSC-00077` it is 400 V against 750 V, both with Volt-E equipment. For drivers of 800 V vehicles, the wrong classification can mean queues or charging below expected power at `REP-ABF-00035` and other sites in the batch.
- **Evidência:** hardware_800v: 554 total; CONT 253; REPSOL 82; Alpitronic HYC_50 176; Volt-E ST36STAT 83; VIS-VIS-00021 500 V vs 750 V.

### [MEDIUM] available_charging_power mistura kW e W em 18 registos (Sinal emergente)
*available_charging_power mixes kW and W in 18 records (Emerging signal)*

- **OPCs:** `CONT`, `ENBL`, `SEGM`, `EMEL`, `CEPS` · **Sites:** —
- **PT:** Dos 1428 registos de available_charging_power, 1410 estão abaixo de 1000 (leitura em kW) e 18 aparecem como ≥1000 (leitura em W), com o Continente a concentrar 1059 linhas e ainda ENBL (63), SEGM (58), EMEL (34) e CEPS (31). O briefing registou também tensões raras como 800250 V, 300000 V e 925 V, sem explicação física plausível. Estes casos pedem uma regra determinística de normalização de unidades e validação de tensão, para evitar comparações erradas de potência disponível.
- **EN:** Of 1428 available_charging_power records, 1410 are below 1000 (kW reading) and 18 appear as ≥1000 (W reading), with Continente holding 1059 rows plus ENBL (63), SEGM (58), EMEL (34) and CEPS (31). The briefing also recorded rare voltages such as 800250 V, 300000 V and 925 V, with no plausible physical explanation. These cases call for a deterministic unit-normalisation and voltage-validation rule to avoid wrong available-power comparisons.
- **Evidência:** long_tail.available_charging_power: 1428 rows, 1410 kW-like, 18 W-like ≥1000; CONT 1059; rare voltages 800250 V, 300000 V, 925 V.

### [MEDIUM] Postos rápidos sem autenticação bancária declarada: Galp Power 738/738 (Impacto no condutor)
*Fast sites without declared bank-card auth: Galp Power 738/738 (Driver impact)*

- **OPCs:** `GLPP`, `REPS`, `GLPG`, `MLTR`, `EMEL`, `ECOI`, `MOON`, `TRUE` · **Sites:** —
- **PT:** No long_tail, todos os 738 postos rápidos do Galp Power (`GLPP`) surgem sem autenticação bancária declarada, tal como 161/161 da REPSOL e 114/114 da GLPG. O padrão repete-se em MLTR (59/59), EMEL (18/18), ECOI (15/15), MOON (13/13) e TRUE (11/11). A ausência do campo pode significar apenas metadados em falta, mas para o condutor é um sinal de que pode não conseguir pagar sem app ou cartão do OPC.
- **EN:** In long_tail, all 738 Galp Power (`GLPP`) fast sites appear without declared bank-card authentication, as do 161/161 at REPSOL and 114/114 at GLPG. The pattern repeats at MLTR (59/59), EMEL (18/18), ECOI (15/15), MOON (13/13) and TRUE (11/11). The missing field may only mean incomplete metadata, but for drivers it signals they may not be able to pay without the OPC's app or card.
- **Evidência:** long_tail.fast_sites_no_bank_card_auth: GLPP 738/738, REPS 161/161, GLPG 114/114, MLTR 59/59, EMEL 18/18, ECOI 15/15, MOON 13/13, TRUE 11/11.

### [MEDIUM] Crescimento semanal vem sobretudo de 329 reativações, não de 56 estreias (Mudança na rede)
*Weekly growth comes mainly from 329 reactivations, not 56 new sites (Network shift)*

- **OPCs:** `CONT`, `MOTA`, `EDPC`, `FCTO`, `HORZ`, `PRIO` · **Sites:** `ODV-00067`
- **PT:** A rede ganhou 65 locais (+0,7%) e 144 pontos, mas o salto vem sobretudo de 329 locais reativados contra 56 novas estreias; saíram 2 locais. Lisboa lidera com 7 estreias e a maior abertura é `ODV-00067` (Odivelas, HORZ), com 4 pontos e 800 kW. O balanço sugere que a expansão semanal depende mais de recuperar postos inativos do que de novos projetos.
- **EN:** The network gained 65 sites (+0.7%) and 144 points, but the jump comes mainly from 329 reactivated sites versus 56 new openings; 2 sites left. Lisbon leads with 7 openings and the largest is `ODV-00067` (Odivelas, HORZ), with 4 points and 800 kW. The balance suggests weekly expansion depends more on recovering inactive sites than on new projects.
- **Evidência:** network_news: 56 new sites, 329 reactivated, 2 exited; net +65 sites (+0.7%), +144 points; ODV-00067 4 points 800 kW.
