

Escala: 8.954 locais, 19.894 pontos, 92 operadores. Continente 8.675 (97%), Madeira 143, Açores 100.
Concentração: EDP Comercial (1.693) + Galp Power OPC (1.530) = 36% dos locais; top 5 operadores ≈ 60% da rede.
Lisboa domina: 891 locais em Lisboa (10%); top 10 concelhos ≈ 31% dos locais. Forte enviesamento litoral.
Potência: mediana 22 kW (AC), média 63 kW. DC (mode4) = 8.554 tomadas (43%). Ultra-rápido &ge;150 kW = 2.262 pontos (11%): Nível 1 AFIR 150-350 kW = 1.659, Nível 2 &ge;350 kW = 603.
Ocupação instantânea: 2.915 em carregamento de 17.154 ativos (17%). AC lento o mais ocupado: 20,8% vs DC fast 50-150 kW 16,8%.
Dispersão por operador: ocupação de 7,0% (REPSOL Portuguesa Lda) a 35,7% (Modelo Continente Hipermercados, S.A.) — sinal de desfasamento oferta/procura por rede.
Energia verde: 15.217 pontos (76%) marcados como energia verde.
Tarifário OPC (uso do posto, não preço da energia): 3 componentes (taxa fixa + €/kWh + €/min); a componente indexada a €/kWh vale em média ≈ 0,16 (31% a zero), variando muito por operador. A energia em si é faturada pelo CEME do condutor — só em ad-hoc/fora MOBI.E o OPC cobra o valor final do carregamento.
Regime por posto (brands_accepted): 16.965 pontos com CEME e tarifa MOBI.E, 1.485 com CEME mas sem tarifa no ficheiro MOBI.E, 1.444 sem CEME (brands_accepted vazio). Nestes últimos o NAP traz um único valor (pricePerDeliveryUnit) sem política que o qualifique: mostrado com asterisco (*), significado não declarado.
Saúde da rede no snapshot: 0 pontos 'removed' (0%), 908 'outOfOrder' (5%), 1.412 'unknown' (7%) → ≈12% não utilizável nesse momento.
Connectors: Type2 11,345 (56.9%), CCS Combo2 6,683 (33.5%), CHAdeMO 1,859 (9.3%), CEE 16A 38 (0.2%), domesticG 1 (0.0%) (em declínio, só em unidades multi-connector).
Setor público: municípios operam como OPC (Cascais Próxima, EMEL, Loulé Concelho Global, Superguimarães, Santa Cruz).
Registo OPC limpo: os 75 códigos ativos resolvem para uma entidade (DGEG); 93/105 combos código/operador com reconhecimento DGEG.
CEMEs: 55 códigos de marca na rede vs 46 registados DGEG; 28 códigos são simultaneamente OPC e CEME (espaço de código partilhado).

Tesla (novidade no NAP): 9 sites / 192 pontos Supercharger (CCS Combo2, até 500 kW), com estado dinâmico mas ainda sem tarifário OPC na MOBI.E.
Cross-check OSM (comunidade): o dump Overpass do autor do mapa "Postos de Carregamento v2.1" cobre 8.063 sites NAP (~90%); 233 têm pagamento ad-hoc por cartão no OSM não refletido no `auth_methods` do NAP.
