# Erros reportáveis (dados NAP / MOBI.E / DGEG)

## 1. Tensão / corrente / potência inconsistentes (NAP estático)
27,4% das tomadas (5.548/20.215) têm potência declarada que não bate com V×I (&gt;25% de diferença). Destas, 1.541 (7,6%) declaram potência acima da capacidade elétrica (fisicamente impossível), ex. 1200 V × 600 A = 720 kW declarados como 200 kW. Valores suspeitos no dataset: tensões de 1200 V e 3600 V, correntes de 600 A.

## 2. Potência NAP vs MOBI.E em contradição (sem dados)
O MOBI.Data publica a potência máxima do posto repetida em todas as tomadas, por isso deixou de haver uma potência por tomada para comparar com o NAP.

## 3. Estado duplicado / contraditório no feed dinâmico
Nenhum ponto repetido dentro do mesmo site. Ids de ponto reutilizados entre sites: 75 ids (ex. `160`) identificam 150 pontos distintos em sites diferentes, no estático e no dinâmico. O id só é único dentro do site.

## 4. Fragmentação de nomes de operadores (NAP)
A mesma entidade legal com múltiplas grafias (21 operadores afetados): Galp (Galp Power / Galpgeste / Galp Gest), Atlante (6 variantes), Iberdrola (3), REPSOL (maiúsculas/minúsculas). Torna a agregação por operador frágil.

## 4b. Locais sem operador (NAP estático)
172 locais (1,9%) publicados sem o elemento &lt;operator&gt;. Operador deduzido pelo código no id EVSE das tomadas em 172 (Modelo Continente Hipermercados, S.A.: 172): o site, o modelo da rede e quem o lê mostram esse operador, mas o NAP continua sem o publicar.

## 5. NUTS apenas nível 1
Só NUTS1 (PT1/PT2/PT3) no estático; sem NUTS2/NUTS3, que o esquema DATEX II suporta e o enquadramento AFIR/INSPIRE prevê.

## 6. usage_type em falta
1.924 tomadas (9,5%) sem tipo de utilização.

## 7. Ids de tomada (EVSE) MOBI.E inconsistentes
918 tomadas com ids só numéricos ('97', '98'…), fora de qualquer formato; mistura de formatos com e sem prefixo PT-/operador e com e sem zero à esquerda no número da tomada.

## 8. Tensões placeholder, em falta ou impossíveis e falso trifásico (NAP estático)
45 tomadas DC declaram 750 V ou 600 V, valores de reserva da era CHAdeMO; 22 tomadas declaradas mode3AC3p têm tensão monofásica e menos de 11 kW, quando um trifásico real tem pelo menos 12 kW. Os próprios operadores já assinalaram ambas as classes como erro no tracker PCVE (171 e 199 linhas). Mais 62 tomadas DC sem tensão declarada e 3 acima de 1500 V, o limite da baixa tensão em DC. Lista por tomada em errors.md, secções 8a a 8d.

## 9. Preços anómalos
Taxa fixa até 2,50 €/carga; no NAP dinâmico pricePerChargingTime até 1,54 €/min (12 pontos &gt;1 €/min, provável erro de unidade €/min vs €/hora); energia a 0 €/kWh combinada com taxa fixa &gt;0 em 1.949 pontos (suspeito de dados incompletos).

## 10. Pontos 'removed' ainda no inventário estático
0 pontos (0%) marcados 'removed' no dinâmico continuam listados como infraestrutura ativa no estático.

## 11. Localização: coordenadas vs concelho
Verificação contra os limites oficiais de concelho (CAOP + spot-check Nominatim): 72 sites (0,8%) têm coordenadas fora do concelho implicado pelo código do site_id (formato operador-código-nº, código = concelho). Os códigos são de concelho, não de distrito (ex. PLM = Palmela, BRR = Barreiro). As subsecções 11a/11b abaixo são geradas por scripts/concelho_check.py.

## 12. Dúvidas da comunidade OSM/umap (cross-check externo)
O mapa "Caça aos Postos de Carregamento" (umap, OSM) lista pontos onde a comunidade não confirma a existência/localização de carregadores; vários "nada no local" ficam a ≤500 m de sites listados como ativos no NAP. Lista completa e operadores divergentes no mapa OSM v2.1 em data/osm_umap_findings.md (gerado por scripts/osm_umap.py).

### 8a. [ALTO] Tensões placeholder (750 V / 600 V) em conectores DC (45)

| severidade | point_id | evidência |
|---|---|---|
| ALTO | `BCL-00020-01` | BCL-00020 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `PLM-00011-02` | PLM-00011 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `GRD-00019-02` | GRD-00019 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `SAT-00002-01` | SAT-00002 / chademo: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `SAT-00002-02` | SAT-00002 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VNP-00002-01` | VNP-00002 / chademo: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VNP-00002-02` | VNP-00002 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `TNV-00008-02` | TNV-00008 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `ODV-00012-02` | ODV-00012 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `AVR-00046-02` | AVR-00046 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `BNV-00008-01` | BNV-00008 / chademo: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `BNV-00008-02` | BNV-00008 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `LSB-00651-01` | LSB-00651 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VIS-00087-02` | VIS-00087 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VNF-00041-02` | VNF-00041 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `AMD-00095-01` | AMD-00095 / chademo: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `AMD-00095-02` | AMD-00095 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `AMD-00096-01` | AMD-00096 / chademo: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `AMD-00096-02` | AMD-00096 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `ARC-00006-01` | ARC-00006 / chademo: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `ARC-00006-02` | ARC-00006 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `OER-00192-02` | OER-00192 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `PTG-00021-02` | PTG-00021 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `BGC-00017-01` | BGC-00017 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `BGC-00017-02` | BGC-00017 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `BGC-00018-01` | BGC-00018 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `BGC-00018-02` | BGC-00018 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `BRG-00118-02` | BRG-00118 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `TRF-00016-02` | TRF-00016 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `AMD-00104-01` | AMD-00104 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VVR-00004-01` | VVR-00004 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VVR-00004-02` | VVR-00004 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VVR-00005-01` | VVR-00005 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `VVR-00005-02` | VVR-00005 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `TND-00011-01` | TND-00011 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `TND-00011-02` | TND-00011 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `TND-00012-01` | TND-00012 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `TND-00012-02` | TND-00012 / iec62196T2COMBO: 600 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `ALD-00012-02` | ALD-00012 / iec62196T2COMBO: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |
| ALTO | `SNT-00187-01` | SNT-00187 / chademo: 750 V (classe histórica no tracker: 171 linhas 750→500 V) |

_(+5 linhas em `data/nap_static_findings.csv`)_

### 8b. [MÉDIO] Pontos declarados trifásicos sem potência trifásica (22)

| severidade | point_id | evidência |
|---|---|---|
| MÉDIO | `RMZ-00004-02` | RMZ-00004 / ECOI: 7400 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `LSB-00273-1` | LSB-00273 / CIRC: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `PVL-00005-1` | PVL-00005 / EVCE: 3700 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `ALR-80001-01` | ALR-80001 / ATLA: 8000 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `ALR-80001-02` | ALR-80001 / ATLA: 8000 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `EPS-90001-01` | EPS-90001 / EDPC: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `EPS-90001-02` | EPS-90001 / EDPC: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `LSB-00954-01` | LSB-00954 / GLPP: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `LSB-00954-02` | LSB-00954 / GLPP: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `LSB-00955-01` | LSB-00955 / GLPP: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `LSB-00955-02` | LSB-00955 / GLPP: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `LSB-00956-01` | LSB-00956 / GLPP: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `LSB-00956-02` | LSB-00956 / GLPP: 3700 W a 240 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `CSC-00511-01` | CSC-00511 / ATLA: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `CSC-00511-02` | CSC-00511 / ATLA: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `CSC-00512-01` | CSC-00512 / EDPC: 3700 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `CSC-00513-01` | CSC-00513 / EDPC: 3700 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `CSC-00519-01` | CSC-00519 / ATLA: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `CSC-00519-02` | CSC-00519 / ATLA: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `PRT-00364-1` | PRT-00364 / EVIO: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `PRT-00365-1` | PRT-00365 / EVIO: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |
| MÉDIO | `331` | LSB-01565 / KLCS: 7400 W a 230 V — trifásico real exige >=12 kW (classe histórica no tracker: 199 linhas) |

### 8c. [MÉDIO] Conectores DC sem tensão declarada (62)

| severidade | point_id | evidência |
|---|---|---|
| MÉDIO | `0001PR0013.01` | 0001PR0013 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0001PR0013.02` | 0001PR0013 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0002PR0020.01` | 0002PR0020 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0002PR0020.02` | 0002PR0020 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0004PR0004.01` | 0004PR0004 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0004PR0004.02` | 0004PR0004 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0004PR0005.01` | 0004PR0005 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0004PR0005.02` | 0004PR0005 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0205PR0003.01` | 0205PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0205PR0003.02` | 0205PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0232PR0003.01` | 0232PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0232PR0003.02` | 0232PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0258PR0002.01` | 0258PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0258PR0002.02` | 0258PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0319PR0002.01` | 0319PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0319PR0002.02` | 0319PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0389PR0003.01` | 0389PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0389PR0003.02` | 0389PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0927PR0003.01` | 0927PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0927PR0003.02` | 0927PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0927PR0004.01` | 0927PR0004 / iec62196T2COMBO: sem tensão |
| MÉDIO | `0927PR0004.02` | 0927PR0004 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1000PR0002.01` | 1000PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1000PR0002.02` | 1000PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1501PR0003.01` | 1501PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1501PR0003.02` | 1501PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1910PR0003.01` | 1910PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1910PR0003.02` | 1910PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1981PR0002.01` | 1981PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `1981PR0002.02` | 1981PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `4828PR0002.01` | 4828PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `4828PR0002.02` | 4828PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `4828PR0003.01` | 4828PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `4828PR0003.02` | 4828PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `6091PR0002.01` | 6091PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `6091PR0002.02` | 6091PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `7678PR0002.01` | 7678PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `7678PR0002.02` | 7678PR0002 / iec62196T2COMBO: sem tensão |
| MÉDIO | `7679PR0003.01` | 7679PR0003 / iec62196T2COMBO: sem tensão |
| MÉDIO | `7679PR0003.02` | 7679PR0003 / iec62196T2COMBO: sem tensão |

_(+22 linhas em `data/nap_static_findings.csv`)_

### 8d. [ALTO] Tensões acima de 1500 V, o limite da baixa tensão em DC (3)

| severidade | point_id | evidência |
|---|---|---|
| ALTO | `VCT-00079-01` | VCT-00079 / iec62196T2COMBO: 300000 V |
| ALTO | `VCT-00079-02` | VCT-00079 / iec62196T2COMBO: 300000 V |
| ALTO | `ASL-00037-01` | ASL-00037 / iec62196T2COMBO: 800250 V |

### 11a. Fora do distrito do código (5)

| site_id | código | concelho do código (distrito) | coordenadas em (distrito) | distância (km) |
|---|---|---|---|---|
| `EDP-AGD-00015` | AGD | Águeda (Aveiro) | Vila Nova de Paiva (Viseu) | 62 |
| `EDP-MMN-00011` | MMN | Montemor-O-Novo (Évora) | Ourique (Beja) | 112 |
| `CPS-SPS-00010` | SPS | São Pedro do Sul (Viseu) | Gondomar (Porto) | 52 |
| `GLP-TNV-00004` | TNV | Torres Novas (Santarém) | Torres Vedras (Lisboa) | 76 |
| `EDP-VFX-00029` | VFX | Vila Franca de Xira (Lisboa) | Benavente (Santarém) | 9 |

### 11b. Mesmo distrito, concelho trocado (67)

| site_id | código | concelho do código | coordenadas em | distância (km) |
|---|---|---|---|---|
| `EDP-ALM-00072` | ALM | Almada | Seixal | 4 |
| `EDP-ALM-00083` | ALM | Almada | Seixal | 6 |
| `HRZ-AMD-00092` | AMD | Amadora | Oeiras | 4 |
| `HRZ-AMD-00093` | AMD | Amadora | Oeiras | 4 |
| `REM-AMT-00043` | AMT | Amarante | Felgueiras | 12 |
| `EDP-ARC-00004` | ARC | Arouca | Vale de Cambra | 9 |
| `FRR-AVR-00068` | AVR | Aveiro | Águeda | 22 |
| `GLP-AVR-00091` | AVR | Aveiro | Murtosa | 15 |
| `HRZ-AVR-00036` | AVR | Aveiro | Estarreja | 16 |
| `ECI-BRG-00090` | BRG | Braga | Fafe | 23 |
| `ECI-BRG-00093` | BRG | Braga | Fafe | 23 |
| `EDP-BRG-00095` | BRG | Braga | Vizela | 22 |
| `EDP-BRG-00102` | BRG | Braga | Póvoa de Lanhoso | 12 |
| `EDP-BRG-00129` | BRG | Braga | Terras de Bouro | 30 |
| `EDP-BRG-00130` | BRG | Braga | Terras de Bouro | 30 |
| `HRZ-CBR-00057` | CBR | Coimbra | Condeixa-a-Nova | 12 |
| `HRZ-CBR-00073` | CBR | Coimbra | Montemor-O-Velho | 12 |
| `REP-CBR-00084` | CBR | Coimbra | Soure | 22 |
| `TRK-CSC-00465` | CSC | Cascais | Sintra | 10 |
| `CPS-FAR-00063` | FAR | Faro | Lagoa | 42 |
| `EDP-FAR-00032` | FAR | Faro | Olhão | 7 |
| `EDP-FAR-00055` | FAR | Faro | Portimão | 59 |
| `EDP-FAR-00056` | FAR | Faro | Portimão | 59 |
| `EDP-FAR-00057` | FAR | Faro | Portimão | 59 |
| `HRZ-FAR-00028` | FAR | Faro | Silves | 40 |
| `HRZ-FAR-00033` | FAR | Faro | Silves | 40 |
| `KLS-FAR-00100` | FAR | Faro | Castro Marim | 40 |
| `EDP-FLG-00023` | FLG | Felgueiras | Amarante | 6 |
| `GLP-FLG-00034` | FLG | Felgueiras | Amarante | 5 |
| `MOT-FLG-00028` | FLG | Felgueiras | Amarante | 5 |
| `EDP-GRD-00026` | GRD | Guarda | Manteigas | 27 |
| `CPS-LGA-00037` | LGA | Lagoa | Silves | 7 |
| `GLP-LRS-90023` | LRS | Loures | Lisboa | 10 |
| `ATL-LSB-00661` | LSB | Lisboa | Amadora | 6 |
| `CPS-LSB-01077` | LSB | Lisboa | Loures | 6 |
| `EDP-LSB-00693` | LSB | Lisboa | Loures | 7 |
| `EML-LSB-01174` | LSB | Lisboa | Amadora | 4 |
| `EML-LSB-01175` | LSB | Lisboa | Amadora | 4 |
| `EML-LSB-01176` | LSB | Lisboa | Amadora | 4 |
| `EML-LSB-01177` | LSB | Lisboa | Amadora | 4 |
| `EML-LSB-01178` | LSB | Lisboa | Amadora | 4 |
| `EML-LSB-01179` | LSB | Lisboa | Amadora | 4 |
| `HRZ-LSB-00491` | LSB | Lisboa | Loures | 6 |
| `HRZ-LSB-01156` | LSB | Lisboa | Loures | 6 |
| `HRZ-LSB-01157` | LSB | Lisboa | Loures | 6 |
| `PRI-LSB-00215` | LSB | Lisboa | Vila Franca de Xira | 14 |
| `EDP-OER-00129` | OER | Oeiras | Sintra | 5 |
| `HRZ-PFR-00024` | PFR | Paços de Ferreira | Paredes | 4 |
| `PRI-SAT-00002` | SAT | Sátão | Viseu | 9 |
| `GLP-SJM-00047` | SJM | São João da Madeira | Oliveira de Azeméis | 1 |
| `EDP-SNT-00140` | SNT | Sintra | Oeiras | 9 |
| `EDP-SNT-00231` | SNT | Sintra | Oeiras | 9 |
| `MLT-STB-00016` | STB | Setúbal | Seixal | 13 |
| `PRI-STB-00031` | STB | Setúbal | Moita | 21 |
| `PRI-STB-00032` | STB | Setúbal | Moita | 21 |
| `EDP-TBR-00002` | TBR | Terras de Bouro | Vieira do Minho | 10 |
| `EDP-TBR-00003` | TBR | Terras de Bouro | Vieira do Minho | 10 |
| `EDP-VCT-00035` | VCT | Viana do Castelo | Vila Nova de Cerveira | 29 |
| `EDP-VCT-00052` | VCT | Viana do Castelo | Caminha | 19 |
| `INT-MOBI-VCT-00010` | VCT | Viana do Castelo | Melgaço | 60 |
| `INT-VCT-00051` | VCT | Viana do Castelo | Melgaço | 60 |
| `EDP-VFX-00076` | VFX | Vila Franca de Xira | Arruda dos Vinhos | 7 |
| `EDP-VIS-00081` | VIS | Viseu | Nelas | 18 |
| `GLP-VIS-00064` | VIS | Viseu | Mortágua | 45 |
| `GLP-VIS-00065` | VIS | Viseu | Mortágua | 45 |
| `GLP-VIS-00066` | VIS | Viseu | Mortágua | 45 |
| `GLP-VIS-00067` | VIS | Viseu | Mortágua | 45 |
## 12. Dúvidas da comunidade OSM/umap perto de sites ativos do NAP

O mapa "Caça aos Postos de Carregamento" (umap, OSM) registou **103 pontos** de dúvida da comunidade. Destes, **35** são "nada no local" a ≤500 m de um site que o NAP lista como infraestrutura ativa — sinal de coordenadas erradas, site inexistente ou ainda não inaugurado:

| ponto umap | dúvida | site NAP próximo | distância |
|---|---|---|---|
| `XrtRR` | Possível novo posto além do PCN existente da Galp, nada no local em 2026-09-19 | `ALM-90027` (Almada, GLPP) | 6 m |
| `Hojlx` | Em projecto mais 2 postos EDP, nada no local em 2026-12-05 | `ABF-00196` (Albufeira, EDPC) | 9 m |
| `qPRKZ` | Em projecto novo posto rápido, nada no local em 2026-12-05 | `ABF-00072` (Albufeira, EDPC) | 11 m |
| `SWBwu` | Possíveis novos postos além do PCN Galp existente, nada no local em 2026-09-19 | `ALM-00017` (Almada, GLPP) | 18 m |
| `3cCv9` | Possível novo posto além do PCN existente da Atlante, nada no local em 2026-10-07 | `ALM-80021` (Almada, ATLA) | 21 m |
| `VXACT` | Possível novo Tesla Supercharger segundo o site da Tesla, nada no local em 2026-07-08 | `PTM-00032` (Portimão, EDPC) | 38 m |
| `sY80c` | Nada no local em 2026-12-05 | `OLH-00020` (Olhão, TRUE) | 58 m |
| `LKmB0` | Possível local para futuro Tesla Supercharger, nada no local em 2026-10-24 | `STR-00080` (Santarém, FCTO) | 67 m |
| `N0t8F` | Possível posto novo no Aldi, nada no local em 2026-07-12 | `MFR-00041` (Mafra, FCTO) | 69 m |
| `KsyHy` | Possível local para futuro Tesla Supercharger, nada no local em 2026-08-06 | `ALB-00004` (Albergaria-a-Velha, HORZ) | 79 m |
| `hbJpJ` | Procurar novo posto, nada no local em 2026-12-05 | `OLH-00050` (Olhão, TRUE) | 100 m |
| `uGoP7` | Possível novo posto no Burger King, nada no local em 2026-10-24 | `1498PR0002` (Alcácer do Sal, CONT) | 103 m |
| `874xg` | Procurar novo posto, sem ser o MTA-00082, na Rua Fernando Pessoa, nada no local em 31-Jul- | `MTA-00082` (Moita, TRUE) | 121 m |
| `fzOjr` | Possível novo posto, nada no local em 2026-10-25 | `ALM-00116` (Almada, MOTA) | 129 m |
| `8EqRn` | Possível novo posto, nada no local em 2026-10-25 | `ALM-00174` (Almada, EDPC) | 130 m |
| `rs5HH` | Possivel novo posto, nada no local em 2026-10-18 | `TMR-00048` (Tomar, GLPP) | 141 m |
| `eQLE0` | Possível novo posto no Continente, nada no local em 2026-08-30 | `STS-00012` (Santo Tirso, HORZ) | 158 m |
| `X21Tc` | Possível novo posto lento, nada no local em 2026-08-28 | `SJM-90001` (São João da Madeira, HORZ) | 173 m |
| `hf8Ei` | Possível novo posto no Burger King, nada no local em 2026-10-07 | `SSB-00015` (Sesimbra, ATLA) | 189 m |
| `zAzAD` | Procurar novo posto, sem ser o MTA-00044, na Rua Miguel Torga, nada no local em 2026-09-14 | `MTA-00044` (Moita, TRUE) | 191 m |
| `4UFfc` | Procurar novo posto, nada no local em 2026-06-27 | `OLH-00030` (Olhão, TRUE) | 193 m |
| `bjkmw` | Possível novo posto, nada no local em 2026-10-07 | `ALM-00115` (Almada, MOTA) | 197 m |
| `SdVlp` | Possível novo posto na Rua João de Deus, nada no local em 2026-12-26 | `ADL-90001` (Alandroal, EDPC) | 204 m |
| `RzUAm` | Possível novo posto, nada no local em 2026-08-23 | `ALM-00124` (Almada, EZC3) | 215 m |
| `UepJu` | Possível posto novo, nada no local em 2026-10-28 | `STB-80007` (Setúbal, EDPC) | 220 m |
| `VQ9xP` | Possível posto novo, nada no local em 2026-09-10 | `ALM-90004` (Almada, HORZ) | 257 m |
| `oguS6` | Procurar novo posto, nada no local em 2026-12-05 | `OLH-00045` (Olhão, LUSI) | 257 m |
| `DvBnh` | Possível novo posto, nada no local em 2026-10-07 | `ALM-90028` (Almada, HORZ) | 290 m |
| `YYtez` | Possível novo posto rápido, , nada no local em 2026-10-07 | `6174PL0001` (Almada, CONT) | 296 m |
| `ADpHz` | Possível posto novo, nada no local em 2026-09-10 | `ALM-90004` (Almada, HORZ) | 314 m |
| `RKSzW` | Possível novo posto, nada no local em 2026-08-03 | `CLD-00036` (Caldas da Rainha, EDPC) | 335 m |
| `pDyW6` | Possível novo posto no ALDI, nada no local em 2026-06-27 | `SXL-00030` (Seixal, GLPP) | 348 m |
| `DGRun` | Possível novo posto, nada no local em 2026-08-04 | `PTG-00021` (Portalegre, ATLA) | 391 m |
| `koAN4` | Possível novo posto, nada no local em 2026-09-13 | `ALM-00087` (Almada, EVGR) | 420 m |
| `mXO5q` | Possível posto novo, nada no local em 2026-10-07 | `SXL-00063` (Seixal, IBRD) | 483 m |

> Nota: o umap é curado pela comunidade, não é fonte oficial; serve como pista para verificação no terreno.

O mesmo mapa tem ainda **2** postos em construção/obra e **2** para verificar (lista completa em `data/osm_caca.csv`).

Pagamento ad-hoc: em **263** sites o OSM indica pagamento por cartão ou sem autenticação, mas o `auth_methods` do NAP só lista app/rfid (ex. `BRR-00159`, `VFX-00136`, `ABT-00017`). Pode ser um posto novo com cartão ativo não registado, ou desatualização num dos lados.

Operador: **1645** sites com correspondência código-a-código têm operador OSM diferente do NAP. A maioria é variante de grafia ou rebranding; os pares mais frequentes:

| sites | operador NAP | operador OSM |
|---|---|---|
| 789 | WOWPLUG | True Kare |
| 338 | Iberdrola \| bp pulse | Fast Charging Together |
| 207 | Mota-Engil Renewing | Mota Engil II |
| 99 | Galpgeste | Galp Geste |
| 37 | Moeve | Cepsa |
| 36 | FactorENERGIA | Factor Energia |
| 21 | uCharge | Logical Gravity |
| 18 | LUSIADAENERGIA, S.A. | Luzigás |
| 16 | EVpower, Charging Solutions Lda | EV Power |
| 14 | EZ - CHARG3, Lda | EZ-Charg3 |
| 13 | Galp Power OPC | Galp Geste |
| 10 | GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA | GreenCharge |
| 9 | Gold Energy | Goldenergy |
| 6 | Blk Mobility, LDA | Bel Mobility |
| 6 | Original Sunenergy, Lda | NRG |

Cobertura OSM (dump do autor do mapa v2.1): **8187 sites NAP** (90%) com código MOBI.E; 31 divergências de localização >150 m em correspondências de código único.
## 13. Tracker de erros PCVE (cross-check externo)

O tracker de erros dos operadores (`pt-pcve-errors.xlsx`) é a única fonte atual da identidade dos OPC (PartyId/PartyCode) e a única lista positiva de assets que o operador declarou removidos. Sincronizado em 2026-12-28; 99 CPO, 2582 erros reportados. Gerado por `scripts/tracker_checks.py` a partir de `data/opc_registry_authority.csv`/`data/tracker_errors.csv`.

### 13a. [MÉDIO] Operadores NAP sem PartyId no tracker (10)

| severidade | identificador | evidência |
|---|---|---|
| MÉDIO | `CEPS` | 38 sites, nome «Moeve» não corresponde a nenhum CPO do tracker |
| MÉDIO | `CEVE` | 4 sites, nome «CEVE» não corresponde a nenhum CPO do tracker |
| MÉDIO | `CIRC` | 12 sites, nome «Circuitos Energy Solutions, Lda.» não corresponde a nenhum CPO do tracker |
| MÉDIO | `CONT` | 571 sites, nome «Modelo Continente Hipermercados, S.A.» não corresponde a nenhum CPO do tracker |
| MÉDIO | `KLCS` | 93 sites, nome «KLC» não corresponde a nenhum CPO do tracker |
| MÉDIO | `MLTR` | 108 sites, nome «Galp \| Mobiletric» não corresponde a nenhum CPO do tracker |
| MÉDIO | `MOBI` | 6 sites, nome «DPC» não corresponde a nenhum CPO do tracker |
| MÉDIO | `MOON` | 22 sites, nome «MOON» não corresponde a nenhum CPO do tracker |
| MÉDIO | `REMO` | 18 sites, nome «REMO» não corresponde a nenhum CPO do tracker |
| MÉDIO | `ZUNP` | 13 sites, nome «Zunder Portugal» não corresponde a nenhum CPO do tracker |

### 13b. [BAIXO] operator_id com vários nomes (21)

| severidade | identificador | evidência |
|---|---|---|
| BAIXO | `ACCI` | 16 sites, 2 grafias: ACCIONA (15) / Acciona Recarga Portugal (1) — canónico no tracker: «ACCIONA RECARGA PORTUGAL,UNIPESSOAL LDA» |
| BAIXO | `ATLA` | 610 sites, 6 grafias: Atlante (399) / Atlante Infra Portugal, S.A (196) / Atlante Portugal (8) / Atlante Infra Portugal S.A. (5) / Atlante Infra Portugal S.a. (1) / Atlante Infra Portugal S.a (1) — canónico no tracker: «Atlante Infra Portugal, S.A» |
| BAIXO | `BBGE` | 4 sites, 2 grafias: Morenergy (3) / BBG Energia Unipessoal, Lda (1) — canónico no tracker: «Morenergy» |
| BAIXO | `CAPW` | 14 sites, 2 grafias: Capwatt Services (8) / Capwatt Services, S.A. (6) — canónico no tracker: «Capwatt Services» |
| BAIXO | `CIRC` | 12 sites, 2 grafias: Circuitos Energy Solutions, Lda. (10) / Circuitos de Inovação (2) |
| BAIXO | `CSCP` | 8 sites, 2 grafias: Cascais Proxima (6) / Cascais Próxima (2) — canónico no tracker: «Cascais Proxima» |
| BAIXO | `ECOI` | 63 sites, 2 grafias: Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda (61) / ECOINSIDE (2) — canónico no tracker: «Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda» |
| BAIXO | `EMEL` | 97 sites, 2 grafias: EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A. (94) / EMEL (3) — canónico no tracker: «EMEL - Empresa Municipal de Mobilidade e Estacionamento de Lisboa, E.M., S.A.» |
| BAIXO | `FCTO` | 356 sites, 2 grafias: Iberdrola \| bp pulse (349) / Iberdrola \| BP Pulse (7) — canónico no tracker: «Iberdrola bp pulse» |
| BAIXO | `GENJ` | 21 sites, 2 grafias: Generation Journey Lda (20) / Generation Journey (1) — canónico no tracker: «Generation Journey Lda» |
| BAIXO | `GLPG` | 116 sites, 2 grafias: Galpgeste (113) / Galp Gest (3) — canónico no tracker: «Galpgeste» |
| BAIXO | `GLPP` | 1676 sites, 2 grafias: Galp Power OPC (1568) / Galp Power (108) — canónico no tracker: «Galp Power OPC» |
| BAIXO | `GOLD` | 11 sites, 2 grafias: Gold Energy (9) / Goldenergy (2) — canónico no tracker: «Gold Energy» |
| BAIXO | `GREE` | 16 sites, 2 grafias: GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA (15) / Green Charge - Mobilidade Eletrica (1) — canónico no tracker: «GREEN CHARGE - MOBILIDADE ELÉTRICA, LDA» |
| BAIXO | `HEXA` | 38 sites, 2 grafias: HEXAGONAL OCEAN, LDA (36) / Hexagonal Ocean (2) — canónico no tracker: «HEXAGONAL OCEAN, LDA» |
| BAIXO | `HIGH` | 39 sites, 2 grafias: HighGreenPower (24) / High Green Power, Unipessoal Lda. (15) — canónico no tracker: «HighGreenPower» |
| BAIXO | `LOUL` | 33 sites, 2 grafias: Loulé Concelho Global, EM (28) / Loulé Concelho Global (5) — canónico no tracker: «Loulé Concelho Global, EM» |
| BAIXO | `MLTR` | 108 sites, 2 grafias: Galp \| Mobiletric (95) / Mobiletric (13) |
| BAIXO | `REPS` | 235 sites, 2 grafias: REPSOL Portuguesa Lda (212) / REPSOL PORTUGUESA LDA (23) — canónico no tracker: «REPSOL Portuguesa Lda» |
| BAIXO | `SEGM` | 74 sites, 3 grafias: SEGMA - Serviços de Engenharia Gestão e Manutenção Lda (60) / Segma (9) / SEGMA – Serviços de Engenharia Gestão e Manutenção Lda (5) — canónico no tracker: «SEGMA - Serviços de Engenharia Gestão e Manutenção Lda» |
| BAIXO | `VIAV` | 12 sites, 2 grafias: Via Verde Transição Energética, S.A. (11) / VVTE (1) — canónico no tracker: «Via Verde Transição Energética, S.A.» |

### 13c. [BAIXO] NAP publica com o PartyCode em vez do PartyId (10)

| severidade | identificador | evidência |
|---|---|---|
| BAIXO | `CEPS` | operator\_id=«CEPS» é o party\_code do CPO CPS («Cepsa Portuguesa Petroleos»), cujo PartyId é CPS; nome publicado «Moeve» (38 sites) |
| BAIXO | `CEVE` | operator\_id=«CEVE» é o party\_code do CPO CEV («CEVE - Cooperativa Eléctrica do Vale D’Este C.R.L.»), cujo PartyId é CEV; nome publicado «CEVE» (4 sites) |
| BAIXO | `CIRC` | operator\_id=«CIRC» é o party\_code do CPO CIR («Circuitos de Inovação»), cujo PartyId é CIR; nome publicado «Circuitos Energy Solutions, Lda.» (12 sites) |
| BAIXO | `CONT` | operator\_id=«CONT» é o party\_code do CPO CNT («Continente Plug & Charge»), cujo PartyId é CNT; nome publicado «Modelo Continente Hipermercados, S.A.» (571 sites) |
| BAIXO | `KLCS` | operator\_id=«KLCS» é o party\_code do CPO KLS («Kilometer Low Cost II Serviços, SA»), cujo PartyId é KLS; nome publicado «KLC» (93 sites) |
| BAIXO | `MLTR` | operator\_id=«MLTR» é o party\_code do CPO MLT («Mobiletric, LDA»), cujo PartyId é MLT; nome publicado «Galp \| Mobiletric» (108 sites) |
| BAIXO | `MOBI` | operator\_id=«MOBI» é o party\_code do CPO MOB («MOBIE»), cujo PartyId é MOB; nome publicado «DPC» (6 sites) |
| BAIXO | `MOON` | operator\_id=«MOON» é o party\_code do CPO MOO («Siva - Sociedade de Importação de Veículos Automóveis / (sub-CEME da Iberdola)»), cujo PartyId é MOO; nome publicado «MOON» (22 sites) |
| BAIXO | `REMO` | operator\_id=«REMO» é o party\_code do CPO REM («MOTA-ENGIL REMO CHARGING S.A»), cujo PartyId é REM; nome publicado «REMO» (18 sites) |
| BAIXO | `ZUNP` | operator\_id=«ZUNP» é o party\_code do CPO ZUP («Zunder - Grupo Easycharger, SL»), cujo PartyId é ZUP; nome publicado «Zunder Portugal» (13 sites) |
## 14. Tensão DC declarada vs equipamento instalado (OSM + catálogo de modelos)

Compara a tensão máxima que o NAP declara em cada tomada DC com o equipamento que lá está: a tensão da tomada no OpenStreetMap (muitas vezes lida na chapa pela comunidade) e a tensão nominal do modelo de carregador mapeado no OSM (`manufacturer` + `model`), segundo o catálogo "Modelos de Carregadores usados em Portugal" que o Alexandre Moleiro mantém (só nas fichas CCS). Só entra quando nada do equipamento confirma o NAP. A classe é a do filtro "Tensão DC" do site e do ohmigo: acima de 500 V um carro de 800 V carrega à potência máxima, até 500 V não. Tensões em falta ou acima de 1500 V estão no item 8.

Catálogo: 161 modelos (113 DC com tensão), sha256 `0cc66293c561`; dos 1891 locais DC com carregador mapeado no OSM, 1697 têm uma só tensão nominal segundo ele. Modelo da rede de 2026-12-28T06:08:39+00:00.

### 14a. [ALTO] Classe de tensão errada para carros de 800 V (554 tomadas em 365 locais)

| operador | locais | tomadas |
|---|---:|---:|
| Modelo Continente Hipermercados, S.A. | 127 | 253 |
| REPSOL Portuguesa Lda | 76 | 82 |
| Atlante | 29 | 41 |
| Atlante Infra Portugal, S.A | 24 | 30 |
| Galp Power OPC | 22 | 26 |
| EDP Comercial | 15 | 23 |
| Powerdot, S.A | 8 | 11 |
| Helexia II Energy Services, Lda. | 6 | 11 |
| Telpark | 2 | 10 |
| Prio.E Mobility Solutions, Lda | 6 | 6 |
| Galpgeste | 4 | 5 |
| Mota-Engil Renewing | 3 | 4 |
| Enable Mobility Solutions, S.A. | 3 | 4 |
| Moeve | 4 | 4 |
| Iberdrola Clientes Portugal, Unipessoal, Lda | 3 | 3 |
| EVCE POWER, LDA. / MOBISMART | 3 | 3 |
| Atlante Infra Portugal S.A. | 2 | 3 |
| EVIO - Electrical Mobility | 2 | 3 |
| WOWPLUG | 2 | 3 |
| Parinox Energia | 2 | 3 |
| VISACASA - SERVIÇOS DE ASSISTÊNCIA E MANUTENÇÃO GLOBAL S.A. | 2 | 2 |
| MOON | 1 | 2 |
| SodiBraga - Supermercados Lda | 2 | 2 |
| Veimonte Lda | 2 | 2 |
| REPSOL PORTUGUESA LDA | 2 | 2 |
| Atlante Infra Portugal S.a | 1 | 2 |
| LUSIADAENERGIA, S.A. | 1 | 2 |
| Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda | 1 | 2 |
| uCharge | 1 | 1 |
| EVpower, Charging Solutions Lda | 1 | 1 |
| Superareosa Supermercados, Lda | 1 | 1 |
| Intervilapraia | 1 | 1 |
| Ezu Energia | 1 | 1 |
| EMACOM - Telecomunicações da Madeira, Unipessoal, Lda | 1 | 1 |
| ACCIONA | 1 | 1 |
| CME | 1 | 1 |
| REMO | 1 | 1 |
| DTE, Instalacoes Especiais | 1 | 1 |

| local | operador | tomadas | ficha | NAP | equipamento |
|---|---|---|---|---:|---|
| `CNT-0001PR0035` | Modelo Continente Hipermercados, S.A. | `0001PR0035.01`, `0001PR0035.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0036` | Modelo Continente Hipermercados, S.A. | `0001PR0036.01`, `0001PR0036.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0037` | Modelo Continente Hipermercados, S.A. | `0001PR0037.01`, `0001PR0037.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0038` | Modelo Continente Hipermercados, S.A. | `0001PR0038.01`, `0001PR0038.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0039` | Modelo Continente Hipermercados, S.A. | `0001PR0039.01`, `0001PR0039.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0040` | Modelo Continente Hipermercados, S.A. | `0001PR0040.01`, `0001PR0040.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0041` | Modelo Continente Hipermercados, S.A. | `0001PR0041.01`, `0001PR0041.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0042` | Modelo Continente Hipermercados, S.A. | `0001PR0042.01`, `0001PR0042.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0001PR0043` | Modelo Continente Hipermercados, S.A. | `0001PR0043.01`, `0001PR0043.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0002PR0021` | Modelo Continente Hipermercados, S.A. | `0002PR0021.01`, `0002PR0021.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0002PR0022` | Modelo Continente Hipermercados, S.A. | `0002PR0022.01`, `0002PR0022.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0002PR0023` | Modelo Continente Hipermercados, S.A. | `0002PR0023.01`, `0002PR0023.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0002PR0024` | Modelo Continente Hipermercados, S.A. | `0002PR0024.01`, `0002PR0024.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0002PR0025` | Modelo Continente Hipermercados, S.A. | `0002PR0025.01`, `0002PR0025.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0002PR0026` | Modelo Continente Hipermercados, S.A. | `0002PR0026.01`, `0002PR0026.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0002PR0027` | Modelo Continente Hipermercados, S.A. | `0002PR0027.01`, `0002PR0027.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0004PR0006` | Modelo Continente Hipermercados, S.A. | `0004PR0006.01`, `0004PR0006.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0004PR0007` | Modelo Continente Hipermercados, S.A. | `0004PR0007.01`, `0004PR0007.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0004PR0008` | Modelo Continente Hipermercados, S.A. | `0004PR0008.01`, `0004PR0008.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0004PR0009` | Modelo Continente Hipermercados, S.A. | `0004PR0009.01`, `0004PR0009.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0004PR0010` | Modelo Continente Hipermercados, S.A. | `0004PR0010.01`, `0004PR0010.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0203PR0004` | Modelo Continente Hipermercados, S.A. | `0203PR0004.01`, `0203PR0004.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0203PR0005` | Modelo Continente Hipermercados, S.A. | `0203PR0005.01`, `0203PR0005.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0204PR0004` | Modelo Continente Hipermercados, S.A. | `0204PR0004.01`, `0204PR0004.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0211PR0001` | Modelo Continente Hipermercados, S.A. | `0211PR0001.01`, `0211PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0215PR0004` | Modelo Continente Hipermercados, S.A. | `0215PR0004.01`, `0215PR0004.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0217PR0004` | Modelo Continente Hipermercados, S.A. | `0217PR0004.01`, `0217PR0004.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0217PR0005` | Modelo Continente Hipermercados, S.A. | `0217PR0005.01`, `0217PR0005.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0217PR0006` | Modelo Continente Hipermercados, S.A. | `0217PR0006.01`, `0217PR0006.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0223PR0003` | Modelo Continente Hipermercados, S.A. | `0223PR0003.01`, `0223PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0230PR0002` | Modelo Continente Hipermercados, S.A. | `0230PR0002.01`, `0230PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0246PR0003` | Modelo Continente Hipermercados, S.A. | `0246PR0003.01`, `0246PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0247PR0002` | Modelo Continente Hipermercados, S.A. | `0247PR0002.01`, `0247PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0256PR0002` | Modelo Continente Hipermercados, S.A. | `0256PR0002.01`, `0256PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0275PR0002` | Modelo Continente Hipermercados, S.A. | `0275PR0002.01` | CCS | 500 V | OSM 1000 V; Efacec QC60 (1000 V) |
| `CNT-0280PR0001` | Modelo Continente Hipermercados, S.A. | `0280PR0001.01`, `0280PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0289PR0002` | Modelo Continente Hipermercados, S.A. | `0289PR0002.01`, `0289PR0002.02` | CCS | 500 V | OSM 1000 V; Starcharge Athena (1000 V) |
| `CNT-0291PR0002` | Modelo Continente Hipermercados, S.A. | `0291PR0002.01`, `0291PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0294PR0003` | Modelo Continente Hipermercados, S.A. | `0294PR0003.01`, `0294PR0003.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0297PR0002` | Modelo Continente Hipermercados, S.A. | `0297PR0002.01`, `0297PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0331PR0002` | Modelo Continente Hipermercados, S.A. | `0331PR0002.01`, `0331PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0331PR0003` | Modelo Continente Hipermercados, S.A. | `0331PR0003.01`, `0331PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0333PR0003` | Modelo Continente Hipermercados, S.A. | `0333PR0003.01`, `0333PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0333PR0004` | Modelo Continente Hipermercados, S.A. | `0333PR0004.01`, `0333PR0004.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0340PR0001` | Modelo Continente Hipermercados, S.A. | `0340PR0001.01`, `0340PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0389PR0002` | Modelo Continente Hipermercados, S.A. | `0389PR0002.01`, `0389PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0439PR0002` | Modelo Continente Hipermercados, S.A. | `0439PR0002.01`, `0439PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0439PR0003` | Modelo Continente Hipermercados, S.A. | `0439PR0003.01`, `0439PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0439PR0004` | Modelo Continente Hipermercados, S.A. | `0439PR0004.01`, `0439PR0004.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0459PR0001` | Modelo Continente Hipermercados, S.A. | `0459PR0001.01`, `0459PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0459PR0002` | Modelo Continente Hipermercados, S.A. | `0459PR0002.01`, `0459PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0460PR0002` | Modelo Continente Hipermercados, S.A. | `0460PR0002.01`, `0460PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0460PR0003` | Modelo Continente Hipermercados, S.A. | `0460PR0003.01`, `0460PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0461PR0001` | Modelo Continente Hipermercados, S.A. | `0461PR0001.01`, `0461PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0461PR0002` | Modelo Continente Hipermercados, S.A. | `0461PR0002.01`, `0461PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0464PR0001` | Modelo Continente Hipermercados, S.A. | `0464PR0001.01`, `0464PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0464PR0002` | Modelo Continente Hipermercados, S.A. | `0464PR0002.01`, `0464PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0468PR0001` | Modelo Continente Hipermercados, S.A. | `0468PR0001.01`, `0468PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0468PR0002` | Modelo Continente Hipermercados, S.A. | `0468PR0002.01`, `0468PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0468PR0003` | Modelo Continente Hipermercados, S.A. | `0468PR0003.01`, `0468PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0480PR0001` | Modelo Continente Hipermercados, S.A. | `0480PR0001.01`, `0480PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0842PR0002` | Modelo Continente Hipermercados, S.A. | `0842PR0002.01`, `0842PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0867PR0002` | Modelo Continente Hipermercados, S.A. | `0867PR0002.01`, `0867PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-0930PR0001` | Modelo Continente Hipermercados, S.A. | `0930PR0001.01`, `0930PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0940PR0003` | Modelo Continente Hipermercados, S.A. | `0940PR0003.01`, `0940PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-0940PR0004` | Modelo Continente Hipermercados, S.A. | `0940PR0004.01`, `0940PR0004.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1004PR0002` | Modelo Continente Hipermercados, S.A. | `1004PR0002.01`, `1004PR0002.02` | CCS | 500 V | OSM 1000 V; Starcharge Athena (1000 V) |
| `CNT-1008PR0002` | Modelo Continente Hipermercados, S.A. | `1008PR0002.01`, `1008PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1056PR0002` | Modelo Continente Hipermercados, S.A. | `1056PR0002.01`, `1056PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1057PR0002` | Modelo Continente Hipermercados, S.A. | `1057PR0002.01`, `1057PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1059PR0002` | Modelo Continente Hipermercados, S.A. | `1059PR0002.01`, `1059PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1391PR0002` | Modelo Continente Hipermercados, S.A. | `1391PR0002.01`, `1391PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1393PR0002` | Modelo Continente Hipermercados, S.A. | `1393PR0002.01`, `1393PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1397PR0001` | Modelo Continente Hipermercados, S.A. | `1397PR0001.01`, `1397PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1501PR0002` | Modelo Continente Hipermercados, S.A. | `1501PR0002.01`, `1501PR0002.02` | CCS | 500 V | OSM 1000 V; Starcharge Athena (1000 V) |
| `CNT-1617PR0002` | Modelo Continente Hipermercados, S.A. | `1617PR0002.01`, `1617PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1700PR0002` | Modelo Continente Hipermercados, S.A. | `1700PR0002.01`, `1700PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-1908PR0002` | Modelo Continente Hipermercados, S.A. | `1908PR0002.01`, `1908PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-1984PR0003` | Modelo Continente Hipermercados, S.A. | `1984PR0003.01`, `1984PR0003.02` | CCS | 500 V | OSM 1000 V |
| `CNT-1985PR0002` | Modelo Continente Hipermercados, S.A. | `1985PR0002.01`, `1985PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2082PR0001` | Modelo Continente Hipermercados, S.A. | `2082PR0001.01`, `2082PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2085PR0002` | Modelo Continente Hipermercados, S.A. | `2085PR0002.01`, `2085PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-2086PR0002` | Modelo Continente Hipermercados, S.A. | `2086PR0002.01`, `2086PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2087PR0002` | Modelo Continente Hipermercados, S.A. | `2087PR0002.01`, `2087PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2354PR0001` | Modelo Continente Hipermercados, S.A. | `2354PR0001.01`, `2354PR0001.02` | CCS | 500 V | OSM 1000 V |
| `CNT-2393PR0002` | Modelo Continente Hipermercados, S.A. | `2393PR0002.01`, `2393PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2402PR0001` | Modelo Continente Hipermercados, S.A. | `2402PR0001.01`, `2402PR0001.02` | CCS | 500 V | OSM 1000 V; Starcharge Athena (1000 V) |
| `CNT-2409PR0002` | Modelo Continente Hipermercados, S.A. | `2409PR0002.01`, `2409PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2864PR0005` | Modelo Continente Hipermercados, S.A. | `2864PR0005.01`, `2864PR0005.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2864PR0006` | Modelo Continente Hipermercados, S.A. | `2864PR0006.01`, `2864PR0006.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2864PR0007` | Modelo Continente Hipermercados, S.A. | `2864PR0007.01`, `2864PR0007.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-2864PR0008` | Modelo Continente Hipermercados, S.A. | `2864PR0008.01`, `2864PR0008.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-3194PR0003` | Modelo Continente Hipermercados, S.A. | `3194PR0003.01`, `3194PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-3194PR0004` | Modelo Continente Hipermercados, S.A. | `3194PR0004.01`, `3194PR0004.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-3212PR0003` | Modelo Continente Hipermercados, S.A. | `3212PR0003.01`, `3212PR0003.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-3341PR0003` | Modelo Continente Hipermercados, S.A. | `3341PR0003.01`, `3341PR0003.02` | CCS | 500 V | OSM 1000 V |
| `CNT-3386PR0002` | Modelo Continente Hipermercados, S.A. | `3386PR0002.01`, `3386PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-3589PR0002` | Modelo Continente Hipermercados, S.A. | `3589PR0002.01`, `3589PR0002.02` | CCS | 500 V | OSM 1000 V; Starcharge Athena (1000 V) |
| `CNT-3589PR0004` | Modelo Continente Hipermercados, S.A. | `3589PR0004.01`, `3589PR0004.02` | CCS | 500 V | OSM 1000 V |
| `CNT-3605PR0004` | Modelo Continente Hipermercados, S.A. | `3605PR0004.01`, `3605PR0004.02` | CCS | 500 V | OSM 1000 V |
| `CNT-4290PR0002` | Modelo Continente Hipermercados, S.A. | `4290PR0002.01`, `4290PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-4321PR0002` | Modelo Continente Hipermercados, S.A. | `4321PR0002.01`, `4321PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-4578PR0002` | Modelo Continente Hipermercados, S.A. | `4578PR0002.01`, `4578PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-5743PR0002` | Modelo Continente Hipermercados, S.A. | `5743PR0002.01`, `5743PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-5750PR0001` | Modelo Continente Hipermercados, S.A. | `5750PR0001.01`, `5750PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-5750PR0002` | Modelo Continente Hipermercados, S.A. | `5750PR0002.01`, `5750PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-5766PR0002` | Modelo Continente Hipermercados, S.A. | `5766PR0002.01`, `5766PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-5767PR0002` | Modelo Continente Hipermercados, S.A. | `5767PR0002.01`, `5767PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-6174PR0003` | Modelo Continente Hipermercados, S.A. | `6174PR0003.01`, `6174PR0003.02` | CCS | 500 V | OSM 1000 V; Efacec QC120 (1000 V) |
| `CNT-6318PR0002` | Modelo Continente Hipermercados, S.A. | `6318PR0002.01`, `6318PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-7031PR0002` | Modelo Continente Hipermercados, S.A. | `7031PR0002.01`, `7031PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-7320PR0002` | Modelo Continente Hipermercados, S.A. | `7320PR0002.01`, `7320PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-7678PR0003` | Modelo Continente Hipermercados, S.A. | `7678PR0003.01`, `7678PR0003.02` | CCS | 500 V | OSM 1000 V |
| `CNT-7679PR0002` | Modelo Continente Hipermercados, S.A. | `7679PR0002.01`, `7679PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-7984PR0001` | Modelo Continente Hipermercados, S.A. | `7984PR0001.01`, `7984PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-8467PR0002` | Modelo Continente Hipermercados, S.A. | `8467PR0002.01`, `8467PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-8736PR0001` | Modelo Continente Hipermercados, S.A. | `8736PR0001.01`, `8736PR0001.02` | CCS | 500 V | OSM 1000 V |
| `CNT-8863PR0002` | Modelo Continente Hipermercados, S.A. | `8863PR0002.01`, `8863PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-9379PR0002` | Modelo Continente Hipermercados, S.A. | `9379PR0002.01`, `9379PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-9586PR0002` | Modelo Continente Hipermercados, S.A. | `9586PR0002.01`, `9586PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-9587PR0005` | Modelo Continente Hipermercados, S.A. | `9587PR0005.01`, `9587PR0005.02` | CCS | 500 V | OSM 1000 V |
| `CNT-9622PR0002` | Modelo Continente Hipermercados, S.A. | `9622PR0002.01`, `9622PR0002.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-9665PR0001` | Modelo Continente Hipermercados, S.A. | `9665PR0001.01`, `9665PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-A0100PR0001` | Modelo Continente Hipermercados, S.A. | `A0100PR0001.01`, `A0100PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-A0103PR0001` | Modelo Continente Hipermercados, S.A. | `A0103PR0001.01`, `A0103PR0001.02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `CNT-A0105PR0002` | Modelo Continente Hipermercados, S.A. | `A0105PR0002.01`, `A0105PR0002.02` | CCS | 500 V | OSM 1000 V |
| `CNT-A0106PR0001` | Modelo Continente Hipermercados, S.A. | `A0106PR0001.01`, `A0106PR0001.02` | CCS | 500 V | OSM 1000 V |
| `REP-ABF-00035` | REPSOL Portuguesa Lda | `ABF-00035-02` | CCS | 400 V | OSM 920 V |
| `REP-ALM-00042` | REPSOL Portuguesa Lda | `ALM-00042-02` | CCS | 400 V | OSM 920 V |
| `REP-ARC-00010` | REPSOL Portuguesa Lda | `ARC-00010-01` | CCS | 400 V | OSM 1000 V |
| `REP-AVR-00034` | REPSOL Portuguesa Lda | `AVR-00034-02` | CCS | 400 V | OSM 920 V |
| `REP-AVR-00038` | REPSOL Portuguesa Lda | `AVR-00038-02` | CCS | 400 V | OSM 920 V |
| `REP-AVR-00041` | REPSOL Portuguesa Lda | `AVR-00041-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-BCL-00013` | REPSOL Portuguesa Lda | `BCL-00013-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-BGC-00007` | REPSOL Portuguesa Lda | `BGC-00007-02` | CCS | 400 V | OSM 920 V |
| `REP-BRR-00128` | REPSOL Portuguesa Lda | `BRR-00128-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-BTL-00004` | REPSOL Portuguesa Lda | `BTL-00004-02` | CCS | 400 V | OSM 920 V |
| `REP-CBR-00072` | REPSOL Portuguesa Lda | `CBR-00072-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-CCH-00003` | REPSOL Portuguesa Lda | `CCH-00003-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-CNT-00014` | REPSOL Portuguesa Lda | `CNT-00014-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-CSC-00077` | REPSOL Portuguesa Lda | `CSC-00077-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-CTB-00017` | REPSOL Portuguesa Lda | `CTB-00017-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-CVL-00057` | REPSOL Portuguesa Lda | `CVL-00057-01`, `CVL-00057-02` | CCS | 400 V | OSM 1000 V; Power Electronics NB 120 (1000 V) |
| `REP-ELV-00005` | REPSOL Portuguesa Lda | `ELV-00005-02` | CCS | 400 V | OSM 920 V |
| `REP-ELV-00006` | REPSOL Portuguesa Lda | `ELV-00006-02` | CCS | 400 V | OSM 920 V |
| `REP-EPS-00002` | REPSOL Portuguesa Lda | `EPS-00002-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-FIG-00072` | REPSOL Portuguesa Lda | `FIG-00072-01`, `FIG-00072-02` | CCS | 400 V | OSM 950 V; Hellonext H2 120 (950 V) |
| `REP-FLG-00015` | REPSOL Portuguesa Lda | `FLG-00015-02` | CCS | 400 V | OSM 1000 V |
| `REP-FNC-00078` | REPSOL Portuguesa Lda | `FNC-00078-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-FND-00004` | REPSOL Portuguesa Lda | `FND-00004-02` | CCS | 400 V | OSM 920 V |
| `REP-FUN-00036` | REPSOL Portuguesa Lda | `FUN-00036-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-FUN-00037` | REPSOL Portuguesa Lda | `FUN-00037-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-FUN-00038` | REPSOL Portuguesa Lda | `FUN-00038-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-FUN-00039` | REPSOL Portuguesa Lda | `FUN-00039-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-GDL-00034` | REPSOL Portuguesa Lda | `GDL-00034-01`, `GDL-00034-02` | CCS | 400 V | OSM 950 V; Hellonext H2 150 (950 V) |
| `REP-GMR-00040` | REPSOL Portuguesa Lda | `GMR-00040-02` | CCS | 400 V | OSM 920 V |
| `REP-GMR-00164` | REPSOL Portuguesa Lda | `GMR-00164-02` | CHADEMO | 800 V | OSM 500 V |
| `REP-GRD-00012` | REPSOL Portuguesa Lda | `GRD-00012-02` | CCS | 400 V | OSM 920 V |
| `REP-LGA-00015` | REPSOL Portuguesa Lda | `LGA-00015-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-LLE-00253` | REPSOL Portuguesa Lda | `LLE-00253-01` | CCS | 400 V | OSM 1000 V; Power Electronics NB 160 (1000 V) |
| `REP-LLE-00253` | REPSOL Portuguesa Lda | `LLE-00253-02` | CHADEMO | 800 V | OSM 500 V |
| `REP-LRA-00098` | REPSOL Portuguesa Lda | `LRA-00098-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-LSB-00553` | REPSOL Portuguesa Lda | `LSB-00553-02` | CCS | 400 V | OSM 920 V |
| `REP-MAI-00059` | REPSOL Portuguesa Lda | `MAI-00059-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-MAI-00100` | REPSOL Portuguesa Lda | `MAI-00100-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-MAI-00101` | REPSOL Portuguesa Lda | `MAI-00101-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-MDL-00007` | REPSOL Portuguesa Lda | `MDL-00007-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-MMN-00007` | REPSOL Portuguesa Lda | `MMN-00007-02` | CCS | 400 V | OSM 920 V |
| `REP-MTJ-00021` | REPSOL Portuguesa Lda | `MTJ-00021-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-MTJ-00023` | REPSOL Portuguesa Lda | `MTJ-00023-02` | CCS | 400 V | OSM 920 V |
| `REP-MTJ-00127` | REPSOL Portuguesa Lda | `MTJ-00127-01` | CCS | 400 V | OSM 1000 V; Power Electronics NB 120 (1000 V) |
| `REP-MTS-00195` | REPSOL Portuguesa Lda | `MTS-00195-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-OER-00118` | REPSOL Portuguesa Lda | `OER-00118-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-PBL-00011` | REPSOL Portuguesa Lda | `PBL-00011-02` | CCS | 400 V | OSM 920 V |
| `REP-PFR-00010` | REPSOL Portuguesa Lda | `PFR-00010-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-PFR-00013` | REPSOL Portuguesa Lda | `PFR-00013-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-PMS-00010` | REPSOL Portuguesa Lda | `PMS-00010-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-PRD-00008` | REPSOL Portuguesa Lda | `PRD-00008-02` | CCS | 400 V | OSM 920 V |
| `REP-PRD-00046` | REPSOL Portuguesa Lda | `PRD-00046-01`, `PRD-00046-02` | CCS | 400 V | OSM 950 V; Hellonext H2 120 (950 V) |
| `REP-PRT-00140` | REPSOL Portuguesa Lda | `PRT-00140-02` | CCS | 400 V | OSM 920 V |
| `REP-PRT-00180` | REPSOL Portuguesa Lda | `PRT-00180-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-PRT-00307` | REPSOL Portuguesa Lda | `PRT-00307-01`, `PRT-00307-02` | CCS | 400 V | OSM 1000 V |
| `REP-PRT-00333` | REPSOL Portuguesa Lda | `PRT-00333-02` | CCS | 400 V | OSM 950 V; Hellonext H2 120 (950 V) |
| `REP-PTM-00056` | REPSOL Portuguesa Lda | `PTM-00056-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-PVZ-00012` | REPSOL Portuguesa Lda | `PVZ-00012-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-RBR-00003` | REPSOL Portuguesa Lda | `RBR-00003-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-SCD-00003` | REPSOL Portuguesa Lda | `SCD-00003-02` | CCS | 400 V | OSM 920 V |
| `REP-SCR-00012` | REPSOL Portuguesa Lda | `SCR-00012-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-SCR-00020` | REPSOL Portuguesa Lda | `SCR-00020-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-SJM-00008` | REPSOL Portuguesa Lda | `SJM-00008-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-SNT-00061` | REPSOL Portuguesa Lda | `SNT-00061-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-SNT-00062` | REPSOL Portuguesa Lda | `SNT-00062-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-STS-00010` | REPSOL Portuguesa Lda | `STS-00010-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-TNV-00007` | REPSOL Portuguesa Lda | `TNV-00007-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-VCT-00027` | REPSOL Portuguesa Lda | `VCT-00027-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `REP-VFR-00085` | REPSOL Portuguesa Lda | `VFR-00085-02` | CCS | 400 V | OSM 920 V |
| `REP-VGS-00009` | REPSOL Portuguesa Lda | `VGS-00009-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-VIS-00085` | REPSOL Portuguesa Lda | `VIS-00085-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-VIS-00086` | REPSOL Portuguesa Lda | `VIS-00086-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-VNF-00057` | REPSOL Portuguesa Lda | `VNF-00057-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-VNG-00065` | REPSOL Portuguesa Lda | `VNG-00065-02` | CCS | 400 V | OSM 920 V |
| `REP-VNG-00101` | REPSOL Portuguesa Lda | `VNG-00101-02` | CCS | 400 V | OSM 920 V |
| `REP-VNG-00158` | REPSOL Portuguesa Lda | `VNG-00158-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-VNG-00159` | REPSOL Portuguesa Lda | `VNG-00159-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-AMD-00095` | Atlante | `AMD-00095-02` | CCS | 750 V | OSM 500 V |
| `ATL-AMD-00095` | Atlante | `AMD-00095-01` | CHADEMO | 750 V | OSM 500 V |
| `ATL-AMD-00096` | Atlante | `AMD-00096-02` | CCS | 750 V | OSM 500 V |
| `ATL-AMD-00096` | Atlante | `AMD-00096-01` | CHADEMO | 750 V | OSM 500 V |
| `ATL-ARC-00006` | Atlante | `ARC-00006-01` | CHADEMO | 750 V | OSM 500 V |
| `ATL-BGC-00028` | Atlante | `BGC-00028-01`, `BGC-00028-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-BTL-00006` | Atlante | `BTL-00006-02` | CCS | 400 V | OSM 1000 V |
| `ATL-CSC-00280` | Atlante | `CSC-00280-01`, `CSC-00280-02` | CCS | 400 V | OSM 1000 V |
| `ATL-FAR-00098` | Atlante | `FAR-00098-01`, `FAR-00098-02` | CCS | 400 V | OSM 1000 V |
| `ATL-FAR-00099` | Atlante | `FAR-00099-01`, `FAR-00099-02` | CCS | 400 V | OSM 1000 V |
| `ATL-GDM-00057` | Atlante | `GDM-00057-01`, `GDM-00057-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-GMR-00116` | Atlante | `GMR-00116-02` | CCS | 800 V | OSM 500 V |
| `ATL-LLE-00164` | Atlante | `LLE-00164-02` | CCS | 400 V | OSM 920 V; Magnum Cap MC QCA150 (1000 V) |
| `ATL-LLE-00169` | Atlante | `LLE-00169-02` | CCS | 400 V | OSM 920 V |
| `ATL-LLE-00171` | Atlante | `LLE-00171-02` | CCS | 400 V | OSM 920 V |
| `ATL-LLE-00175` | Atlante | `LLE-00175-02` | CCS | 500 V | OSM 920 V |
| `ATL-LNH-00041` | Atlante | `LNH-00041-01`, `LNH-00041-02` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `ATL-LSB-01000` | Atlante | `LSB-01000-01` | CCS | 300 V | OSM 1000 V |
| `ATL-LSB-01233` | Atlante | `LSB-01233-01`, `LSB-01233-02` | CCS | 400 V | OSM 1000 V |
| `ATL-MFR-00034` | Atlante | `MFR-00034-02` | CCS | 400 V | OSM 950 V; Hellonext H2 60 (950 V) |
| `ATL-OER-00192` | Atlante | `OER-00192-02` | CCS | 750 V | OSM 500 V |
| `ATL-OLH-00039` | Atlante | `OLH-00039-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-SJM-00019` | Atlante | `SJM-00019-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-SRE-00005` | Atlante | `SRE-00005-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-STR-00035` | Atlante | `STR-00035-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-STR-00045` | Atlante | `STR-00045-01`, `STR-00045-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-SXL-00093` | Atlante | `SXL-00093-01`, `SXL-00093-02` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_200 (1000 V) |
| `ATL-SXL-00094` | Atlante | `SXL-00094-01`, `SXL-00094-02` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_200 (1000 V) |
| `ATL-VFR-00080` | Atlante | `VFR-00080-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-VIS-00087` | Atlante | `VIS-00087-02` | CCS | 750 V | OSM 500 V |
| `ATL-VIS-00091` | Atlante | `VIS-00091-02` | CCS | 400 V | OSM 920 V |
| `ATL-ALM-00092` | Atlante Infra Portugal, S.A | `ALM-00092-01`, `ALM-00092-02` | CCS | 400 V | OSM 1000 V |
| `ATL-BNV-00008` | Atlante Infra Portugal, S.A | `BNV-00008-01` | CHADEMO | 750 V | OSM 500 V |
| `ATL-BRG-00111` | Atlante Infra Portugal, S.A | `BRG-00111-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-CSC-00279` | Atlante Infra Portugal, S.A | `CSC-00279-01`, `CSC-00279-02` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `ATL-ESP-00014` | Atlante Infra Portugal, S.A | `ESP-00014-01`, `ESP-00014-02` | CCS | 400 V | OSM 1000 V |
| `ATL-FLG-00016` | Atlante Infra Portugal, S.A | `FLG-00016-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-GDM-00055` | Atlante Infra Portugal, S.A | `GDM-00055-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-LLE-00157` | Atlante Infra Portugal, S.A | `LLE-00157-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-LSB-00669` | Atlante Infra Portugal, S.A | `LSB-00669-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-MCN-00016` | Atlante Infra Portugal, S.A | `MCN-00016-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-MGR-00013` | Atlante Infra Portugal, S.A | `MGR-00013-02` | CCS | 400 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `ATL-MNC-00008` | Atlante Infra Portugal, S.A | `MNC-00008-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-MRA-00005` | Atlante Infra Portugal, S.A | `MRA-00005-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-NZR-00045` | Atlante Infra Portugal, S.A | `NZR-00045-01` | CCS | 400 V | OSM 1000 V |
| `ATL-ORM-00011` | Atlante Infra Portugal, S.A | `ORM-00011-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-PNF-00022` | Atlante Infra Portugal, S.A | `PNF-00022-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-PNF-00042` | Atlante Infra Portugal, S.A | `PNF-00042-01`, `PNF-00042-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-PRT-00295` | Atlante Infra Portugal, S.A | `PRT-00295-01`, `PRT-00295-02` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `ATL-SRT-00006` | Atlante Infra Portugal, S.A | `SRT-00006-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-STR-00039` | Atlante Infra Portugal, S.A | `STR-00039-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-VCD-00056` | Atlante Infra Portugal, S.A | `VCD-00056-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-VGS-00022` | Atlante Infra Portugal, S.A | `VGS-00022-01`, `VGS-00022-02` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_50 (1000 V) |
| `ATL-VIS-00089` | Atlante Infra Portugal, S.A | `VIS-00089-02` | CCS | 400 V | OSM 920 V |
| `ATL-VIS-00090` | Atlante Infra Portugal, S.A | `VIS-00090-02` | CCS | 400 V | OSM 920 V |
| `GLP-ALB-00011` | Galp Power OPC | `ALB-00011-01`, `ALB-00011-02` | CCS | 550 V | OSM 500 V |
| `GLP-LLE-00114` | Galp Power OPC | `LLE-00114-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00115` | Galp Power OPC | `LLE-00115-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00116` | Galp Power OPC | `LLE-00116-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00117` | Galp Power OPC | `LLE-00117-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00119` | Galp Power OPC | `LLE-00119-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00120` | Galp Power OPC | `LLE-00120-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00121` | Galp Power OPC | `LLE-00121-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00122` | Galp Power OPC | `LLE-00122-02` | CHADEMO | 1000 V | OSM 500 V |
| `GLP-LLE-00210` | Galp Power OPC | `LLE-00210-01` | CCS | 500 V | OSM 950 V; Hellonext H2 120 (950 V) |
| `GLP-LRA-00135` | Galp Power OPC | `LRA-00135-01` | CCS | 400 V | OSM 1000 V |
| `GLP-LRA-00136` | Galp Power OPC | `LRA-00136-01` | CCS | 400 V | OSM 1000 V |
| `GLP-LRA-00137` | Galp Power OPC | `LRA-00137-01` | CCS | 400 V | OSM 1000 V |
| `GLP-MTS-00074` | Galp Power OPC | `MTS-00074-01` | CCS | 500 V | OSM 950 V; Hellonext H2 60 (950 V) |
| `GLP-OBR-00010` | Galp Power OPC | `OBR-00010-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `GLP-OBR-00011` | Galp Power OPC | `OBR-00011-02` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `GLP-OBR-00012` | Galp Power OPC | `OBR-00012-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `GLP-OBR-00014` | Galp Power OPC | `OBR-00014-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `GLP-PLM-00014` | Galp Power OPC | `PLM-00014-01` | CHADEMO | 550 V | OSM 500 V |
| `GLP-STS-00014` | Galp Power OPC | `STS-00014-01`, `STS-00014-02` | CCS | 500 V | OSM 1000 V |
| `GLP-SXL-00024` | Galp Power OPC | `SXL-00024-01`, `SXL-00024-02` | CCS | 500 V | OSM 1000 V |
| `GLP-VIZ-00007` | Galp Power OPC | `VIZ-00007-01`, `VIZ-00007-02` | CCS | 400 V | OSM 950 V; Hellonext H2 60 (950 V) |
| `EDP-ACH-00041` | EDP Comercial | `PT-EDP-EACH-00041-1`, `PT-EDP-EACH-00041-2` | CCS | 500 V | OSM 1000 V |
| `EDP-ASL-00018` | EDP Comercial | `PT-EDP-EASL-00018-2` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `EDP-CTB-00080` | EDP Comercial | `PT-EDP-ECTB-00080-1` | CCS | 500 V | OSM 1000 V |
| `EDP-FND-00022` | EDP Comercial | `PT-EDP-EFND-00022-2` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `EDP-GDL-00044` | EDP Comercial | `PT-EDP-EGDL-00044-2` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `EDP-LMG-00021` | EDP Comercial | `PT-EDP-ELMG-00021-1`, `PT-EDP-ELMG-00021-2` | CCS | 400 V | OSM 1000 V |
| `EDP-LMG-00022` | EDP Comercial | `PT-EDP-ELMG-00022-1`, `PT-EDP-ELMG-00022-2` | CCS | 400 V | OSM 1000 V; Starcharge Jupiter V3 (1000 V) |
| `EDP-LRA-00079` | EDP Comercial | `PT-EDP-ELRA-00079-2` | CCS | 500 V | OSM 920 V |
| `EDP-MGR-00027` | EDP Comercial | `PT-EDP-EMGR-00027-1`, `PT-EDP-EMGR-00027-2` | CCS | 500 V | OSM 1000 V; Efacec QC60 (1000 V) |
| `EDP-MTA-00027` | EDP Comercial | `PT-EDP-EMTA-00027-1`, `PT-EDP-EMTA-00027-2` | CCS | 500 V | OSM 1000 V; Starcharge Jupiter V3 (1000 V) |
| `EDP-ORM-00017` | EDP Comercial | `PT-EDP-EORM-00017-1`, `PT-EDP-EORM-00017-2` | CCS | 500 V | OSM 1000 V; Starcharge Titan V3 (1000 V) |
| `EDP-PRD-00028` | EDP Comercial | `PT-EDP-EPRD-00028-2` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `EDP-TVR-00034` | EDP Comercial | `PT-EDP-ETVR-00034-1`, `PT-EDP-ETVR-00034-2` | CCS | 500 V | OSM 1000 V; Starcharge Jupiter V3 (1000 V) |
| `EDP-VND-00008` | EDP Comercial | `PT-EDP-EVND-00008-2` | CCS | 500 V | OSM 1000 V |
| `EDP-VRL-00013` | EDP Comercial | `PT-EDP-EVRL-00013-1`, `PT-EDP-EVRL-00013-2` | CCS | 500 V | OSM 1000 V; Starcharge Titan V3 (1000 V) |
| `HRZ-ABF-00055` | Powerdot, S.A | `ABF-00055-02` | CCS | 900 V | OSM 500 V |
| `HRZ-CHV-00011` | Powerdot, S.A | `CHV-00011-02` | CCS | 500 V | OSM 1000 V |
| `HRZ-LRA-00061` | Powerdot, S.A | `LRA-00061-03` | CCS | 1000 V | OSM 500 V |
| `HRZ-MTS-00109` | Powerdot, S.A | `MTS-00109-01`, `MTS-00109-03` | CCS | 1000 V | OSM 500 V |
| `HRZ-SNS-00009` | Powerdot, S.A | `SNS-00009-03` | CCS | 800 V | OSM 500 V |
| `HRZ-SNS-00011` | Powerdot, S.A | `SNS-00011-01` | CCS | 500 V | OSM 920 V; Delta Slim 100 (1000 V) |
| `HRZ-STS-00020` | Powerdot, S.A | `STS-00020-04` | CCS | 1000 V | OSM 500 V |
| `HRZ-VNG-00128` | Powerdot, S.A | `VNG-00128-02`, `VNG-00128-04`, `VNG-00128-05` | CCS | 1000 V | OSM 500 V |
| `HLX-BRG-00145` | Helexia II Energy Services, Lda. | `BRG-00145-01`, `BRG-00145-02`, `BRG-00145-03`, `BRG-00145-04` | CCS | 400 V | OSM 1000 V; i-charging blueberry CLUSTER + i-charging blueberry PLUS (1000 V) |
| `HLX-CBC-00018` | Helexia II Energy Services, Lda. | `CBC-00018-01`, `CBC-00018-02` | CCS | 400 V | OSM 1000 V; i-charging blueberry Fusion (1000 V) |
| `HLX-CBR-00110` | Helexia II Energy Services, Lda. | `CBR-00110-02` | CCS | 400 V | OSM 1000 V |
| `HLX-OBD-00013` | Helexia II Energy Services, Lda. | `OBD-00013-02` | CCS | 500 V | OSM 1000 V; i-charging blueberry PLUS (1000 V) |
| `HLX-OBD-00016` | Helexia II Energy Services, Lda. | `OBD-00016-02` | CCS | 500 V | OSM 1000 V; i-charging blueberry Fusion (1000 V) |
| `HLX-PRD-00034` | Helexia II Energy Services, Lda. | `PRD-00034-01`, `PRD-00034-02` | CCS | 400 V | OSM 1000 V; i-charging blueberry Fusion (1000 V) |
| `EPK-AVR-00111` | Telpark | `4BEA03A0-2E2D-478C-803E-A9DC57426666`, `83CF5F97-F4A1-4FAD-AC09-8E374B559F3A` | CCS | 400 V | OSM 1000 V; Power Electronics NB 60 (1000 V) |
| `EPK-LSB-01482` | Telpark | `38B59398-023C-4D04-B5CC-3F1F7BC6D5D2`, `E38DE958-887D-4961-B903-14366B95607F`, `BC3A73AD-65C6-4C53-AB92-B223254FF1F4`, `9DB3D8F0-76BF-4385-8D00-BC63F7BED40B`, `5EBE8A0A-BC75-4C9B-900D-08387AEE9892`, `08930350-7946-4048-AD20-A5C5770681FE`, `BBDEEE91-B585-47C7-BF34-BED48982EA9A`, `D9196257-78DA-4AE1-BA8B-6A03A6C67174` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_300 + Power Electronics NBw30 (1000 V) |
| `PRI-CBR-00107` | Prio.E Mobility Solutions, Lda | `CBR-00107-02` | CCS | 500 V | OSM 950 V; Hellonext H2 60 (950 V) |
| `PRI-GRD-00027` | Prio.E Mobility Solutions, Lda | `GRD-00027-02` | CCS | 500 V | OSM 1000 V |
| `PRI-RMR-00002` | Prio.E Mobility Solutions, Lda | `RMR-00002-02` | CCS | 500 V | OSM 1000 V |
| `PRI-SAT-00002` | Prio.E Mobility Solutions, Lda | `SAT-00002-01` | CHADEMO | 750 V | OSM 500 V |
| `PRI-VNF-00026` | Prio.E Mobility Solutions, Lda | `VNF-00026-02` | CCS | 500 V | OSM 1000 V |
| `PRI-VNP-00002` | Prio.E Mobility Solutions, Lda | `VNP-00002-01` | CHADEMO | 750 V | OSM 500 V |
| `GLG-MTS-00093` | Galpgeste | `MTS-00093-01` | CCS | 500 V | OSM 1000 V |
| `GLG-VCD-00016` | Galpgeste | `VCD-00016-01`, `VCD-00016-02` | CCS | 500 V | OSM 1000 V |
| `GLG-VCT-00029` | Galpgeste | `VCT-00029-01` | CCS | 500 V | OSM 950 V; Hellonext H2 120 (950 V) |
| `GLG-VCT-00030` | Galpgeste | `VCT-00030-01` | CCS | 500 V | OSM 1000 V |
| `MOT-MTJ-00008` | Mota-Engil Renewing | `MTJ-00008-01` | CCS | 500 V | OSM 920 V; ABB Terra DC Wallbox (1000 V) |
| `MOT-MTJ-00009` | Mota-Engil Renewing | `MTJ-00009-1` | CCS | 500 V | OSM 920 V; ABB Terra DC Wallbox (1000 V) |
| `MOT-MTJ-00037` | Mota-Engil Renewing | `MTJ-00037-01`, `MTJ-00037-02` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ENB-FIG-00042` | Enable Mobility Solutions, S.A. | `FIG-00042-01`, `FIG-00042-02` | CCS | 500 V | OSM 1000 V |
| `ENB-SNT-00188` | Enable Mobility Solutions, S.A. | `SNT-00188-02` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ENB-SNT-00189` | Enable Mobility Solutions, S.A. | `SNT-00189-02` | CCS | 500 V | OSM 750 V; Volt-E ST30STAT (750 V) |
| `CPS-LSB-01325` | Moeve | `LSB-01325-01` | CCS | 375 V | OSM 1000 V; Alpitronic HYC_150 (1000 V) |
| `CPS-MTJ-00139` | Moeve | `MTJ-00139-01` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_300 (1000 V) |
| `CPS-TVD-00096` | Moeve | `TVD-00096-01` | CCS | 375 V | OSM 1000 V; Alpitronic HYC_150 (1000 V) |
| `CPS-VLG-00063` | Moeve | `VLG-00063-01` | CCS | 400 V | OSM 1000 V; Alpitronic HYC_300 (1000 V) |
| `IBD-BJA-00013` | Iberdrola Clientes Portugal, Unipessoal, Lda | `BJA-00013-02` | CCS | 500 V | OSM 1000 V |
| `IBD-CTB-00016` | Iberdrola Clientes Portugal, Unipessoal, Lda | `CTB-00016-02` | CCS | 500 V | OSM 920 V; Efacec HV160 (920 V) |
| `IBD-PTG-00012` | Iberdrola Clientes Portugal, Unipessoal, Lda | `PTG-00012-02` | CCS | 500 V | OSM 1000 V |
| `EVC-AVV-00003` | EVCE POWER, LDA. / MOBISMART | `AVV-00003-01` | CCS | 500 V | OSM 1000 V; i-charging blueberry (1000 V) |
| `EVC-ORM-00014` | EVCE POWER, LDA. / MOBISMART | `ORM-00014-01` | CCS | 400 V | OSM 1000 V; i-charging blueberry (1000 V) |
| `EVC-ORM-00015` | EVCE POWER, LDA. / MOBISMART | `ORM-00015-01` | CCS | 400 V | OSM 1000 V; i-charging blueberry (1000 V) |
| `ATL-BRR-00143` | Atlante Infra Portugal S.A. | `BRR-00143-01`, `BRR-00143-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `ATL-LSB-00651` | Atlante Infra Portugal S.A. | `LSB-00651-01` | CCS | 750 V | OSM 500 V |
| `EVI-SNT-00153` | EVIO - Electrical Mobility | `SNT-00153-01`, `SNT-00153-02` | CCS | 480 V | OSM 950 V; Hellonext H2 120 (950 V) |
| `EVI-TNV-00027` | EVIO - Electrical Mobility | `TNV-00027-01` | CHADEMO | 950 V | OSM 500 V |
| `TRK-SJM-00035` | WOWPLUG | `SJM-00035-03` | CCS | 400 V | OSM 950 V; Hellonext H2 60 (950 V) |
| `TRK-VNT-00006` | WOWPLUG | `VNT-00006-01`, `VNT-00006-02` | CCS | 400 V | OSM 1000 V |
| `PAR-AGD-00044` | Parinox Energia | `AGD-00044-01`, `AGD-00044-02` | CCS | 300 V | OSM 1000 V; Beny BBDC60-D (1000 V) |
| `PAR-VFX-00165` | Parinox Energia | `VFX-00165-01` | CCS | 400 V | OSM 1000 V; Beny BBDC30 (1000 V) |
| `VIS-VIS-00021` | VISACASA - SERVIÇOS DE ASSISTÊNCIA E MANUTENÇÃO GLOBAL S.A. | `VIS-00021-02` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `VIS-VIS-00022` | VISACASA - SERVIÇOS DE ASSISTÊNCIA E MANUTENÇÃO GLOBAL S.A. | `VIS-00022-02` | CCS | 500 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `MOO-LRS-00060` | MOON | `LRS-00060-01` | CCS | 1000 V | OSM 500 V |
| `MOO-LRS-00060` | MOON | `LRS-00060-02` | CHADEMO | 1000 V | OSM 500 V |
| `SDB-BRG-00081` | SodiBraga - Supermercados Lda | `BRG-00081-02` | CCS | 500 V | OSM 1000 V |
| `SDB-BRG-00083` | SodiBraga - Supermercados Lda | `BRG-00083-02` | CCS | 500 V | OSM 1000 V |
| `VEI-EPS-00005` | Veimonte Lda | `EPS-00005-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `VEI-VCD-00040` | Veimonte Lda | `VCD-00040-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-OAZ-00008` | REPSOL PORTUGUESA LDA | `OAZ-00008-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `REP-VRL-00066` | REPSOL PORTUGUESA LDA | `VRL-00066-01` | CCS | 400 V | OSM 950 V; Hellonext H2 60 (950 V) |
| `ATL-CHV-00024` | Atlante Infra Portugal S.a | `CHV-00024-01`, `CHV-00024-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `LUZ-LLE-00267` | LUSIADAENERGIA, S.A. | `LLE-00267-01`, `LLE-00267-02` | CCS | 500 V | OSM 1000 V |
| `ECI-ORM-00046` | Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda | `ORM-00046-01`, `ORM-00046-02` | CCS | 400 V | OSM 1000 V |
| `LOG-CSC-00125` | uCharge | `CSC-00125-01` | CCS | 500 V | OSM 1000 V |
| `EVP-MFR-00025` | EVpower, Charging Solutions Lda | `MFR-00025-01` | CCS | 500 V | OSM 1000 V |
| `SAR-VCT-00042` | Superareosa Supermercados, Lda | `VCT-00042-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `IVP-CMN-00022` | Intervilapraia | `CMN-00022-02` | CCS | 400 V | OSM 750 V; Volt-E ST36STAT (750 V) |
| `EZU-MLD-00013` | Ezu Energia | `MLD-00013-02` | CCS | 500 V | OSM 1000 V |
| `EMA-SCR-00023` | EMACOM - Telecomunicações da Madeira, Unipessoal, Lda | `SCR-00023-03` | CCS | 950 V | OSM 500 V |
| `ACC-GRD-00044` | ACCIONA | `10` | CCS | 400 V | OSM 1000 V |
| `CME-STR-00070` | CME | `STR-00070-01` | CCS | 400 V | OSM 920 V; Ingeteam Rapid 60 (1000 V) |
| `REM-BCL-00050` | REMO | `BCL-00050-02` | CCS | 500 V | OSM 1000 V; Alpitronic HYC_150 (1000 V) |
| `DTE-BMT-00008` | DTE, Instalacoes Especiais | `BMT-00008-01` | CHADEMO | 600 V | OSM 500 V |

### 14b. [BAIXO] Mesma classe, tensão diferente da da tomada no OSM (1929 tomadas em 1013 locais)

Por operador e padrão (o valor do NAP e o da tomada no OSM); a lista por tomada fica em `data/hardware_findings.csv`.

| operador | NAP | OSM | tomadas | locais | exemplos |
|---|---:|---:|---:|---:|---|
| Galp Power OPC | 950 V | 1000 V | 343 | 174 | `GLP-ABF-00061`, `GLP-ABT-00012`, `GLP-ABT-00013` |
| Galp Power OPC | 400 V | 500 V | 60 | 58 | `GLP-ACB-00038`, `GLP-ACB-00039`, `GLP-ACN-00012` |
| Galp Power OPC | 550 V | 950 V | 18 | 9 | `GLP-PNF-00025`, `GLP-PNF-00026`, `GLP-PNF-00027` |
| Galp Power OPC | 900 V | 950 V | 8 | 4 | `GLP-GMR-00113`, `GLP-MMN-00014`, `GLP-PNF-00028` |
| Galp Power OPC | 920 V | 1000 V | 5 | 4 | `GLP-LRA-00134`, `GLP-OER-00082`, `GLP-OER-00085` |
| Galp Power OPC | 1000 V | 950 V | 1 | 1 | `GLP-PNV-00008` |
| Atlante | 400 V | 500 V | 302 | 165 | `ATL-ABF-00109`, `ATL-ACB-00015`, `ATL-ACH-00035` |
| Atlante | 800 V | 1000 V | 5 | 3 | `ATL-BRR-00131`, `ATL-LLE-00178`, `ATL-LLE-00179` |
| Atlante | 600 V | 1000 V | 4 | 2 | `ATL-BGC-00017`, `ATL-BGC-00018` |
| Atlante | 920 V | 1000 V | 1 | 1 | `ATL-ALQ-00017` |
| Atlante | 800 V | 920 V | 1 | 1 | `ATL-VIS-00088` |
| Atlante | 750 V | 1000 V | 1 | 1 | `ATL-VNF-00041` |
| Atlante | 920 V | 750 V | 1 | 1 | `ATL-MAI-00046` |
| REPSOL Portuguesa Lda | 400 V | 500 V | 220 | 148 | `REP-ABF-00035`, `REP-ABT-00036`, `REP-ACH-00008` |
| REPSOL Portuguesa Lda | 800 V | 1000 V | 25 | 15 | `REP-AZB-00034`, `REP-AZB-00035`, `REP-FAR-00086` |
| REPSOL Portuguesa Lda | 800 V | 950 V | 13 | 8 | `REP-CBR-00150`, `REP-LOU-00019`, `REP-LRA-00231` |
| Atlante Infra Portugal, S.A | 400 V | 500 V | 211 | 114 | `ATL-ACH-00026`, `ATL-ACH-00027`, `ATL-ACH-00028` |
| Atlante Infra Portugal, S.A | 600 V | 1000 V | 4 | 2 | `ATL-TND-00011`, `ATL-TND-00012` |
| Atlante Infra Portugal, S.A | 800 V | 1000 V | 2 | 1 | `ATL-LLE-00177` |
| Atlante Infra Portugal, S.A | 1000 V | 750 V | 2 | 1 | `ATL-LRS-00227` |
| Tesla | 470 V | 500 V | 203 | 9 | `TSL-24a78962-ea22-4aa2-ad71-7413f8a68166`, `TSL-381a4acf-82a3-4799-bd23-291aa7c319a6`, `TSL-5d5e47d0-3f5c-41c7-ba6d-d1abae061aba` |
| Tesla | 464 V | 500 V | 2 | 1 | `TSL-fff4f058-9075-4833-96f5-e021cb263344` |
| Powerdot, S.A | 920 V | 1000 V | 57 | 33 | `HRZ-AMD-00102`, `HRZ-BCL-00024`, `HRZ-CSC-00139` |
| Powerdot, S.A | 400 V | 500 V | 29 | 29 | `HRZ-ACB-00021`, `HRZ-AVR-00070`, `HRZ-AVR-00071` |
| Powerdot, S.A | 800 V | 1000 V | 28 | 13 | `HRZ-ACB-00041`, `HRZ-ASL-00037`, `HRZ-CSC-00581` |
| Powerdot, S.A | 950 V | 1000 V | 4 | 2 | `HRZ-CLD-00021`, `HRZ-SXL-00019` |
| Powerdot, S.A | 800 V | 920 V | 3 | 2 | `HRZ-STB-00056`, `HRZ-STB-00130` |
| Powerdot, S.A | 925 V | 920 V | 2 | 1 | `HRZ-VNG-00094` |
| Powerdot, S.A | 750 V | 1000 V | 1 | 1 | `HRZ-BCL-00020` |
| Powerdot, S.A | 900 V | 920 V | 1 | 1 | `HRZ-CTB-00030` |
| Prio.E Mobility Solutions, Lda | 950 V | 1000 V | 83 | 49 | `PRI-ALD-00007`, `PRI-AMT-00037`, `PRI-ARL-00004` |
| Prio.E Mobility Solutions, Lda | 920 V | 1000 V | 24 | 12 | `PRI-ACB-00032`, `PRI-LSB-00846`, `PRI-OBD-00020` |
| Prio.E Mobility Solutions, Lda | 450 V | 500 V | 4 | 2 | `PRI-LLE-00193`, `PRI-TRF-00017` |
| Galpgeste | 950 V | 1000 V | 54 | 28 | `GLG-ACH-00010`, `GLG-BRG-00080`, `GLG-CVL-00010` |
| Galpgeste | 400 V | 500 V | 4 | 4 | `GLG-CLB-00001`, `GLG-CLB-00002`, `GLG-GRD-00007` |
| Galpgeste | 800 V | 950 V | 2 | 1 | `GLG-VIS-00059` |
| Galpgeste | 550 V | 950 V | 2 | 1 | `GLG-VNF-00035` |
| Galpgeste | 900 V | 950 V | 2 | 1 | `GLG-ACB-00009` |
| IONITY GmbH | 920 V | 1000 V | 34 | 6 | `IOY-ABF-00168`, `IOY-ABT-00039`, `IOY-ETR-00026` |
| DTE, Instalacoes Especiais | 950 V | 1000 V | 33 | 27 | `DTE-CVL-00022`, `DTE-CVL-00024`, `DTE-CVL-00025` |
| Mota-Engil Renewing | 950 V | 1000 V | 19 | 10 | `MOT-EVR-00059`, `MOT-LLE-00217`, `MOT-LLE-00218` |
| Mota-Engil Renewing | 920 V | 1000 V | 5 | 4 | `MOT-ALM-00150`, `MOT-CBR-00044`, `MOT-FUN-00025` |
| Helexia II Energy Services, Lda. | 400 V | 500 V | 6 | 5 | `HLX-ABF-00086`, `HLX-FNC-00045`, `HLX-MTS-00135` |
| Helexia II Energy Services, Lda. | 920 V | 1000 V | 5 | 5 | `HLX-LSB-00708`, `HLX-PRT-00257`, `HLX-STR-00046` |
| Helexia II Energy Services, Lda. | 950 V | 1000 V | 2 | 1 | `HLX-PPS-00002` |
| Helexia II Energy Services, Lda. | 1000 V | 950 V | 2 | 1 | `HLX-TVD-00089` |
| Galp Power | 950 V | 1000 V | 14 | 7 | `GLP-LLE-00204`, `GLP-LLE-00207`, `GLP-LLE-00208` |
| WOWPLUG | 400 V | 500 V | 8 | 5 | `TRK-LSB-01076`, `TRK-PCV-00005`, `TRK-SJM-00022` |
| WOWPLUG | 950 V | 1000 V | 2 | 1 | `TRK-SRN-00003` |
| WOWPLUG | 1000 V | 950 V | 2 | 1 | `TRK-CSC-00339` |
| REPSOL PORTUGUESA LDA | 400 V | 500 V | 8 | 6 | `REP-ABT-00037`, `REP-AVR-00046`, `REP-CBR-00151` |
| REPSOL PORTUGUESA LDA | 800 V | 950 V | 2 | 1 | `REP-LOU-00014` |
| EDP Comercial | 400 V | 500 V | 4 | 4 | `EDP-LSB-00400`, `EDP-MCD-00003`, `EDP-MDL-00006` |
| EDP Comercial | 1000 V | 920 V | 3 | 3 | `EDP-LRS-00058`, `EDP-LRS-00228`, `EDP-STR-00022` |
| EDP Comercial | 920 V | 1000 V | 2 | 2 | `EDP-VND-00016`, `EDP-VND-00019` |
| Galp \| Mobiletric | 920 V | 1000 V | 7 | 5 | `MLT-OER-00057`, `MLT-PRT-00136`, `MLT-PRT-00137` |
| Galp \| Mobiletric | 950 V | 1000 V | 1 | 1 | `MLT-PRT-00136` |
| Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda | 920 V | 950 V | 6 | 3 | `ECI-CLD-00025`, `ECI-STB-00059`, `ECI-VNG-00123` |
| Ecoinside - Soluções em Ecoeficiência e Sustentabilidade Lda | 920 V | 1000 V | 2 | 1 | `ECI-ACN-00013` |
| Veimonte Lda | 400 V | 500 V | 6 | 4 | `VEI-EPS-00005`, `VEI-PRT-00211`, `VEI-VCD-00040` |
| Mobiletric | 950 V | 1000 V | 2 | 1 | `MLT-OER-00099` |
| Mobiletric | 920 V | 1000 V | 1 | 1 | `MLT-OER-00038` |
| EMACOM - Telecomunicações da Madeira, Unipessoal, Lda | 950 V | 1000 V | 3 | 2 | `EMA-FNC-00040`, `EMA-MCH-00002` |
| PETROTERMICA ENERGIA, S.A. | 950 V | 1000 V | 3 | 2 | `PTE-EPS-00040`, `PTE-VFR-00078` |
| iHome Lda | 920 V | 1000 V | 2 | 2 | `IHM-ABF-00050`, `IHM-ABF-00051` |
| Original Sunenergy, Lda | 920 V | 1000 V | 2 | 2 | `NRG-EVR-00031`, `NRG-VCT-00041` |
| EVIO - Electrical Mobility | 480 V | 500 V | 2 | 1 | `EVI-LGS-00033` |
| Moeve | 600 V | 1000 V | 2 | 1 | `CPS-ADV-00019` |
| Superareosa Supermercados, Lda | 400 V | 500 V | 1 | 1 | `SAR-VCT-00042` |
| EVCE POWER, LDA. / MOBISMART | 400 V | 500 V | 1 | 1 | `EVC-ORM-00014` |
| Intervilapraia | 400 V | 500 V | 1 | 1 | `IVP-CMN-00022` |
| MOON | 400 V | 500 V | 1 | 1 | `MOO-MOBI-PRT-00089` |
| Loulé Concelho Global, EM | 900 V | 920 V | 1 | 1 | `LCG-LLE-00196` |
| ACCIONA | 400 V | 500 V | 1 | 1 | `ACC-GRD-00044` |
| KLC | 400 V | 500 V | 1 | 1 | `KLS-CSC-00582` |

### 14c. [A CONFIRMAR] O OSM e o catálogo discordam: falta uma fotografia da chapa (9 tomadas em 8 locais)

| local | operador | tomadas | ficha | NAP | equipamento |
|---|---|---|---|---:|---|
| `HLX-ABF-00086` | Helexia II Energy Services, Lda. | `ABF-00086-01` | CCS | 400 V | OSM 500 V; i-charging blueberry (1000 V) |
| `HLX-AVR-00043` | Helexia II Energy Services, Lda. | `AVR-00043-01` | CCS | 500 V | OSM 500 V; i-charging blueberry (1000 V) |
| `HLX-MTS-00135` | Helexia II Energy Services, Lda. | `MTS-00135-01` | CCS | 400 V | OSM 500 V; i-charging blueberry (1000 V) |
| `PRI-CSC-00082` | Prio.E Mobility Solutions, Lda | `CSC-00082-02` | CCS | 500 V | OSM 500 V; Hellonext H2 60 (950 V) |
| `PRI-MTS-00120` | Prio.E Mobility Solutions, Lda | `MTS-00120-02` | CCS | 500 V | OSM 500 V; Hellonext H2 60 (950 V) |
| `GLP-SNT-00241` | Galp Power OPC | `SNT-00241-01`, `SNT-00241-02` | CCS | 950 V | OSM 1000 V; Efacec QC45 (500 V) |
| `HRZ-SXL-00022` | Powerdot, S.A | `SXL-00022-03` | CCS | 500 V | OSM 500 V; Ekoenergetyka Axon Easy 60 (1000 V) |
| `EVP-ARV-00012` | EVpower, Charging Solutions Lda | `ARV-00012-01` | CCS | 550 V | OSM 1000 V; Starcharge Jupiter V2 (500 V) |

## 15. Estações de carregamento do OSM: `ref` e geometria em desacordo

Cada área `amenity=charging_station` do OpenStreetMap agrupa os seus postos de duas maneiras: pelo `ref` da área (a lista dos códigos) e pelos nós `man_made=charge_point` dentro do contorno. Aqui ficam as áreas em que as duas não batem certo (gralha no `ref`, nó fora do sítio, áreas sobrepostas), e os nós com um código MOBI.E que o NAP não publica, para a comunidade do OSM rever. Nada disto se corrige no modelo: as regras estão em `Architecture/Docs/hubs.md`.

**58 áreas:**

| área OSM | no `ref`, sem nó dentro | nó dentro, fora do `ref` | nó dentro, código que o NAP não tem |
|---|---|---|---|
| `way/1346905357` | — | `PRT-00165`, `PRT-00323` | — |
| `way/1347570354` | — | `LRS-00085`, `LRS-00086`, `LRS-00087`, `LRS-00088`, `LRS-00089` | — |
| `way/1347586312` | — | `0001PL0014` | — |
| `way/1347588484` | — | — | `MOBI-MTS-00059`, `MOBI-MTS-00060`, `MOBI-MTS-00061`, `MOBI-MTS-00062`, `MOBI-MTS-00063`, `MOBI-MTS-00064`, `MOBI-MTS-00065`, `MOBI-MTS-00066`, `MOBI-MTS-00067` |
| `way/1347591122` | — | — | `LSB-00847` |
| `way/1360170302` | — | — | `LSB-00075`, `LSB-00077`, `LSB-00082`, `LSB-00086` |
| `way/1360190317` | — | — | `MOBI-LSB-00342`, `MOBI-LSB-00343`, `MOBI-LSB-00353` |
| `way/1360891646` | — | — | `LSB-00485`, `LSB-00486`, `LSB-00487` |
| `way/1367993159` | — | `LSB-00104`, `LSB-91101` | — |
| `way/1367995220` | — | `LSB-00393`, `LSB-00394` | — |
| `way/1370974373` | — | — | `ABF-00102`, `ABF-00105` |
| `way/1387803291` | — | — | `IPS-00001`, `IPS-00002` |
| `way/1390987798` | `ALM-00087` | `ALM-00097` | — |
| `way/1408845399` | — | — | `MOBI-LGA-00001`, `MOBI-LGA-00002`, `MOBI-LGA-00003` |
| `way/1417720008` | — | — | `MOBI-LSB-00031`, `MOBI-LSB-00032` |
| `way/1417846612` | — | — | `MOBI-FIG-00002`, `MOBI-FIG-00003` |
| `way/1419725715` | — | `SNT-00036` | — |
| `way/1429964228` | — | — | `MOBI-LSB-00358`, `MOBI-LSB-00359` |
| `way/1432132717` | — | — | `CSC-00011` |
| `way/1435284343` | — | `CBR-00035`, `CBR-00082` | — |
| `way/1437155167` | — | — | `MOBI-PRT-00057` |
| `way/1437155528` | — | — | `MOBI-MTS-00032`, `MOBI-MTS-00033` |
| `way/1442819450` | — | `AMT-00022` | — |
| `way/1442826460` | — | — | `GMR-00010`, `GMR-00011` |
| `way/1448048239` | — | `MTA-00025` | — |
| `way/1448303175` | — | — | `MOBI-PLM-00004`, `MOBI-PLM-00005`, `MOBI-PLM-00006` |
| `way/1451346292` | `NZR-00035` | — | — |
| `way/1452135553` | — | `AGD-00037` | — |
| `way/1454759312` | — | `LMG-00028`, `LMG-00029` | — |
| `way/1456361908` | — | `OER-00285` | — |
| `way/1461887545` | — | — | `BRR-00015`, `BRR-00018` |
| `way/1461887548` | — | — | `MOBI-STB-00012`, `MOBI-STB-00013` |
| `way/1461898585` | — | — | `CLD-00016`, `CLD-00017` |
| `way/1461906800` | — | — | `CSC-00024`, `CSC-00025` |
| `way/1462096855` | — | — | `MOBI-BRG-00027`, `MOBI-BRG-00028` |
| `way/1462106463` | — | — | `MOBI-LSB-00002`, `MOBI-LSB-00003` |
| `way/1462124087` | — | — | `MOBI-LSB-00608`, `MOBI-LSB-00609`, `MOBI-LSB-00610`, `MOBI-LSB-00611`, `MOBI-LSB-00612`, `MOBI-LSB-00615`, `MOBI-LSB-00616`, `MOBI-LSB-00617`, `MOBI-LSB-00618`, `MOBI-LSB-00619` |
| `way/1466292748` | — | — | `MFR-00005`, `MFR-00006` |
| `way/1468980904` | — | — | `VFX-00110`, `VFX-00111`, `VFX-00112`, `VFX-00113`, `VFX-00114`, `VFX-00115`, `VFX-00116`, `VFX-00117`, `VFX-00118`, `VFX-00119`, `VFX-00120`, `VFX-00121` |
| `way/1482695745` | — | — | `MOBI-OER-00005`, `MOBI-OER-00006` |
| `way/1489120398` | — | — | `MOBI-AMD-00123`, `MOBI-AMD-00126` |
| `way/1489967599` | — | `LSB-00876` | — |
| `way/1491065526` | — | `MOBI-LSB-00756` | — |
| `way/1493855476` | — | `CBR-00173` | — |
| `way/1495799625` | — | — | `MOBI-ALM-00017`, `MOBI-ALM-00018` |
| `way/1495800277` | — | — | `FCT-00003`, `FCT-00004` |
| `way/1495907098` | — | — | `MAI-00086`, `MAI-00087` |
| `way/1495917022` | — | — | `MOBI-PRT-00117` |
| `way/1497675406` | — | — | `CSC-00575` |
| `way/1507867684` | — | `SNT-00229` | — |
| `way/1524773568` | — | `LMG-00007`, `LMG-00008` | — |
| `way/1530173171` | — | — | `VFX-00016` |
| `way/1532271169` | `MGL-00022` | — | `MLG-00022` |
| `way/1544661436` | — | `MFR-00068` | — |
| `way/1548145554` | — | — | `GRD-00022`, `GRD-00023` |
| `way/1567672593` | `0845PL0001`, `0845PR0002` | `2087PL0001`, `2087PR0002` | — |
| `way/1570056840` | — | — | `OBD-00027`, `OBD-00028` |
| `way/1592432344` | — | `PVZ-00050` | — |

**10 postos em duas áreas** (fica na que o tem no `ref`, senão na mais pequena):

| posto | também dentro de |
|---|---|
| `0845PL0001` | `way/1567640910` |
| `0845PR0002` | `way/1567640910` |
| `LSB-00393` | `way/1367995220` |
| `LSB-00394` | `way/1367995220` |
| `LSB-01478` | `way/1366075544` |
| `LSB-91101` | `way/1367993159` |
| `LMG-00007` | `way/1524773568` |
| `LMG-00008` | `way/1524773568` |
| `LMG-00028` | `way/1454759312` |
| `LMG-00029` | `way/1454759312` |
## 16. Postos ao serviço no OSM que o NAP não publica

Postos que o OpenStreetMap mapeia como abertos e ao serviço (`amenity=charging_station` com `access=yes` ou `customers` e `motorcar=yes`; uma área só com um `man_made=charge_point` ao serviço lá dentro) e que nenhum local do NAP tem, nem pelo código nem pelo elemento OSM. Mais 355 só para clientes e sem código (hotéis, Tesla Destination), que aqui só se contam.

### 16a. Com código MOBI.E que o NAP não publica (17)

Saíram do NAP ou nunca lá entraram; ou o código no OSM está errado.

| código | elemento OSM | operador | acesso |
|---|---|---|---|
| `ABF-00100`, `ABF-00101`, `ABF-00102`, `ABF-00103`, `ABF-00104`, `ABF-00105`, `ABF-00106`, `ABF-00107`, `ABF-00108` | `way/1370974373` | Fast Charging Together | yes |
| `AZB-00016` | `way/1370365908` | Moon | customers |
| `AZB-00021` | `node/13072147866` | Moon | customers |
| `CSC-00011` | `way/1432132717` | Câmara Municipal de Cascais | customers |
| `FGR-00001`, `FGR-00002` | `way/1495908570` | Go Charge | customers |
| `FLG-00001` | `node/8308387754` | — | customers |
| `GDM-00069` | `node/13972006425` | Prio.E | yes |
| `GMR-00010`, `GMR-00011` | `way/1442826460` | EDP | customers |
| `GRD-00022`, `GRD-00023` | `way/1548145554` | EDP | yes |
| `GRD-00059`, `GRD-00037`, `GRD-00014` | `node/9847828033` | Acciona | yes |
| `LLE-00055` | `node/8779356629` | Loulé Concelho Global | yes |
| `LSB-00002`, `LSB-00001` | `way/1462100528` | Mobi.E | customers |
| `MAI-00086`, `MAI-00087` | `way/1495907098` | Veimonte | customers |
| `STB-00082` | `node/11813592525` | Fast Charging Together | yes |
| `TCS-00002` | `node/11548088246` | EDP | customers |
| `VNG-00024` | `node/8308456463` | Caetano Baviera | customers |
| `VNG-00024` | `way/1495912799` | Caetano Baviera | customers |

### 16b. Públicos, sem código (20)

| elemento OSM | nome | operador | concelho |
|---|---|---|---|
| `node/10939567581` | — | — | Óbidos |
| `node/11813592526` | Estacionamento Largo da Relva | — | — |
| `node/11861626515` | — | — | — |
| `node/11861626516` | — | — | Idanha-a-Nova |
| `node/11861626517` | — | — | Idanha-a-Nova |
| `way/1355503512` | Régia Douro Park | — | Vila Real |
| `way/1454933946` | — | — | Santa Marta de Penaguião |
| `way/1451160750` | — | C.M. Torres Novas | Torres Novas |
| `node/8286178315` | — | CISE - Centro de Interpretação da Serra da Estrela | Seia |
| `way/1377404519` | Continente Modelo Grândola | Continente | Grândola |
| `way/1595621166` | — | EDP | Coruche |
| `way/1360171804` | El Corte Ingles Lisboa Tesla Destination Charger | El Corte Ingles Lisboa | Lisboa |
| `way/1369386352` | El Corte Ingles de Gaia Tesla Destination Charger | El Corte Ingles de Gaia | Vila Nova de Gaia |
| `node/11098437355` | — | Enforce | Vila Nova da Barquinha |
| `way/1368504889` | — | Evio | Viseu |
| `way/1453379978` | — | Evio | Aveiro |
| `way/1414260075` | — | GAPREI | — |
| `way/1414260599` | — | GAPREI | Tavira |
| `way/1551585252` | Navegantes | Seeligg | Oeiras |
| `way/1226341011` | Alcantarilha Supercharger | Tesla | Faro |
