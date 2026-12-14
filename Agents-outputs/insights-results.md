# Destaques da semana — Postos PT (2026-12-14)

Snapshot: `2026-12-14T03:00:03.632Z` · Modelo: `opencode/deepseek-v4.1-flash-free`

## Resumo (PT)

A semana ficou marcada pela reativação em massa de locais do Continente, que regressaram com metadados incompletos, e pela correção de 103 casos de `ohm_over` na Galp Power. Mesmo assim, metade dos `ohm_over` da rede continua concentrada em apenas dois OPCs.

## Summary (EN)

The week was defined by Continente's mass reactivation of sites, which came back with incomplete metadata, and by Galp Power's fix of 103 `ohm_over` cases. Even so, half of the network's `ohm_over` remains concentrated in just two OPCs.

## Insights

### [HIGH] Reativação em massa do Continente trouxe 143 pontos sem operador declarado (Mudança na rede)
*Continente's mass reactivation brought back 143 points with no declared operator (Network shift)*

- **OPCs:** `CONT` · **Sites:** `0001PR0032`, `0002PR0023`, `0004PR0010`
- **PT:** A rede ganhou 307 locais reativados esta semana e o Continente explica a maior subida: +501 pontos suspensos e +136 importantes, com `0001PR0032` e `0002PR0023` entre os exemplos. O lote não veio limpo — `missing_operator` passou de 0 para 143 e `usage_missing` subiu 301, para 1239, no mesmo OPC. Isto aponta para um backfill incompleto na reativação e não para 143 postos novos sem dono, pelo que os 585 locais e 1239 pontos do CONT devem ser reauditados antes de tomar as contagens como definitivas.
- **EN:** The network gained 307 reactivated sites this week and Continente drives the largest increase: +501 suspended and +136 important points, with `0001PR0032` and `0002PR0023` among the examples. The batch did not come back clean — `missing_operator` went from 0 to 143 and `usage_missing` rose by 301, to 1239, in the same OPC. That points to an incomplete backfill during reactivation rather than 143 new ownerless sites, so CONT's 585 sites and 1239 points should be re-audited before the counts are taken as final.
- **Evidência:** 307 locais reativados; CONT: sus 1199→1700 (+501), imp 284→420 (+136), missing_operator 0→143, usage_missing 938→1239 (+301).

### [HIGH] Galp Power cortou 103 casos de `ohm_over` e explica sozinho a melhoria da rede (Evolução semanal)
*Galp Power cut 103 `ohm_over` cases and single-handedly explains the network's improvement (Week-over-week)*

- **OPCs:** `GLPP` · **Sites:** `LGS-00013`
- **PT:** O `ohm_over` caiu 91 casos na rede esta semana, mas 103 dessa descida vêm apenas do Galp Power OPC (142 para 39); sem ele, o indicador teria subido 12. A limpeza arrastou também `name_fragmentation` (-11) e `mode_connector` (10 para 4), e os pontos importantes caíram de 149 para 45. Restam 39 casos e o `usage_missing` subiu 18, para 158, pelo que o modelo de correção merece ser replicado e a cauda fechada.
- **EN:** `ohm_over` fell by 91 cases across the network this week, but 103 of that drop comes from Galp Power OPC alone (142 to 39); without it, the indicator would have risen by 12. The cleanup also pulled down `name_fragmentation` (-11) and `mode_connector` (10 to 4), and important points fell from 149 to 45. There are still 39 cases left and `usage_missing` rose by 18, to 158, so the fix is worth replicating and the tail worth closing.
- **Evidência:** GLPP: ohm_over 142→39 (-103); rede 1675→1584 (-91); restantes OPCs +12; imp 149→45.

### [HIGH] Dois OPCs concentram metade de todos os `ohm_over` da rede (Padrão sistémico)
*Two OPCs account for half of all `ohm_over` cases in the network (Systemic pattern)*

- **OPCs:** `EPKS`, `ATLA` · **Sites:** `LSB-01482`, `CSC-00518`
- **PT:** A Telpark tem 373 de 442 pontos em `ohm_over` (84%) e a Atlante 417 de 1392 (30%), somando 790 dos 1584 casos da rede. A taxa é cerca de 4 a 11 vezes a média nacional e acompanha o tamanho dos sites, como os 36 pontos de `LSB-01482`, o que sugere potência declarada por posto em vez de por tomada. Corrigir a convenção na origem destes dois OPCs limpa metade do indicador sem tocar em hardware.
- **EN:** Telpark has 373 of 442 points in `ohm_over` (84%) and Atlante 417 of 1392 (30%), together 790 of the network's 1584 cases. That rate is about 4 to 11 times the national average and follows site size, such as the 36 points at `LSB-01482`, suggesting power declared per post rather than per socket. Fixing the convention at the source for these two OPCs clears half of the indicator without touching hardware.
- **Evidência:** EPKS 373/442 (84%); ATLA 417/1392 (30%); 790/1584 = 50% do total; média da rede 1584/19990 pontos (7,9%).

### [HIGH] 476 pontos com classe de 800 V errada, 170 deles em carregadores Alpitronic HYC_50 (Impacto no condutor)
*476 points with the wrong 800 V class, 170 of them on Alpitronic HYC_50 chargers (Driver impact)*

- **OPCs:** `CONT`, `ATLA`, `REPS`, `GLPP`, `EDPC` · **Sites:** `0001PR0035`, `AVR-00111`
- **PT:** A classe de 800 V está errada em 476 pontos; o Continente pesa 229 e o modelo Alpitronic HYC_50, sozinho, 170. Os restantes concentram-se na Atlante (40), Repsol (35), Galp Power (30) e EDP Comercial (27), com casos de tensão NAP de 400–500 V contra 1000 V no OSM. Para quem filtra HPC por compatibilidade de 800 V isto esconde postos aptos, e um mapa por modelo, começando pelo HYC_50, resolve 36% dos casos.
- **EN:** The 800 V class is wrong on 476 points; Continente accounts for 229 and the Alpitronic HYC_50 model alone for 170. The rest are concentrated in Atlante (40), Repsol (35), Galp Power (30) and EDP Comercial (27), with cases where NAP tension is 400–500 V against 1000 V in OSM. For anyone filtering HPC by 800 V compatibility this hides capable sites, and a per-model map starting with the HYC_50 fixes 36% of the cases.
- **Evidência:** 476 casos; CONT 229 (48%); Alpitronic HYC_50 170 (36%); ATLA 40, REPS 35, GLPP 30, EDPC 27.

### [MEDIUM] `available_charging_power` mistura kW e W e acompanha tensões impossíveis (Sinal emergente)
*`available_charging_power` mixes kW and W and comes with impossible tensions (Emerging signal)*

- **OPCs:** `ENBL`, `SEGM`, `CEPS`, `ECOI`, `EMEL` · **Sites:** —
- **PT:** Em 350 registos, 332 parecem estar em kW e 18 na ordem dos W (≥1000), com ENBL (61), SEGM (56), CEPS (31), ECOI (29) e EMEL (28) à frente. A mesma confusão de unidades aparece em tensões raras como 800250 V (1 caso) e 300000 V (2), impossíveis num posto real. É um sinal claro para uma regra determinística de normalização antes de qualquer ranking de potência ou de tensão.
- **EN:** Of 350 records, 332 appear to be in kW and 18 in the W range (≥1000), led by ENBL (61), SEGM (56), CEPS (31), ECOI (29) and EMEL (28). The same unit confusion shows up in rare tensions such as 800250 V (1 case) and 300000 V (2), impossible in a real charger. That is a clear signal for a deterministic normalisation rule before any power or tension ranking.
- **Evidência:** 350 registos; 332 <1000 (kW) e 18 ≥1000 (W); picos de 800250 V (1) e 300000 V (2).

### [MEDIUM] Todos os postos rápidos de oito OPCs aparecem sem autenticação bancária declarada (Sinal emergente)
*Every fast site of eight OPCs appears without declared card authentication (Emerging signal)*

- **OPCs:** `GLPP`, `REPS`, `GLPG`, `MLTR`, `EMEL`, `MOON`, `ECOI`, `TRUE` · **Sites:** —
- **PT:** O briefing mostra 724 de 724 sites rápidos da Galp Power sem cartão declarado, 156 de 156 na Repsol, 110 de 110 na Galpgeste e 59 de 59 na Mobiletric, num total de mais de mil postos. Uma ausência de 100% em redes tão distintas é mais provável ser campo por publicar do que uma limitação real do serviço. Confirmar `authentication` e `payment` no NAP evita que filtros de cartão excluam postos que na prática o aceitam.
- **EN:** The brief shows 724 of 724 Galp Power fast sites without a declared card, 156 of 156 at Repsol, 110 of 110 at Galpgeste and 59 of 59 at Mobiletric, more than a thousand sites in total. A 100% absence across such different networks is more likely an unpublished field than a real service limitation. Confirming `authentication` and `payment` in NAP prevents card filters from excluding sites that in practice accept one.
- **Evidência:** GLPP 724/724; REPS 156/156; GLPG 110/110; MLTR 59/59; também EMEL 18, MOON 16, ECOI 15 e TRUE 11, todos sem cartão declarado.
