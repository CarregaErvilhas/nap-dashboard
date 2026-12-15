# Plan

Open work only. Remove an item when it is done.

- **"Por confirmar": comments and pages for every site.** olh'o'posto takes comments only on NAP sites, and has no page for the leads nor for some sites only OSM has. To design there: pages for those sites, comments on sites that are not in the NAP, and perhaps a kind of comment of its own for "this site needs information", apart from the ones about chargers in service. Later, the leads themselves move here from the "Caça aos Postos" map.

- **"Rede elétrica", phase 2: E-REDES capacity per substation.** The overlay's popups already carry E-REDES's installation code (OSM `ref`/`nat_ref`); 457 of the 462 codes in E-REDES's capacity dataset match an OSM substation. Join by that code, never by name or distance. Three open datasets (CC BY 4.0, `e-redes.opendatasoft.com`, no key needed), none with coordinates of HV/MV substations:
  - `carga-na-subestacao`: per HV/MV substation, winter and summer, `disponibilidade` [MVA], the headroom for **load**. This is the figure for "how much a charging hub can draw here".
  - `capacidade-rececao-rnd`: hosting capacity per substation, quarterly and forecast. It is capacity to **inject generation**, not to draw load; label it so, or leave it out.
  - `postos-transformacao-distribuicao`: every MV/LV secondary substation with coordinates, kVA and peak use band (`nivel_utilizacao`). Closest thing to the "ramal" of a hub: the nearest ones to each location.
  A small JSON keyed by code (built in the pipeline, quarterly), read by the popup and by the location detail; the tiles stay as they are. E-REDES's own page uses restricted datasets with a key embedded in the page: don't use them.

- **PR check coverage.** Run `build_dashboard.py` on fixtures. It needs a versioned sample of the NAP CSVs, which raises the same third-party republication question as `data/tracker_errors.csv` (see `THIRD-PARTY-NOTICES.md`), so it waits for a decision.
