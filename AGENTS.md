# AGENTS.md — Postos PT (`nap-dashboard`)

Portuguese EV charging network: pipeline (`scripts/`) → network model + static site (`site/`, generated and committed) + reports. Rules only; the manual is in `docs/`. Don't over-engineer.

| Read before touching | |
| --- | --- |
| fetching, pipeline scripts and order, guards, tracker | [docs/pipeline.md](docs/pipeline.md), [references/gotchas.md](references/gotchas.md) |
| `ohmigo_dataset.py`, `chargers.json`, OSM joins | [docs/network-model.md](docs/network-model.md), [references/gotchas.md](references/gotchas.md#openstreetmap) |
| publishing a data file, its JSON shape, `llms.txt` | [docs/data-consumers.md](docs/data-consumers.md) |
| `assets/`, `site/`, front end, map | [docs/site.md](docs/site.md) |
| AmpereArchive, last 24 h, per-site usage | [docs/archive.md](docs/archive.md) |
| `.github/workflows/`, secrets, deploy | [docs/workflows.md](docs/workflows.md) |
| operator names, codes and groups: one table, `assets/site/operators.js` | [docs/pipeline.md](docs/pipeline.md) |
| NAP/MOBI.E joins, prices, operator ids, tracker xlsx | [references/gotchas.md](references/gotchas.md) |
| open work | [docs/plan.md](docs/plan.md) |

## Environment
- Local venv only (PEP 668): `python3 -m venv venv && venv/bin/pip install -r requirements.txt`; call `venv/bin/python` (never an absolute path to this machine's venv), from the repo root (paths are `data/…`).
- `brand/` is a submodule: `git submodule update --init`. Never edit it here.
- Never Read or `cat` the raw XMLs in `data/` (~190 MB); parse with `scripts/nap_etl.py`.

## Build and check
```bash
venv/bin/python scripts/build_dashboard.py   # data + facts/errors + site/
python3 scripts/build_site.py                # pages only, from the committed site/data
venv/bin/python scripts/validate_site.py
python3 -m http.server --directory site      # preview (file:// does not work)
```
Edit `assets/site/`, never `site/` by hand. After any change to `assets/site/*`, `build_dashboard.py` or `build_site.py`, rebuild `site/` and commit it, then validate: `pages.yml` does not rebuild on an assets-only merge.

## Never
- **Tracker data** (third party, no reuse licence, public repo): no `data/tracker_*.csv`, `data/opc_registry_authority.csv` or `data/tracker_meta.json` in git; no copy of the tracker, of its per-row data or of the cross-check's output (its verdicts live in a private repo, not here); nothing of it in the network model; its URL or file id only in the `TRACKER_URL` secret.
- **No data files in git or at the root.** Moving or renaming a data file means updating `DATA_FILES` in `scripts/ci_paths.py`. `data/charger_models.txt` is never committed: use only its numbers (no photos or logos), credited with its link.
- **Front end:** third-party text only as text nodes (`el()`/`md()`), never `innerHTML`; no inline `<script>`, no `style` attributes, don't loosen the CSP in `_head.html`; a new request or `localStorage` key goes into `assets/privacidade.html` (PT and EN).
- **NaN/Inf → null** before the JSON dump (`clean()`); a new fixed PT string in the pre-rendered panels needs a MAP entry in `dashboard_i18n.py`.
- **Never average or compare different kinds of price** (`scripts/price_kinds.py`). **Bump `SCHEMA`** on an incompatible model change: `chargers.json` has readers outside this repo (ohmigo MCP, olh'o'posto).
- **No pushes to `main`**: only the workflows' push App does that.

## Conventions
- New analysis code goes into `scripts/`, not the terminal or /tmp. At least note a throwaway one-liner in `docs/pipeline.md`. One-time migrations leave `scripts/` once they've run: git keeps them.
- PT-PT técnico: **tensão**, nunca "voltagem"; units `V`/`A`/`kW`.
