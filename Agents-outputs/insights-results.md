# Destaques da semana — Postos PT (2026-12-21)

Snapshot: `2026-12-21T03:00:03.754Z` · Modelo: `opencode/deepseek-v4.1-flash-free`

## Resumo (PT)

A semana fechou com +29 locais e +107 tomadas, mas o maior movimento foi de limpeza: o Modelo Continente cortou 1082 casos de usage_missing e a rede só perdeu 982. As correções de tensão não eliminaram anomalias — deslocaram-nas para ohm_under (+160) e para a classe 800 V (+78), concentrada em dois modelos de hardware.

## Summary (EN)

The week closed with +29 sites and +107 connectors, but the bigger move was cleanup: Modelo Continente cleared 1082 usage_missing cases while the whole network dropped only 982. Voltage fixes did not remove anomalies — they moved them into ohm_under (+160) and the 800 V class (+78), concentrated in two hardware models.

## Insights

### [HIGH] Classe 800 V errada segue o modelo de hardware, não o local (Padrão sistémico)
*Wrong 800 V class follows the hardware model, not the site (Systemic pattern)*

- **OPCs:** `CONT`, `REPS`, `ATLA` · **Sites:** `VIS-VIS-00021`, `REP-GRD-00012`, `REP-PRG-00002`
- **PT:** Das 554 tomadas com classe 800 V errada, 256 (46%) pertencem a apenas dois modelos: Alpitronic HYC_50 (174) e Volt-E ST36STAT (82). O erro acompanha o operador — Modelo Continente 247, REPSOL 82, Atlante 53 — e não o posto: em `VIS-VIS-00021` o NAP declara 500 V, o OSM 750 V e o hardware é Volt-E ST36STAT; em `REP-GRD-00012` e `REP-PRG-00002` o OSM indica 920 V com hardware por identificar. Ou seja, a classe parece inferida de tensões do OSM fora das gamas 400/500/800, não do modelo instalado. Ação: derivar a classe do modelo de hardware e normalizar 750/920 V antes de a regra disparar.
- **EN:** Of the 554 connectors with a wrong 800 V class, 256 (46%) belong to just two models: Alpitronic HYC_50 (174) and Volt-E ST36STAT (82). The error tracks the operator — Modelo Continente 247, REPSOL 82, Atlante 53 — not the site: at `VIS-VIS-00021` NAP declares 500 V, OSM 750 V and the hardware is Volt-E ST36STAT; at `REP-GRD-00012` and `REP-PRG-00002` OSM says 920 V with hardware unidentified. The class looks inferred from out-of-range OSM voltages, not from the installed model. Action: derive the class from the hardware model and normalise 750/920 V before the rule fires.
- **Evidência:** 554 tomadas em classe 800 V errada; Alpitronic HYC_50 174 + Volt-E ST36STAT 82 = 256; CONT 247 · REPS 82

### [HIGH] As correções de tensão deslocaram o erro em vez de o eliminar (Evolução semanal)
*Voltage corrections moved the error instead of removing it (Week-over-week)*

- **OPCs:** `GLPP`, `HORZ`, `REPS`, `ATLA` · **Sites:** `EVR-80003`, `PMS-00003`, `ABF-00035`
- **PT:** A regra dc_voltage_diff caiu 485 no total (2439 para 1954), mas ohm_under subiu 160 (3761 para 3921) e dc_800v_class subiu 78 (476 para 554). O padrão repete-se por OPC: Galp Power OPC perde 101 em dc_voltage_diff e ganha 66 em ohm_under, Powerdot perde 179 e ganha 14, REPSOL perde 35 e ganha 41 na classe 800 V. Em Galp Power OPC a correção cobre só cerca de 18% dos 568 casos anteriores (467 continuam), pelo que a descida não é limpeza: é a anomalia a mudar de regra. Ação: validar cada correção contra o valor físico do modelo antes de fechar o caso.
- **EN:** The dc_voltage_diff rule fell by 485 overall (2439 to 1954), but ohm_under rose by 160 (3761 to 3921) and dc_800v_class rose by 78 (476 to 554). The pattern repeats per OPC: Galp Power OPC loses 101 in dc_voltage_diff and gains 66 in ohm_under, Powerdot loses 179 and gains 14, REPSOL loses 35 and gains 41 in the 800 V class. At Galp Power OPC the correction covers only about 18% of the previous 568 cases (467 remain), so the drop is not cleanup: the anomaly is switching rule. Action: check every correction against the model's physical rating before closing the case.
- **Evidência:** dc_voltage_diff -485 (2439→1954) vs ohm_under +160 e dc_800v_class +78; GLPP -101/+66

### [HIGH] Modelo Continente fechou 1082 casos de usage_missing, mas a rede só perdeu 982 (Evolução semanal)
*Modelo Continente closed 1082 usage_missing cases, but the network only lost 982 (Week-over-week)*

- **OPCs:** `CONT` · **Sites:** `E071PL0001`, `0001PR0013`
- **PT:** O Modelo Continente fechou 1082 casos de usage_missing (157 restantes) e baixou 777 itens suspeitos, mas a rede só perdeu 982 nessa regra: os restantes operadores acrescentaram cerca de 100. No mesmo OPC, outside_pt caiu de 36 para 1 (único caso `E071PL0001`) e prolonged_outage de 61 para 23. O ganho é real mas estreito: continuam 352 ohm_over em 1218 tomadas, 247 casos de classe 800 V e 60 vi_nonpositive (como `0001PR0013`), e entraram 64 locais novos. Ação: repetir o tratamento em ohm_over e vi_nonpositive antes de dar o OPC por limpo.
- **EN:** Modelo Continente closed 1082 usage_missing cases (157 left) and cut 777 suspect items, but the network lost only 982 on that rule: the other operators added about 100. Within the same OPC, outside_pt fell from 36 to 1 (the single case `E071PL0001`) and prolonged_outage from 61 to 23. The gain is real but narrow: 352 ohm_over remain across 1218 connectors, plus 247 800 V class cases and 60 vi_nonpositive (such as `0001PR0013`), while 64 new sites came in. Action: repeat the same treatment on ohm_over and vi_nonpositive before calling the OPC clean.
- **Evidência:** usage_missing CONT 1239→157 (-1082) vs rede -982; sus -777; outside_pt 36→1; 352 ohm_over

### [MEDIUM] A rede cresceu +29 locais e parte dos erros novos é só o lote a entrar (Mudança na rede)
*The network grew by 29 sites and some new errors are just the incoming batch (Network shift)*

- **OPCs:** `TSLA`, `CONT` · **Sites:** `5d5e47d0-3f5c-41c7-ba6d-d1abae061aba`, `eddf8de0-ea2f-4d4a-90d4-f0e5639662a1`
- **PT:** A rede registou 64 estreias, 331 reativações e 65 saídas, fechando com +29 locais (0,3%) e +107 tomadas, e Lisboa somou 7 estreias. A maior entrada é `5d5e47d0-3f5c-41c7-ba6d-d1abae061aba` (Rio Tinto, TSLA) com 15 pontos e 3750 kW, ou seja 250 kW por ponto. Isso explica o salto de 56 itens suspeitos na Tesla com exatamente +27 em dc_voltage_diff, ohm_under e usage_missing: são pontos novos a entrar sem metadados preenchidos, não postos a degradar. Ação: marcar nos relatórios os erros que nascem com lote novo (como `eddf8de0-ea2f-4d4a-90d4-f0e5639662a1`, 40 pontos) para não os confundir com regressões.
- **EN:** The network logged 64 launches, 331 reactivations and 65 exits, closing at +29 sites (0.3%) and +107 connectors, with Lisbon adding 7 launches. The largest entry is `5d5e47d0-3f5c-41c7-ba6d-d1abae061aba` (Rio Tinto, TSLA) with 15 points and 3750 kW, i.e. 250 kW per point. That explains Tesla's jump of 56 suspect items with exactly +27 in dc_voltage_diff, ohm_under and usage_missing: these are new points entering without metadata, not chargers degrading. Action: flag errors born with a new batch (such as `eddf8de0-ea2f-4d4a-90d4-f0e5639662a1`, 40 points) so they are not read as regressions.
- **Evidência:** 64 estreias + 331 reativações − 65 saídas → +29 locais/+107 tomadas; TSLA +27 nas três regras

### [HIGH] Disponibilidade pouco fiável: flapping na Galp e amostras de 5 a 8 pontos (Impacto no condutor)
*Unreliable uptime: Galp flapping and 5-to-8-point samples (Driver impact)*

- **OPCs:** `GLPP`, `GLPG`, `EMEL` · **Sites:** —
- **PT:** Com 594 de 672 horas observadas (804 falhas e 78 h em falta), a disponibilidade só é comparável em operadores com muitos pontos: EPOCH, Galp Gest e Goldenergy surgem a 100% em baixo com 5, 6 e 8 pontos, e a EMEL a 66,7% com 6 pontos — amostras pequenas demais para ranking. O sinal robusto é o flapping: Galp Power OPC tem 130 pontos a oscilar entre estados em 3291 (3,9%) e Galpgeste 29 em 298 (9,7%), o que inflaciona leituras de indisponibilidade em quem tem volume. Do outro lado, a GREEN CHARGE tem mediana de reparação de 10182 minutos (cerca de 7 dias) mas apenas 6 casos fechados. Ação: publicar disponibilidade com n mínimo e separar flapping de avaria real.
- **EN:** With 594 of 672 hours observed (804 gaps, 78 h missing), uptime is only comparable for operators with many points: EPOCH, Galp Gest and Goldenergy show 100% down on 5, 6 and 8 points, and EMEL 66.7% on 6 points — samples too small to rank. The robust signal is flapping: Galp Power OPC has 130 points oscillating between states out of 3291 (3.9%) and Galpgeste 29 out of 298 (9.7%), which inflates downtime readings for the largest fleets. On the other side, GREEN CHARGE has a median repair time of 10182 minutes (about 7 days) but only 6 closed cases. Action: publish uptime with a minimum n and separate flapping from real faults.
- **Evidência:** 594,1/671,9 h observadas; GLPP 130/3291 flappers; GREEN CHARGE mediana 10182 min (6 fechados)

### [MEDIUM] Campos declarados sem validação: 1119 postos rápidos "sem cartão" e potências em W (Sinal emergente)
*Unvalidated declared fields: 1119 fast sites "without card" and power in W (Emerging signal)*

- **OPCs:** `GLPP`, `REPS`, `GLPG`, `MLTR`, `EMEL`, `ECOI`, `MOON`, `TRUE`, `CONT` · **Sites:** —
- **PT:** Em oito OPCs, 100% dos postos rápidos aparecem sem autenticação por cartão declarada: 729/729 na Galp Power OPC, 161/161 na REPSOL, 113/113 na Galpgeste, 59/59 na Mobiletric, num total de 1119. Uma taxa de 100% em todos é sinal de campo por preencher, não de ausência real de cartão, pelo que não deve ser publicada como facto. O mesmo defeito de validação aparece noutros campos: 18 de 1409 linhas de potência estão em W (>=1000), há tensões declaradas de 800250 V e 300000 V, e 45 casos de dc_placeholder_v em 7 OPCs. Ação: regras de plausibilidade (potência < 1000 kW, tensão em {400, 500, 800}, cartão obrigatório em posto rápido) para separar "não declarado" de "não tem".
- **EN:** In eight OPCs, 100% of fast sites appear without declared card authentication: 729/729 at Galp Power OPC, 161/161 at REPSOL, 113/113 at Galpgeste, 59/59 at Mobiletric, 1119 in total. A 100% rate across all of them means the field is unfilled, not that cards are really unsupported, so it must not be published as fact. The same validation gap shows elsewhere: 18 of 1409 power rows are in W (>=1000), declared voltages of 800250 V and 300000 V exist, and there are 45 dc_placeholder_v cases across 7 OPCs. Action: plausibility rules (power < 1000 kW, voltage in {400, 500, 800}, card required at fast sites) to separate "not declared" from "not supported".
- **Evidência:** 1119/1119 postos rápidos sem cartão declarado (8 OPCs); 18/1409 potências em W; 45 dc_placeholder_v
