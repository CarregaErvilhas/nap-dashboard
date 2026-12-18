# Postos PT — EV charging network (Portugal)

Analysis of Portugal's EV charging network from official public data sources. The goal:

- Extract and cross-reference data from several sources (NAP MOBI.E, OPC tariff, DGEG registries, OSM/umap)
- Build a **static site** (`site/`) to find chargers and explore the network
- Produce a list of **interesting facts** and a list of **reportable errors** for the data owners

## Data sources

| Source | Description | File |
|-------|-----------|----------|
| NAP MOBI.E (DATEX II 3.3) | Static inventory of sites/points | `data/evChargingInfra_latest.xml` |
| NAP MOBI.E (DATEX II 3.3) | Dynamic status (state, prices) | `data/evActualStatus_latest.xml` |
| MOBI.Data OPC tariff | Per-point tariffs (€/kWh, €/min, flat fee) | `data/mobie_tariffs.json` + `data/mobie_stations.json` → `data/mobie_tarifas.csv` |
| DGEG | Recognised OPC and CEME lists | `data/dgeg_opc.csv`, `data/dgeg_ceme.csv` |
| OSM/umap (community) | Overpass dump of the "Postos de Carregamento v2.1" map + "Caça aos Postos" umap | `data/umap_cache/`, `data/osm_umap.csv` |
| PCVE error tracker | Defects reported by the data owners, per operator/asset | `data/pt_pcve_errors.xlsx` (see note below) |

## Results

**Live demo:** <https://postos.ocarroeletrico.com/> (custom domain via CNAME; published by `.github/workflows/pages.yml`; network data regenerated every 6 h by `.github/workflows/refresh.yml`, last 24 h and per-site history hourly by `hourly.yml`, and weekly report on Mondays 06:00 UTC).

- **`site/`** — static site with seven main pages (`index.html`, `confirmar.html`, `rede.html`, `explorar.html`, `operadores.html`, `estados.html`, `grupo.html`), plus auxiliary pages (`privacidade.html`, `404.html`) and generated share pages (`/posto-*.html`, `/local-*.html` at deploy), no external libraries (except the on-demand detailed map), with the data in `site/data/*.json` (local preview: `python3 -m http.server --directory site`; `file://` does not work because the pages fetch the JSON). **Bilingual PT/EN**: Portuguese for Portuguese-language browsers, English for everyone else (PT|EN button top-right persists the choice; `?lang=pt|en` forces a language); auto/light/dark theme and vision options (colour-blind, high contrast) under the “Settings” cog. On phones, Find, Unconfirmed, Network, Explore and Operators sit in a tab bar at the bottom.
- **Find** (`index.html`): for drivers. Search by town, operator or code, "Near me" (geolocation stays on the device), quick filters, a card per site with one status mark per socket, detail with sockets, operator fees, payment and "Directions" links (Google Maps, OpenStreetMap), and a canvas map.
- **Unconfirmed** (`confirmar.html`): what someone can go and check on site, map first: chargers with open doubts in OpenStreetMap (`fixme`) and possible new chargers from the “Caça aos Postos de Carregamento” map by Alexandre Moleiro, used with his permission. Each card links to the charger’s page on olh'o'posto, for comments and photos; when olh'o'posto has no page for it yet (no `oop`), the card only offers sending the first photo, which creates it.
- **Network** (`rede.html`): community statistics (KPIs, news, bar charts as tables, history, hubs, facts).
- **Explore** (`explorar.html`): cross-filters over every socket (operator, municipality, power, plug, region, price, payment, status), with live status, a map, fees and trends over time (from the AmpereArchive).
- **Operators** (`operadores.html`): for the OPCs. Weekly anomaly report per operator (from `Agents-outputs/anomalias-results.md`), OPC churn and reportable errors.
- **The group** (`grupo.html`): the other sites of the O Carro Elétrico group, each with its mascot, a description and links to the site and to GitHub.
- **`facts.md`** — interesting facts about the network.
- **`errors.md`** — errors worth reporting to the data owners (includes community OSM/umap doubts and operator/payment divergences).
- **Machine-readable data** — the network model, the last 24 h and the per-site history as public JSON; the consumer guide is [`docs/data-consumers.md`](docs/data-consumers.md).

## Running

Requires Python 3.11+ with `pandas` and `lxml`. On machines where system pip is blocked (e.g. PEP 668), use a venv:

```bash
python3 -m venv venv
venv/bin/pip install pandas lxml
```

Pipeline (in dependency order):

```bash
bash scripts/fetch_data.sh            # download fresh data from official origins
venv/bin/python scripts/nap_etl.py    # NAP XML -> static/dynamic CSVs
venv/bin/python scripts/check_quality.py   # quality validation
venv/bin/python scripts/summary.py         # numeric summary
venv/bin/python scripts/mobie_join.py      # join NAP + MOBI.E tariff -> data/nap_opc_points.csv
venv/bin/python scripts/dgeg_lists.py      # DGEG OPC/CEME from the web pages
venv/bin/python scripts/dgeg_crossref.py   # resolve OPC codes -> DGEG entities
venv/bin/python scripts/nap_static_checks.py # placeholder/missing/impossible voltages + fake three-phase -> errors.md item 8
venv/bin/python scripts/concelho_check.py    # validate coordinates vs CAOP concelho
venv/bin/python scripts/osm_umap.py          # cross-reference NAP with OSM/umap (community)
venv/bin/python scripts/make_pt_outline.py   # generate assets/pt_outline.json (map)
venv/bin/python scripts/tracker_sync.py  # PCVE tracker -> OPC registry + labelled errors
venv/bin/python scripts/tracker_checks.py # tracker + NAP -> errors.md item 13
venv/bin/python scripts/ohmigo_dataset.py data data/ohmigo_chargers.json  # the network model (read by the site and ohmigo)
bash scripts/fetch_charger_models.sh       # community catalogue of charger models (public Google Doc URL in the script)
venv/bin/python scripts/hardware_checks.py # NAP DC voltage vs installed equipment -> errors.md item 14
venv/bin/python scripts/build_dashboard.py # generate site/, facts.md, errors.md
python3 scripts/model_parity.py            # the site shows what the model says
```

`build_dashboard.py` reads all intermediate CSVs, writes the data to `site/data/*.json` and renders the pages from `assets/site/` into `site/` (via `scripts/site_data.py` and `scripts/build_site.py`). To re-render the pages without the CSVs, from the committed `site/data`: `python3 scripts/build_site.py`. `scripts/validate_site.py` validates the result.

## Automated agents

System prompts live in `Agents/` (one `.md` file each) and the reports they produce in `Agents-outputs/`. See `Agents/AGENTS.md` for details.

To run the anomaly agent (static NAP data → per-OPC report), paste this into a new OpenCode session with cwd at the repo root:

```text
Follow strictly the system prompt in Agents/anomalias.md and execute it
on the current data. Write the report to
Agents-outputs/anomalias-results.md in the exact format defined in the prompt.
```

After adding or editing an agent, validate the eval:

```bash
python3 scripts/check_agents.py
```

## Main files

| File | Role |
|----------|------|
| `scripts/nap_etl.py` | NAP XML parser (static + dynamic) to CSV |
| `scripts/opc_tariffs.py` | The one NAP↔MOBI.E join of the OPC fees (by `site_external_id` + plug) |
| `scripts/mobie_join.py` | One value per fee component, for the statistics -> `data/nap_opc_points.csv` |
| `scripts/ohmigo_dataset.py` | The network model (`data/ohmigo_chargers.json`): what the site and ohmigo show about each charger |
| `scripts/model_parity.py` | Fails the refresh if the site and the network model disagree |
| `scripts/dgeg_crossref.py` | OPC code → entity resolution (fuzzy match) |
| `scripts/nap_static_checks.py` | Rules on the static NAP alone -> `errors.md` item 8 (placeholder, missing or impossible voltages, fake three-phase) |
| `scripts/hardware_checks.py` | NAP DC voltage vs installed equipment (socket on OSM + model in the community catalogue) -> `errors.md` item 14 |
| `scripts/concelho_check.py` | Coordinate validation vs CAOP concelho boundaries |
| `scripts/osm_umap.py` | Community OSM/umap cross-check (operators, payment, doubts) |
| `scripts/fetch_tracker.sh` | Downloads the PCVE error tracker (no CI credentials; URL kept in a secret) |
| `scripts/tracker_sync.py` | Tracker xlsx -> authoritative OPC registry + labelled defect set |
| `scripts/tracker_checks.py` | Tracker + NAP cross-check -> `errors.md` item 13 (OPC identity, removed assets) |
| `scripts/make_pt_outline.py` | Portugal outline for the SVG map (from CAOP) |
| `scripts/check_quality.py` | Physical/schema sanity checks |
| `scripts/build_dashboard.py` | Computes the data and generates `site/` + facts/errors |
| `scripts/site_data.py`, `scripts/build_site.py` | Split the data into `site/data/*.json` and render the pages (or re-render `site/` without CSVs) |
| `scripts/stage_network.py`, `scripts/share_pages.py`, `scripts/pick_artifact.sh` | Stage the `network` artifact, build `/posto-*.html` and `/local-*.html` share pages, and pick trusted CI artifacts |
| `scripts/archive_stats.py`, `scripts/explore_history.py`, `scripts/explore_years.py` | AmpereArchive stats, Explorar time series (`site/data/history.json`), and monthly aggregate (`site/data/years.json`) |
| `scripts/network_24h.py`, `scripts/site_history.py` | Last 24 h changes (`hourly.yml`) and per-site history in 256 shards (`hourly.yml`) |
| `scripts/charger_photos.py`, `scripts/station_areas.py` | Photo index/thumbnails and grouping sites into station areas |
| `scripts/validate_site.py` | Validates `site/` (JSON, schema, JS, CSP, no `innerHTML`) |
| `assets/site/` | Site source: pages, partials, CSS, JS |
| `brand/` | The group's kit ([Brand](https://github.com/CarregaErvilhas/Brand) submodule): mascots, `install.js`, Nunito font and the group page's text. `git submodule update --init` |
| `assets/pt_outline.json` | PT outline polygons + district/island labels for the map (~566 KiB; ~192 KiB gzip) |
| `assets/schemas/*.xsd` | DATEX II 3.3 schemas © CEN (enum source; see `assets/schemas/README.md`, re-fetch `scripts/fetch_schemas.sh`) |
| `SKILL.md` | Reusable skill with all knowledge and the pipeline |

## Intermediate data (CSV)

Everything fetched or derived lives in `data/`, which is gitignored without exceptions. The repo root holds only code, docs and deliverables.

`sites`, `points`, `status`, `pricing` (NAP output), `nap_opc_points` (NAP +tariffs), `nap_opc_registry` (OPC code→entity), `mobie_tarifas`, `dgeg_*`.

From the PCVE error tracker: `opc_registry_authority` (PartyId/PartyCode/name, 99 CPOs), `tracker_errors` (3153 labelled defects) and `tracker_meta` (date+sha256). These are always re-extracted from the source xlsx on each run and **never versioned** — they are third-party data with no reuse licence. If the tracker cannot be fetched, errors.md simply has no tracker item. See `THIRD-PARTY-NOTICES.md`.

The charger-model catalogue (`data/charger_models.txt`, a community Google Doc) follows the same rule: fetched on every run and never versioned. Without it, item 14 falls back to socket voltages from OSM alone.

## Engineering notes / pitfalls

- The NAP↔MOBI.E join uses `site_external_id` (= MOBI.E id) + the last segment of `point_id` (the plug, int-normalized). **Do not** join on raw `point_external_id`: the `PT*op*[E]*reg*num*tom` format is inconsistent (glued `E` prefix, variable segment count).
- `brands_accepted` in NAP is the per-point global CEME list, **not** an operator discriminator.
- `facilityLocation` lives in the `locationReferencing` namespace, not in `locationExtension`.
- Static CSVs are read with `dtype=str` to avoid losing leading zeros.
- Site JSON: use `allow_nan=False` plus NaN/Inf cleaning, otherwise the browser's `JSON.parse` fails (bug already fixed).
- OSM/umap: the v2.1 map author's dump (`Todos.json`) covers ~96% of NAP sites (8 011/8 357) by MOBI.E code; `man_made=charge_point` nodes carry payment tags that `charging_station` elements lack — consider both. The "Caça aos Postos" umap lists community doubts, including "nothing on site" points ≤500 m from active NAP sites.

## Licence

Own code (`scripts/`, template, docs, analysis): `PolyForm-Noncommercial-1.0.0` — see `LICENSE`.

- Noncommercial use (individuals, hobby, research, education, public/charitable bodies): free to use, modify and share the code and dashboard/site, with credit to <https://postos.ocarroeletrico.com/>.
- Commercial use: requires a separate commercial licence, agreed case by case. Contact: [info@ocarroeletrico.com](mailto:info@ocarroeletrico.com) · [Messenger](https://m.me/OCarroEletricoDotCom).

**Third-party data and schemas are NOT covered by PolyForm** — see `THIRD-PARTY-NOTICES.md`: NAP/MOBI.E (free use with attribution, no commercial use; tariff © MOBI.E), DGEG lists (same), CAOP outline © DGT (CC-BY 4.0), OSM data © OpenStreetMap contributors (ODbL 1.0, share-alike) + v2.1/Caça community maps, DATEX II schemas © CEN. `site/` is a collective work: our code is PolyForm, published data keeps its original licences (attribution in footer + map).

### The name and the art are not licensed

The licences cover the code and the data, not the brand. Not licensed: the name **Postos PT**, the domain, the mascot (the blue map pin with a face and a lightning bolt), its icon and the images made from them (`assets/favicon.svg`, `assets/og.png`, `assets/favicon.ico`, `assets/apple-touch-icon.png` and their copies in `site/`). The mascots in `brand/grupo/` (copied to `site/grupo/`) belong to the group's sites, each one its site's brand (see `THIRD-PARTY-NOTICES.md`). You may use the name to say where the content comes from. A fork needs its own name and art.
