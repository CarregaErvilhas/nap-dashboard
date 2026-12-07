# Destaques da semana — Postos PT (2026-12-07)

Snapshot: `2026-12-07T03:00:03.473Z` · Modelo: `opencode/deepseek-v4.1-flash-free`

## Resumo (PT)

A rede fechou a semana com +6 locais, mas o saldo esconde 341 reativações — as dez amostradas são todas da CONT — e 10 saídas, oito delas de um só OPC; ao mesmo tempo, 85% das tomadas da Telpark declaram potência acima do fisicamente possível.

## Summary (EN)

The network closed the week at +6 sites, but that net figure hides 341 reactivations — all ten sampled are CONT — and 10 exits, eight of them from a single operator; meanwhile 85% of Telpark's connectors declare power above what is physically possible.

## Insights

### [HIGH] Sobre-declaração de potência atinge 85% das tomadas da Telpark (Padrão sistémico)
*Power over-declaration hits 85% of Telpark's connectors (Systemic pattern)*

- **OPCs:** `EPKS`, `ATLA`, `GLPP` · **Sites:** `LSB-01482`, `CSC-00518`, `LGS-00013`
- **PT:** A regra `ohm_over` — potência declarada acima de 1,25 × tensão × corrente — soma 1675 tomadas em 22 OPCs, mas está muito longe de ser uniforme: 373 das 437 tomadas da `EPKS` (85,4%), 417 das 1392 da `ATLA` (30,0%) e 142 das 3502 da `GLPP` (4,1%). Os exemplos da `EPKS` apontam todos para o mesmo site, `LSB-01482` com 36 pontos, e os da `ATLA` repetem `CSC-00518`, o que sugere um valor de potência replicado por template no backend e não centenas de avarias distintas; na `GLPP` os exemplos já são sites diferentes (`LGS-00013`). Enquanto o NAP não distinguir potência por tomada, qualquer comparação de potência instalada mede o template do OPC, não o hardware.
- **EN:** The `ohm_over` rule — declared power above 1.25 × voltage × current — totals 1675 connectors across 22 OPCs, but it is far from uniform: 373 of `EPKS`'s 437 connectors (85.4%), 417 of `ATLA`'s 1392 (30.0%) and 142 of `GLPP`'s 3502 (4.1%). The `EPKS` examples all point to the same site, `LSB-01482` with 36 points, and the `ATLA` ones repeat `CSC-00518`, which suggests a power value replicated by a backend template rather than hundreds of separate faults; at `GLPP` the examples are already different sites (`LGS-00013`). Until the NAP distinguishes power per connector, any installed-power comparison measures the OPC's template, not the hardware.
- **Evidência:** `ohm_over` 1675 tomadas em 22 OPCs; `EPKS` 373/437 (85,4%); `ATLA` 417/1392 (30,0%); `GLPP` 142/3502 (4,1%); `LSB-01482` 36 pontos

### [HIGH] Erros de classe 800 V concentram-se num único modelo de 50 kW (Impacto no condutor)
*800 V class errors cluster around a single 50 kW model (Driver impact)*

- **OPCs:** `CONT`, `SEM_OPC`, `REPS`, `HORZ`, `MOTA`, `GLPG` · **Sites:** `REP-GRD-00012`, `MOT-MTJ-00008`, `HRZ-PBL-00017`, `GLG-AVR-00039`
- **PT:** Das 478 tomadas com classe de tensão DC errada, 164 (34,3%) estão em unidades Alpitronic HYC_50 — um carregador de 50 kW que não entrega 800 V —, 169 pertencem à `CONT` e 61 a sites sem operador no NAP (`SEM_OPC`). O erro corta nos dois sentidos: as amostras do briefing mostram 400 V no NAP contra 1000 V no OSM (`REP-GRD-00012`), 500 V contra 1000 V (`MOT-MTJ-00008`, `GLG-AVR-00039`) e 920 V contra 500 V (`HRZ-PBL-00017`). Para quem conduz um carro de 800 V, a classe mostrada no site pode prometer capacidade que o posto não tem ou esconder a que tem; a reconciliação tem de ser feita pelo modelo instalado.
- **EN:** Of the 478 connectors with the wrong DC voltage class, 164 (34.3%) sit in Alpitronic HYC_50 units — a 50 kW charger that cannot deliver 800 V —, 169 belong to `CONT` and 61 to sites with no operator in the NAP (`SEM_OPC`). The error cuts both ways: the briefing samples show 400 V in the NAP against 1000 V in OSM (`REP-GRD-00012`), 500 V against 1000 V (`MOT-MTJ-00008`, `GLG-AVR-00039`) and 920 V against 500 V (`HRZ-PBL-00017`). For an 800 V car driver, the class shown on the site can promise capacity the post lacks or hide the capacity it has; reconciliation must go through the installed model.
- **Evidência:** 478 tomadas com classe errada; 164 Alpitronic HYC_50 (34,3%); `CONT` 169; `SEM_OPC` 61; NAP 400/500/920 V contra OSM 1000/1000/500 V

### [HIGH] O saldo de +6 locais esconde 341 reativações e um lote de saídas (Mudança na rede)
*The +6 site balance hides 341 reactivations and one exit batch (Network shift)*

- **OPCs:** `CONT`, `HIGH`, `HORZ` · **Sites:** `0002PL0014`, `0002PR0022`, `0210PR0004`, `0247PR0003`, `CSC-00581`, `3194PR0003`
- **PT:** O balanço publicado é de +6 locais e +23 pontos, mas vem de 11 estreias, 341 reativações e 10 saídas — mais de 350 mudanças de estado para um saldo de seis. As dez reativações listadas são todas da `CONT` (`0002PL0014`, `0002PR0022`, `0210PR0004`, `0247PR0003`), o que sugere uma republicação em massa do inventário e não 341 reaberturas físicas; em sentido oposto, 8 das 10 saídas são postos `HIGH` de Vila Nova de Gaia, cinco deles de 7,4 kW. Como o bloco `wow` do briefing não traz comparação entidade-a-entidade esta semana (sem snapshot anterior), a leitura correta é de rotatividade de publicação, não de crescimento da rede; a estreia de maior dimensão é `CSC-00581` (HORZ, 4 pontos, 400 kW).
- **EN:** The published balance is +6 sites and +23 points, but it comes from 11 openings, 341 reactivations and 10 exits — more than 350 state changes for a net of six. All ten listed reactivations are `CONT` (`0002PL0014`, `0002PR0022`, `0210PR0004`, `0247PR0003`), which suggests a bulk inventory republish rather than 341 physical reopenings; in the opposite direction, 8 of the 10 exits are `HIGH` sites in Vila Nova de Gaia, five of them at 7.4 kW. Because the briefing's `wow` block has no entity-to-entity comparison this week (no previous snapshot), the right reading is publication churn, not network growth; the largest opening is `CSC-00581` (HORZ, 4 points, 400 kW).
- **Evidência:** 11 estreias, 341 reativações, 10 saídas, saldo +6 locais/+23 pontos; 10/10 reativações listadas `CONT`; 8/10 saídas `HIGH` em Gaia

### [HIGH] 398 postos a funcionar no OSM não existem no inventário NAP (Impacto no condutor)
*398 sites live on OSM are missing from the NAP inventory (Driver impact)*

- **OPCs:** — · **Sites:** —
- **PT:** O cruzamento OSM–NAP encontra 398 locais de carga em funcionamento sem correspondência no inventário oficial, e apenas 18 (4,5%) trazem uma referência MOBI.E que permita reconciliá-los automaticamente. O padrão não é aleatório: domina o retalho automóvel — Porsche (20), Nissan (11), Renault (9), Seeligg (11) e Caetano Baviera (5) — e há ainda seis locais Continente e cinco Orbitur. São pontos reais que quem planeie por NAP, ou pelo Postos PT (que assenta nele), simplesmente não vê; a ação útil é reconciliar por operador e por referência MOBI.E, começando pelos stands, onde a cobertura declarada é mais fraca e a maioria dos casos não tem qualquer referência que os ligue ao NAP.
- **EN:** Cross-referencing OSM and the NAP finds 398 charging sites in operation with no match in the official inventory, and only 18 (4.5%) carry a MOBI.E reference that would allow automatic reconciliation. The pattern is not random: car dealerships dominate — Porsche (20), Nissan (11), Renault (9), Seeligg (11) and Caetano Baviera (5) — plus six Continente sites and five Orbitur sites. These are real points that anyone planning from the NAP, or from Postos PT (which is built on it), simply does not see; the useful action is to reconcile per operator and per MOBI.E reference, starting with dealerships, where declared coverage is weakest and most cases have no reference linking them to the NAP.
- **Evidência:** 398 locais em falta no NAP; 18 com referência MOBI.E (4,5%); Porsche 20, Nissan 11, Seeligg 11, Renault 9, Continente 6, Orbitur 5

### [MEDIUM] Potência em kW e W na mesma coluna e tensões de 800250 V por tratar (Sinal emergente)
*kW and W mixed in one column, and 800250 V still unhandled (Emerging signal)*

- **OPCs:** `HORZ`, `CEPS`, `SEGM`, `ENBL` · **Sites:** `ASL-00037`, `VCT-00079`
- **PT:** O campo `available_charging_power` tem 338 linhas, das quais 320 parecem kW (abaixo de 1000) e 18 parecem W (1000 ou mais): a mesma coluna publicada em duas unidades — 56 linhas da `SEGM` e 53 da `ENBL`. Em paralelo, a lista de tensões raras ainda contém 800250 V (1 tomada), 300000 V (2) e 925 V (2), resíduos de parsing; a regra `voltage_impossible` (>1500 V) apanha apenas 3 tomadas em 2 OPCs, entre elas `ASL-00037` (HORZ) e `VCT-00079` (CEPS), mas deixa passar 925 V e 720 V. Normalizar a potência para W na ingestão e alargar a regra a valores fora de qualquer tensão AC/DC plausível — em vez de confiar só no limiar dos 1500 V — resolve os dois casos com a mesma verificação.
- **EN:** The `available_charging_power` field has 338 rows, of which 320 look like kW (below 1000) and 18 look like W (1000 or more): the same column published in two units — 56 rows from `SEGM` and 53 from `ENBL`. In parallel, the rare-voltage list still contains 800250 V (1 connector), 300000 V (2) and 925 V (2), all parsing leftovers; the `voltage_impossible` rule (>1500 V) catches only 3 connectors across 2 OPCs, including `ASL-00037` (HORZ) and `VCT-00079` (CEPS), but lets 925 V and 720 V through. Normalising power to W at ingest and widening the rule to values outside any plausible AC/DC voltage — instead of relying on the 1500 V threshold alone — fixes both cases with one check.
- **Evidência:** 338 linhas: 320 kW-like <1000, 18 W-like >=1000; tensões raras 800250 V, 300000 V, 925 V, 720 V; `voltage_impossible` 3 tomadas/2 OPCs

### [MEDIUM] 162 tomadas da WOWPLUG oscilam de estado e inflacionam as avarias (Mudança na rede)
*162 WOWPLUG connectors flap between states and inflate outages (Network shift)*

- **OPCs:** `TRUE`, `GLPP`, `EMEL` · **Sites:** `CSC-00343`, `LSB-01413`, `SJM-00041`
- **PT:** A `TRUE` (WOWPLUG) tem 162 tomadas em estado desconhecido intermitente num universo de 1577, e a `GLPP` (Galp Power OPC) 153 em 3253; a `EMEL` aparece com 66,7% da janela congelada, embora em apenas 6 pontos. Isto cruza-se com `prolonged_outage`, que soma 539 postos em 51 OPCs — incluindo `CSC-00343`, `LSB-01413` e `SJM-00041` no caso da `TRUE` —, e com a fiabilidade do AmpereArchive, onde a mediana de reparação da Cascais Próxima chega a 1590 minutos em 11 casos fechados. Antes de marcar um posto como avariado, o site devia distinguir ausência de telemetria de posto fora de serviço: sem isso, o estado em direto penaliza OPCs com integração fraca e não necessariamente com postos parados.
- **EN:** `TRUE` (WOWPLUG) has 162 connectors in an intermittent unknown state out of 1577, and `GLPP` (Galp Power OPC) 153 out of 3253; `EMEL` shows 66.7% of the window frozen, though on only 6 points. This overlaps `prolonged_outage`, which totals 539 sites across 51 OPCs — including `CSC-00343`, `LSB-01413` and `SJM-00041` at `TRUE` —, and AmpereArchive reliability, where Cascais Próxima's median repair time reaches 1590 minutes over 11 closed cases. Before flagging a site as broken, the site should distinguish missing telemetry from a site out of service: without that, live status penalises OPCs with weak integration rather than sites that are actually down.
- **Evidência:** `TRUE` 162/1577 flappers; `GLPP` 153/3253; `EMEL` 66,7% congelado (6 pontos); `prolonged_outage` 539 postos/51 OPCs; Cascais Próxima mediana 1590 min
