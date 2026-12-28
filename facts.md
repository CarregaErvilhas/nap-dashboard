

Escala: 9.089 locais, 20.240 pontos, 92 operadores. Continente 8.843 (97%), Madeira 144, Açores 101.
Concentração: EDP Comercial (1.696) + Galp Power (1.676) = 37% dos locais; top 5 operadores ≈ 62% da rede.
Lisboa domina: 919 locais em Lisboa (10%); top 10 concelhos ≈ 31% dos locais. Forte concentração no litoral.
Potência: mediana 22 kW (AC), média 64 kW. DC (mode4) = 8.833 tomadas (44%). Ultrarrápido &ge;150 kW = 2.407 pontos (12%): Nível 1 AFIR 150-350 kW = 1.754, Nível 2 &ge;350 kW = 653.
Ocupação instantânea: 1.204 a carregar em 17.354 ativos (7%). O AC lento é o mais ocupado: 14,6% vs DC rápido 50-150 kW 2,5%.
Dispersão por operador: ocupação de 1,3% (Iberdrola) a 18,9% (WOWPLUG) — sinal de desajuste entre oferta e procura em cada rede.
Energia verde: 14.501 pontos (72%) marcados como energia verde.
Tarifário OPC (uso do posto, não preço da energia): 3 componentes (taxa fixa + €/kWh + €/min); a componente indexada a €/kWh vale em média ≈ 0,16 (31% a zero), variando muito por operador. A energia em si é faturada pelo CEME do condutor — só em ad-hoc/fora MOBI.E o OPC cobra o valor final do carregamento.
Regime por posto (brands_accepted): 17.289 pontos com CEME e tarifa MOBI.E, 1.468 com CEME mas sem tarifa no ficheiro MOBI.E, 1.483 sem CEME (brands_accepted vazio). Nestes últimos o NAP traz um único valor (pricePerDeliveryUnit) sem política que o qualifique: mostrado com asterisco (*), significado não declarado.
Saúde da rede no retrato: 0 pontos 'removed' (0%), 1.037 'outOfOrder' (5%), 1.699 'unknown' (8%) → ≈14% não utilizável nesse momento.
Conectores: Type2 11.414 (56,3%), CCS Combo2 6.965 (34,3%), CHAdeMO 1.858 (9,2%), CEE 16A 38 (0,2%), iec62196T1COMBO 1 (0,0%), domesticG 1 (0,0%) (em declínio, só em unidades com vários conectores).
Setor público: municípios operam como OPC (Cascais Próxima, EMEL, Loulé Concelho Global, Superguimarães, Santa Cruz).
Registo OPC limpo: os 82 códigos ativos correspondem a uma entidade (DGEG); 102/107 combinações código/operador com reconhecimento DGEG.
CEMEs: 58 códigos de marca na rede vs 46 registados na DGEG; 28 códigos são simultaneamente OPC e CEME (espaço de código partilhado).

Tesla (novidade no NAP): 11 locais / 219 pontos Supercharger (CCS Combo2, até 500 kW), com estado dinâmico mas ainda sem tarifário OPC na MOBI.E.
Cruzamento com o OSM (comunidade): o dump Overpass do autor do mapa "Postos de Carregamento v2.1" cobre 8.187 locais do NAP (~90%); 263 têm pagamento ad-hoc por cartão no OSM não refletido no auth_methods do NAP.
