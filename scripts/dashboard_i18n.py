"""PT->EN translation for the dashboard's pre-rendered HTML blobs.

Single source of truth for the English version of facts/errors/anomalias/hubs/
churn/news panels. Used by `build_dashboard.py`.

Approach: the PT blobs are generated exactly as before; this module maps every
fixed PT phrase to EN and converts PT number formatting (8.357 / 17,5%) to EN
(8,357 / 17.5%). Data values (operator/city names, codes, community notes) are
left untouched.

If you add a NEW fixed PT string to FACTS_HTML/ERRS_HTML/ANOM_HTML/HUBS_HTML/
CHURN_HTML/NEWS_HTML in build_dashboard.py (or to novidades.md bullets, which
feed NEWS_HTML), add its translation to MAP below or the EN
panel will show that phrase in Portuguese.
"""

import re

# Ordered (pt, en) replacements — longest/most-specific first. All entries must
# differ (no-op entries are rejected by the self-check below).
MAP = [
    # ---- FACTS ----
    ('<b>Escala:</b>', '<b>Scale:</b>'),
    (' locais em Lisboa', ' sites in Lisbon'),
    (' locais, ', ' sites, '),
    (' pontos, ', ' points, '),
    (' operadores. Continente ', ' operators. Mainland '),
    (', Açores', ', Azores'),
    ('<b>Concentração:</b>', '<b>Concentration:</b>'),
    ('% dos locais; top 5 operadores ≈ ', '% of sites; top 5 operators ≈ '),
    ('% da rede.', '% of the network.'),
    ('<b>Lisboa domina:</b>', '<b>Lisbon dominates:</b>'),
    ('top 10 concelhos ≈ ', 'top 10 municipalities ≈ '),
    ('% dos locais. Forte enviesamento litoral.', '% of sites. Strong coastal bias.'),
    ('<b>Potência:</b> mediana ', '<b>Power:</b> median '),
    (' kW (AC), média ', ' kW (AC), mean '),
    ('Ultra-rápido &ge;150 kW = ', 'Ultra-fast &ge;150 kW = '),
    ('Nível 1 AFIR 150-350 kW = ', 'AFIR Level 1 150-350 kW = '),
    ('Nível 2 &ge;350 kW = ', 'Level 2 &ge;350 kW = '),
    ('<b>Ocupação instantânea:</b> ', '<b>Instant occupancy:</b> '),
    (' em carregamento de ', ' charging out of '),
    (' ativos (', ' active ('),
    ('AC lento o mais ocupado: ', 'Slow AC the busiest: '),
    ('<b>Dispersão por operador:</b> ocupação de ', '<b>Spread by operator:</b> occupancy from '),
    (') a ', ') to '),
    (' — sinal de desfasamento oferta/procura por rede.', ' — a sign of supply/demand mismatch across networks.'),
    ('<b>Energia verde:</b> ', '<b>Green energy:</b> '),
    (' marcados como energia verde.', ' flagged as green energy.'),
    ('<b>Tarifário OPC (uso do posto, não preço da energia):</b> 3 componentes (taxa fixa + €/kWh + €/min); a componente indexada a €/kWh vale em média ≈ ',
     '<b>OPC tariff (pole usage, not energy price):</b> 3 components (flat fee + €/kWh + €/min); the €/kWh-indexed component averages ≈ '),
    (' a zero), variando muito por operador. A energia em si é faturada pelo CEME do condutor — só em ad-hoc/fora MOBI.E o OPC cobra o valor final do carregamento.',
     ' at zero), varying widely by operator. The energy itself is billed by the driver\u2019s CEME — only for ad-hoc/off-MOBI.E charging does the OPC bill the final amount.'),
    ('<b>Regime por posto (brands_accepted):</b> ', '<b>Regime per point (brands_accepted):</b> '),
    (' pontos com CEME e tarifa MOBI.E, ', ' points with CEME and MOBI.E tariff, '),
    (' com CEME mas sem tarifa no ficheiro MOBI.E, ', ' with CEME but no tariff in the MOBI.E file, '),
    (' sem CEME (brands_accepted vazio). Nestes últimos o NAP traz um único valor (pricePerDeliveryUnit) sem política que o qualifique: mostrado com asterisco (*), significado não declarado.',
     ' without CEME (empty brands_accepted). For these NAP carries a single value (pricePerDeliveryUnit) with no qualifying pricing policy: shown with an asterisk (*), meaning undeclared.'),
    ('<b>Saúde da rede no snapshot:</b> ', '<b>Network health at snapshot:</b> '),
    (" pontos 'removed' (", " 'removed' points ("),
    (" 'outOfOrder' (", " 'outOfOrder' points ("),
    (" 'unknown' (", " 'unknown' points ("),
    ('não utilizável nesse momento.', 'unusable at that moment.'),
    ('(em declínio, só em unidades multi-connector).', '(declining, only on multi-connector units).'),
    ('<b>Setor público:</b> municípios operam como OPC (', '<b>Public sector:</b> municipalities operate as OPCs ('),
    ('<b>Registo OPC limpo:</b> os ', '<b>Clean OPC registry:</b> all '),
    (' códigos ativos resolvem para uma entidade (DGEG); ',
     ' active codes resolve to an entity (DGEG); '),
    (' combos código/operador com reconhecimento DGEG.', ' code/operator combos with DGEG recognition.'),
    (' códigos de marca na rede vs ', ' brand codes on the network vs '),
    (' registados DGEG; ', ' DGEG-registered; '),
    (' códigos são simultaneamente OPC e CEME (espaço de código partilhado).',
     ' codes are both OPC and CEME (shared code space).'),
    ('<b>Validação cruzada:</b> potência NAP vs MOBI.E concorda em ',
     '<b>Cross-validation:</b> NAP vs MOBI.E power agrees on '),
    ('% dos pontos (só ', '% of points (only '),
    (' divergem &gt;30%) — boa notícia para a fiabilidade geral.',
     ' diverge &gt;30%) — good news for overall reliability.'),
    ('<b>Tesla (novidade no NAP):</b> ', '<b>Tesla (new to the NAP):</b> '),
    (' pontos Supercharger (CCS Combo2, até ', ' Supercharger points (CCS Combo2, up to '),
    (' kW), com estado dinâmico mas ainda sem tarifário OPC na MOBI.E.',
     ' kW), with dynamic status but still no OPC tariff at MOBI.E.'),
    ('<b>Cross-check OSM (comunidade):</b> o dump Overpass do autor do mapa "Postos de Carregamento v2.1" cobre ',
     '<b>OSM cross-check (community):</b> the Overpass dump by the author of the "Postos de Carregamento v2.1" map covers '),
    (' sites NAP (~', ' NAP sites (~'),
    (' têm pagamento ad-hoc por cartão no OSM não refletido no <code>auth_methods</code> do NAP.',
     ' have ad-hoc card payment in OSM not reflected in the NAP <code>auth_methods</code>.'),
    # ---- ERRORS ----
    ('Tensão / corrente / potência inconsistentes (NAP estático)',
     'Voltage / current / power mismatch (static NAP)'),
    ('das tomadas (', 'of connectors ('),
    (') têm potência declarada que não bate com V×I (&gt;25% de diferença). Destas, ',
     ') declare power inconsistent with V×I (&gt;25% off). Of these, '),
    (' declaram potência <b>acima</b> da capacidade elétrica (fisicamente impossível), ex. 1200 V × 600 A = 720 kW declarados como 200 kW. Valores suspeitos no dataset: tensões de 1200 V e 3600 V, correntes de 600 A.',
     ' declare power <b>above</b> electrical capacity (physically impossible), e.g. 1200 V × 600 A = 720 kW declared as 200 kW. Suspicious values in the dataset: 1200 V and 3600 V voltages, 600 A currents.'),
    ('2. Potência NAP vs MOBI.E em contradição (', '2. NAP vs MOBI.E power contradiction ('),
    ('As duas fontes oficiais divergem &gt;30%.', 'The two official sources diverge &gt;30%.'),
    ('sem dados)', 'no data)'),
    ('O MOBI.Data publica a potência máxima do posto repetida em todas as tomadas, por isso deixou de haver uma potência por tomada para comparar com o NAP.',
     'MOBI.Data publishes the station maximum repeated on every socket, so there is no longer a per-socket power to compare with the NAP.'),
    ('Ex.: ', 'E.g.: '),
    ('(ex. `', '(e.g. `'),
    ('3. Estado duplicado / contraditório no feed dinâmico',
     '3. Duplicate / contradictory status in the dynamic feed'),
    (' pontos aparecem 2–3× no <code>evActualStatus</code> com estados diferentes',
     ' points appear 2–3× in <code>evActualStatus</code> with different statuses'),
    (' aparece como ', ' shows as '),
    (' e como ', ' and as '),
    (' linhas a mais no ficheiro.', ' extra rows in the file.'),
    ('Nenhum ponto repetido dentro do mesmo site. ', 'No point repeated within the same site. '),
    ('Ids de ponto reutilizados entre sites: ', 'Point ids reused across sites: '),
    (' pontos distintos em sites diferentes, no estático e no dinâmico. O id só é único dentro do site.',
     ' distinct points on different sites, in both the static and dynamic feeds. The id is only unique within its site.'),
    ('`) identificam ', '`) identify '),
    ('4. Fragmentação de nomes de operadores (NAP)', '4. Operator name fragmentation (NAP)'),
    ('A mesma entidade legal com múltiplas grafias (', 'The same legal entity under multiple spellings ('),
    (' operadores afetados): ', ' operators affected): '),
    (', Atlante (6 variantes), Iberdrola (3), REPSOL (maiúsculas/minúsculas). Torna a agregação por operador frágil.',
     ', Atlante (6 variants), Iberdrola (3), REPSOL (upper/lower case). Makes aggregation by operator fragile.'),
    ('5. NUTS apenas nível 1', '5. NUTS level 1 only'),
    ('Só NUTS1 (PT1/PT2/PT3) no estático; sem NUTS2/NUTS3, que o esquema DATEX II suporta e o enquadramento AFIR/INSPIRE prevê.',
     'Only NUTS1 (PT1/PT2/PT3) in the static feed; no NUTS2/NUTS3, which the DATEX II schema supports and the AFIR/INSPIRE framework foresees.'),
    ('<code>usage_type</code> em falta', '<code>usage_type</code> missing'),
    (' sem tipo de utilização.', ' with no usage type.'),
    ('7. Ids de tomada (EVSE) MOBI.E inconsistentes', '7. Inconsistent MOBI.E socket (EVSE) ids'),
    (" tomadas com ids só numéricos ('97', '98'…), fora de qualquer formato; ",
     " sockets with bare numeric ids ('97', '98'…), outside any format; "),
    ('mistura de formatos com e sem prefixo PT-/operador e com e sem zero à esquerda no número da tomada.',
     'mixed formats with and without a PT-/operator prefix and with and without a leading zero in the socket number.'),
    ('8. Tensões placeholder, em falta ou impossíveis e falso trifásico (NAP estático)',
     '8. Placeholder, missing or impossible voltages and fake three-phase (static NAP)'),
    (' tomadas DC declaram 750 V ou 600 V, valores de reserva da era CHAdeMO; ',
     ' DC sockets declare 750 V or 600 V, CHAdeMO-era placeholder values; '),
    (' tomadas declaradas <code>mode3AC3p</code> têm tensão monofásica e menos de 11 kW, quando um trifásico real tem pelo menos 12 kW. Os próprios operadores já assinalaram ambas as classes como erro no tracker PCVE (171 e 199 linhas). Mais ',
     ' sockets declared <code>mode3AC3p</code> have single-phase voltage and under 11 kW, while real three-phase is at least 12 kW. Operators themselves have already flagged both classes as errors in the PCVE tracker (171 and 199 rows). Plus '),
    (' tomadas DC sem tensão declarada e ', ' DC sockets with no declared voltage and '),
    (' acima de 1500 V, o limite da baixa tensão em DC. Lista por tomada em errors.md, secções 8a a 8d.',
     ' above 1500 V, the limit of low voltage in DC. Per-socket list in errors.md, sections 8a to 8d.'),
    ('9. Preços anómalos', '9. Anomalous prices'),
    ('Taxa fixa até ', 'Flat fee up to '),
    (' €/carga; no NAP dinâmico <code>pricePerChargingTime</code> até ',
     ' €/charge; in dynamic NAP <code>pricePerChargingTime</code> up to '),
    (' pontos &gt;1 €/min, provável erro de unidade €/min vs €/hora); energia a 0 €/kWh combinada com taxa fixa &gt;0 em ',
     ' points &gt;1 €/min, likely a €/min vs €/hour unit error); energy at 0 €/kWh combined with flat fee &gt;0 on '),
    (' pontos (suspeito de dados incompletos).', ' points (suspected incomplete data).'),
    ("10. Pontos 'removed' ainda no inventário estático", "10. 'removed' points still in the static inventory"),
    (" marcados 'removed' no dinâmico continuam listados como infraestrutura ativa no estático.",
     " flagged 'removed' in the dynamic feed are still listed as active infrastructure in the static feed."),
    ('11. Localização: coordenadas vs concelho', '11. Location: coordinates vs municipality'),
    ('Verificação contra os limites oficiais de concelho (CAOP + spot-check Nominatim): ',
     'Check against official municipality boundaries (CAOP + Nominatim spot-check): '),
    (' têm coordenadas fora do concelho implicado pelo código do site_id (formato <code>operador-código-nº</code>, código = concelho). Os códigos são de concelho, não de distrito (ex. PLM = Palmela, BRR = Barreiro). As subsecções 11a/11b abaixo são geradas por <code>scripts/concelho_check.py</code>.',
     ' have coordinates outside the municipality implied by the site_id code (format <code>operator-code-nº</code>, code = municipality). The codes are municipalities, not districts (e.g. PLM = Palmela, BRR = Barreiro). Subsections 11a/11b below are generated by <code>scripts/concelho_check.py</code>.'),
    ('12. Dúvidas da comunidade OSM/umap (cross-check externo)',
     '12. OSM/umap community doubts (external cross-check)'),
    ('O mapa "Caça aos Postos de Carregamento" (umap, OSM) lista pontos onde a comunidade não confirma a existência/localização de carregadores; vários "nada no local" ficam a ≤500 m de sites listados como ativos no NAP. Lista completa e operadores divergentes no mapa OSM v2.1 em <code>data/osm_umap_findings.md</code> (gerado por <code>scripts/osm_umap.py</code>).',
     'The "Caça aos Postos de Carregamento" map (umap, OSM) lists points where the community cannot confirm chargers exist or their location; several "nothing on site" reports sit within ≤500 m of sites listed as active in the NAP. Full list and divergent operators for the OSM v2.1 map in <code>data/osm_umap_findings.md</code> (generated by <code>scripts/osm_umap.py</code>).'),
    # ---- anomalias (weekly agent) ----
    ('Relatório do agente semanal de anomalias — <b>', 'Weekly anomaly-agent report — <b>'),
    ('</b> (lag de uma semana face ao snapshot acima): <b>', '</b> (one week behind the snapshot above): <b>'),
    ('</b> pontos fisicamente impossíveis e <b>', '</b> physically impossible and <b>'),
    ('</b> suspeitos (somas por OPC). Top 5 OPCs por impossíveis:',
     '</b> suspect (sums by OPC). Top 5 OPCs by impossible:'),
    ('<th class="l">OPC</th><th>pontos</th><th>impossíveis</th><th>suspeitos</th>',
     '<th class="l">OPC</th><th>points</th><th>impossible</th><th>suspect</th>'),
    ('→ Ler o relatório completo no GitHub (por OPC, com evidências)',
     '→ Read the full report on GitHub (by OPC, with evidence)'),
    # ---- hubs ----
    (' postos acima de ', ' sites above '),
    (' por potência total = soma dos máximos de cada ponto; não é potência simultânea).',
     ' by total power = sum of each point\u2019s maximum; not simultaneous power).'),
    ('<th class="l">Site</th><th class="l">Nome</th><th class="l">Cidade</th><th class="l">Operador</th><th>pontos</th><th>kW total</th><th>kW máx/ponto</th>',
     '<th class="l">Site</th><th class="l">Name</th><th class="l">City</th><th class="l">Operator</th><th>points</th><th>total kW</th><th>max kW/point</th>'),
    # ---- churn ----
    ('Rotatividade de OPCs desde <b>', 'OPC churn since <b>'),
    (' (top 15 de ', ' (top 15 of '),
    (').<br>Limiares: entrada/saída sempre; variação só se |Δpontos| ≥ 20 e ≥ 20%.',
     ').<br>Thresholds: entries/exits always; change only if |Δpoints| ≥ 20 and ≥ 20%.'),
    ('<th class="l">OPC</th><th>estado</th><th>sites</th><th>pontos</th><th class="l">nota</th>',
     '<th class="l">OPC</th><th>status</th><th>sites</th><th>points</th><th class="l">note</th>'),
    # ---- news (weekly network diff) ----
    ('Novidades da rede (', 'Network news ('),
    ('ver novidades.md no GitHub', 'see novidades.md on GitHub'),
    ('<b>Estreias:</b>', '<b>Debuts:</b>'),
    ('novos locais em funcionamento', 'new sites in operation'),
    ('novo local em funcionamento', 'new site in operation'),
    ('locais reativados (', 'reactivated sites ('),
    ('local reativado (', 'reactivated site ('),
    ('reativados (', 'reactivated ('),
    ('reativado (', 'reactivated ('),
    ('<b>Saídas:</b>', '<b>Departures:</b>'),
    ('locais saíram da rede ou foram desligados', 'sites left the network or were switched off'),
    ('local saiu da rede ou foi desligado', 'site left the network or was switched off'),
    ('entrou na rede (', 'joined the network ('),
    ('saiu da rede', 'left the network'),
    ('<b>Recorde:</b> nova tomada mais potente: ', '<b>Record:</b> most powerful new outlet: '),
    ('<b>Recorde:</b> novo hub mais potente: ', '<b>Record:</b> most powerful new hub: '),
    ('<b>Recorde:</b> novo máximo de tomadas por local: ', '<b>Record:</b> new max outlets per site: '),
    ('(antes ', '(previously '),
    ('<b>Maior estreia:</b> ', '<b>Biggest debut:</b> '),
    (' no total.', ' in total.'),
    ('<b>Cidade em alta:</b> ', '<b>Trending city:</b> '),
    (' estreia.', ' debut.'),
    (' estreias.', ' debuts.'),
    ('<b>Balanço:</b> ', '<b>Balance:</b> '),
    (' locais (', ' sites ('),
    (' local (', ' site ('),
    ('% em módulo), ', '% in absolute terms), '),
    (' pontos face à semana anterior.', ' points since last week.'),
    (' ponto face à semana anterior.', ' point since last week.'),
    (' locais)', ' sites)'),
    (' local)', ' site)'),
    (' pontos e ', ' points and '),
    (' com ', ' with '),
    (' restantes)', ' remaining)'),
    ('<b>Semana calma:</b> sem estreias, saídas, movimentos de OPCs ou recordes.',
     '<b>Quiet week:</b> no debuts, departures, OPC moves or records.'),
    ('<b>Baseline:</b> primeiro censo da rede (', '<b>Baseline:</b> first network census ('),
    ('A partir da próxima semana há diffs.', 'Diffs start next week.'),
    # ---- generics (last) ----
    (' pontos)', ' points)'),
    (' pontos (', ' points ('),
    (' tomadas (', ' connectors ('),
    ('(ex. PLM', '(e.g. PLM'),
]

_CONN_LI = re.compile(r'<li><b>Connectors:</b>.*?</li>', re.S)
_EN_THOUSANDS = re.compile(r'\d{1,3}(?:,\d{3})+')
_PT_THOUSANDS = re.compile(r'(\d)\.(\d{3})(?!\d)')
_PT_DECIMAL = re.compile(r'(\d),(\d)')


def _convert_numbers(s):
    """PT number formatting -> EN. The Connectors <li> is shielded by the
    caller: its numbers are already EN (12,423 / 59.4%)."""
    return _PT_THOUSANDS.sub(
        r'\1,\2', _PT_DECIMAL.sub(r'\1.\2', s))


def translate_html_blob(pt_html):
    """Translate a PT blob (facts/errors/anom/hubs/churn) to EN."""
    if not pt_html:
        return pt_html
    m = _CONN_LI.search(pt_html)
    shield = None
    if m:
        shield = m.group(0)
        pt_html = pt_html[:m.start()] + '\x00CONN\x00' + pt_html[m.end():]
    out = pt_html
    for pt, en in MAP:
        out = out.replace(pt, en)
    out = _convert_numbers(out)
    if shield is not None:
        out = out.replace('\x00CONN\x00', shield)
    return out


def self_check():
    """Fail loudly if MAP contains no-op entries (pt == en)."""
    bad = [(pt, en) for pt, en in MAP if pt == en or not pt]
    if bad:
        raise ValueError(f'dashboard_i18n.MAP has {len(bad)} no-op/empty entries: {bad[:3]}')
    seen = set()
    dupes = [pt for pt, _ in MAP if pt in seen or seen.add(pt)]
    if dupes:
        raise ValueError(f'dashboard_i18n.MAP has duplicate pt entries: {dupes}')


self_check()
