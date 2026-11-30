

Escala: 8.928 locais, 19.848 pontos, 92 operadores. Continente 8.649 (97%), Madeira 143, Açores 100.
Concentração: EDP Comercial (1.694) + Galp Power OPC (1.530) = 36% dos locais; top 5 operadores ≈ 60% da rede.
Lisboa domina: 892 locais em Lisboa (10%); top 10 concelhos ≈ 31% dos locais. Forte enviesamento litoral.
Potência: mediana 22 kW (AC), média 63 kW. DC (mode4) = 8.515 tomadas (43%). Ultra-rápido &ge;150 kW = 2.220 pontos (11%): Nível 1 AFIR 150-350 kW = 1.631, Nível 2 &ge;350 kW = 589.
Ocupação instantânea: 2.946 em carregamento de 17.134 ativos (17%). AC lento o mais ocupado: 19,4% vs DC fast 50-150 kW 18,2%.
Dispersão por operador: ocupação de 6,1% (REPSOL Portuguesa Lda) a 36,5% (Modelo Continente Hipermercados, S.A.) — sinal de desfasamento oferta/procura por rede.
Energia verde: 15.172 pontos (76%) marcados como energia verde.
Tarifário OPC (uso do posto, não preço da energia): 3 componentes (taxa fixa + €/kWh + €/min); a componente indexada a €/kWh vale em média ≈ 0,15 (32% a zero), variando muito por operador. A energia em si é faturada pelo CEME do condutor — só em ad-hoc/fora MOBI.E o OPC cobra o valor final do carregamento.
Regime por posto (brands_accepted): 16.534 pontos com CEME e tarifa MOBI.E, 1.878 com CEME mas sem tarifa no ficheiro MOBI.E, 1.436 sem CEME (brands_accepted vazio). Nestes últimos o NAP traz um único valor (pricePerDeliveryUnit) sem política que o qualifique: mostrado com asterisco (*), significado não declarado.
Saúde da rede no snapshot: 0 pontos 'removed' (0%), 875 'outOfOrder' (4%), 1.437 'unknown' (7%) → ≈12% não utilizável nesse momento.
Connectors: Type2 11,338 (57.0%), CCS Combo2 6,644 (33.4%), CHAdeMO 1,859 (9.4%), CEE 16A 38 (0.2%), domesticG 1 (0.0%) (em declínio, só em unidades multi-connector).
Setor público: municípios operam como OPC (Cascais Próxima, EMEL, Loulé Concelho Global, Superguimarães, Santa Cruz).
Registo OPC limpo: os 72 códigos ativos resolvem para uma entidade (DGEG); 88/100 combos código/operador com reconhecimento DGEG.
CEMEs: 55 códigos de marca na rede vs 46 registados DGEG; 28 códigos são simultaneamente OPC e CEME (espaço de código partilhado).

Tesla (novidade no NAP): 9 sites / 192 pontos Supercharger (CCS Combo2, até 500 kW), com estado dinâmico mas ainda sem tarifário OPC na MOBI.E.
Cross-check OSM (comunidade): o dump Overpass do autor do mapa "Postos de Carregamento v2.1" cobre 8.046 sites NAP (~90%); 232 têm pagamento ad-hoc por cartão no OSM não refletido no `auth_methods` do NAP.
