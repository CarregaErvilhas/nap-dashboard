# Plan

Open work only. Remove an item when it is done.

- **A drawn image for `/local-<id>.html`.** The page's preview uses a photo of one of the location's sites, else `og.png`, and puts the figures (sites, sockets, power, operators) in the description. A drawn image with the week's figures would need a rasteriser in `pages.yml` for each of about 1500 locations (`make_og_image.py` uses Chromium), so it waits for a decision. Never the live status: social networks keep a preview for days.
- **PR check coverage.** Run `build_dashboard.py` on fixtures. It needs a versioned sample of the NAP CSVs, which raises the same third-party republication question as `data/tracker_errors.csv` (see `THIRD-PARTY-NOTICES.md`), so it waits for a decision.
