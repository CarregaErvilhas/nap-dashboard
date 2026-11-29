# Plan

Open work only. Remove an item when it is done.

- **Hubs and station areas: grouping sites.** See [Hubs and station areas](#hubs-and-station-areas) below.
- **PR check coverage.** Run `build_dashboard.py` on fixtures. It needs a versioned sample of the NAP CSVs, which raises the same third-party republication question as `data/tracker_errors.csv` (see `THIRD-PARTY-NOTICES.md`), so it waits for a decision.

## Hubs and station areas

Sites are grouped in two levels: the **station area** (the OpenStreetMap `amenity=charging_station` area around one operator's chargers, id `EST-w…`) and the **hub** (a place with several station areas or sites, id `HUB-w…`). What each level is, how its members and name are found, how a grouping is fixed, and what the readers of the model may rely on are in [Architecture `Docs/hubs.md`](https://github.com/CarregaErvilhas/Architecture/blob/main/Docs/hubs.md), the group's one copy. This repo is the only one that decides both levels, and this section is its part of the work. olh'o'posto's part is in its `Docs/plan.md`.

### Model and pipeline

Done: `scripts/hubs.py`, imported by `ohmigo_dataset.py` (it needs the final, OSM positions), writes `stationAreas`, `hubs` and the per-site `stationArea`/`hub`; shape, findings and the manual file in [network-model.md](network-model.md#stationareas-and-hubs). `osm_places.py` `KINDS` gained `highway=services` and `amenity=fuel` (areas only), and its cache keeps unnamed places, which name a hub only by kind and address.

### Site

Done: the "Juntar por local" cards in Procurar, search by location name, and Rede's "Hubs" renamed "Maiores postos" ([site.md](site.md)). Still open: the map markers, the location detail and the share page below.

- **Procurar:** a "Juntar por local" filter, on by default. Each result is the site's location: its hub, else its station area, else the site.
  - A hub card has a status bar per zone. A station area card has one status bar.
  - The sites are behind "Ver os N postos".
  - Search finds a location by its name. Today, searching for the Colombo misses its two Galp sites, which are named only by their code.
- **Map:** one marker per location until a close zoom. The number is the location's sockets and the ring is their status; zooming in opens it into its sites.
- **Location detail:** one view for both levels:
  - a table of operators: sites, free sockets, power, the operator fee without VAT, and an hour of charging at that fee;
  - the hourly occupancy of all the location's sockets, adding up the AmpereArchive per-site files;
  - the zones and sites, any stalls not in the NAP, and the locations and sites nearby.
- **Share page `/local-<id>.html`** for `HUB-…` and `EST-…`, like `/posto-<id>.html` (`share_pages.py`). Its image shows the week's figures, never the live status, which social networks would cache stale.
- **Rede:** the "Hubs" panel today ranks single sites by total power. Rename it "Maiores postos" and keep "Hubs" for these.
- **Strings:** every new fixed PT string gets its `dashboard_i18n.py` MAP entry.
- **Privacy:** everything above is built from the model and served as static files, so there is no new request. A change to that needs the privacy page.
