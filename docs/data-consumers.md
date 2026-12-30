# Data consumers

How another app, script or agent reads the machine-readable data this project publishes. The producer-side references are [network-model.md](network-model.md) (`chargers.json`), [archive.md](archive.md) (last 24 h and per-site history) and [site.md](site.md) (the site's own JSON). This page is the consumer contract: what is public, how to fetch it, what stays stable and what does not.

There is no REST API. The public interface is a set of JSON files over HTTPS.

## Public files

| What | URL | Produced by | Typical size |
| --- | --- | --- | --- |
| Network model | `https://proximacentauri.ocarroeletrico.com/chargers.json` | `refresh.yml`, 4× a day | ~17 MB plain, ~2 MB gzip |
| Last 24 h changes | `https://proximacentauri.ocarroeletrico.com/changes.json` | `hourly.yml`, hourly | < 2 MB |
| Per-site usage history | `https://proximacentauri.ocarroeletrico.com/data/sites/<00..ff>.json.gz` | `hourly.yml`, hourly | < 3 MB each, gzip |
| Data of the site | `https://postos.ocarroeletrico.com/data/<name>.json` | `pages.yml`, 4× a day | 28 KB to 10 MB |

The first three are on Cloudflare R2 (`proximacentauri`) and are their only public copy. The site JSON is the static site's internal data: it is public and readable, but its keys are shaped for the front end and may change with it. Prefer the R2 files for a stable machine interface.

## Quick start

```bash
# network model (JSON; --compressed lets curl handle Content-Encoding: gzip)
curl -sS --compressed https://proximacentauri.ocarroeletrico.com/chargers.json \
  | jq '{schema, generatedAt, sites: (.sites | length)}'

# last 24 h
curl -sS --compressed https://proximacentauri.ocarroeletrico.com/changes.json \
  | jq '{from, to, totals}'

# one history shard (07 = shard of EZC-AMD-00051): the name comes from the FNV-1a hash (see below)
curl -sS https://proximacentauri.ocarroeletrico.com/data/sites/07.json.gz \
  | gunzip | jq '{until, sites: (.sites | keys | length)}'
```

## HTTP behaviour

### R2 files (`proximacentauri.ocarroeletrico.com`)

- `GET`/`HEAD` from any origin: CORS is `*` and `ETag` is exposed. No authentication, no API key.
- `/chargers.json` and `/changes.json` are JSON. When the client accepts gzip the response is gzip-encoded (`Content-Encoding: gzip`, `Content-Type: application/json`); without `Accept-Encoding` the same JSON is sent plain.
- `/data/sites/<xx>.json.gz` is always gzip bytes: `Content-Type: application/gzip`, **no** `Content-Encoding`. The HTTP client does not decompress it for you.
- `Cache-Control`: `public, max-age=300, s-maxage=60` for the model, `public, max-age=300, s-maxage=600` for the changes list, and `public, max-age=600, s-maxage=1800` for the shards.
- Keep the `ETag` and send it as `If-None-Match`: an unchanged file answers `304 Not Modified` with no body. The CDN ignores query strings in its cache key, so `?v=123` does not bust the cache; the `ETag` is the supported way to revalidate.
- The custom domain requires TLS 1.3.

### Site JSON (`postos.ocarroeletrico.com`)

- Served by GitHub Pages. As published today it answers `Access-Control-Allow-Origin: *`, has an `ETag` and a short `Cache-Control` (10 minutes). That is observed behaviour, not a promise of the Pages deployment.
- It is the same data the pages fetch. Use it when you want what the site shows; use R2 when you want a stable model.

### Freshness, failures and limits

| File | Expected interval | Treat as stale after |
| --- | --- | --- |
| `chargers.json` | 6 hours | 18 hours (`generatedAt`) |
| `changes.json` | 1 hour | 6 hours (`to`) |
| shards | 1 hour | 6 hours (`until`) |

- There is no SLA. A failed refresh keeps the last good model. The hourly publish is less atomic: shards are uploaded one by one and `changes.json` separately, and one artifact can be published while the other is skipped. After a partial failure you can have old and new shards at once. `changes.json`'s `to` and a shard's `until` are windows, not publication generations: a rerun can rebuild recent cells without advancing `until`. To detect a mixed set, compare the shards' `generatedAt` values (all shards of one run share one) and, when combining them with `changes.json`, compare its `to` with each shard's `until`; matching windows do not prove a common generation. Keep the last coherent set and serve it when a fetch fails.
- Retry network errors and 5xx with backoff; do not hammer. `404` means the path does not exist (for a shard: that shard has no published history file).
- `chargers.json` can be ~17 MB plain. Read it in a streaming or bounded way; the shards are small individually.
- A successful HTTP response is not necessarily fresh: check `generatedAt`, `to` or `until` before trusting it.

## Versioning and compatibility

- `chargers.json` has a top-level integer `schema`; each shard has `v`. The producer bumps the model's `SCHEMA` only on an incompatible change. Additive fields do **not** bump it.
- Readers must ignore unknown fields. Never fail because a field you did not expect appeared.
- Optional blocks are omitted when the producer had no data for them, and omitted is **not** the same as empty. For the network blocks (`planned`, `operating`, `toConfirm`, `questions`, `removed`, `stationAreas`, `motorwayStops`), absent means "no new information this run": a reader keeps what it had. An empty list `[]` means "there are none" (`removed` is never empty). `modelsSource` and `historySource` are simply absent when there is no credit or window to publish.
- There is no formal deprecation window. The `schema`/`v` value is the signal; the producer's history is in this repository's git log.
- Do not scrape the HTML pages for data. They are bilingual, visual and change often; the JSON files are the interface.

## `chargers.json`

Top-level keys:

| Key | Type | Notes |
| --- | --- | --- |
| `schema` | integer | `2` today |
| `generatedAt` | ISO 8601 UTC string | Build time, not a NAP timestamp |
| `operators` | array? | Who each `sites[].operatorId` is: names, codes, company and group ([network-model.md](network-model.md#operators)). Absent in older models |
| `sites` | array | One record per NAP site with at least one socket |
| `planned` | array? | OSM says planned/under construction and the NAP lacks it; absent when OSM was not read |
| `operating` | array? | OSM says operating and no NAP site has it; absent when OSM was not read |
| `toConfirm` | array? | Places that may have a charger, to check on site ([network-model.md](network-model.md#toconfirm)); never a place to charge |
| `questions` | array? | What people can answer on site about a station ([network-model.md](network-model.md#questions)); third-party text |
| `questionHints` | object? | What to tell whoever answers, by task code, PT and EN |
| `removed` | array? | Chargers OSM says were taken away ([network-model.md](network-model.md#removed)); absent, never `[]`, when OSM was not read or has none |
| `stationAreas` | array? | Grouping of sites inside one station area |
| `motorwayStops` | array? | Motorway service areas, one per side, with alternatives |
| `modelsSource` | object? | Credit for the charger-model catalogue |
| `historySource` | object? | Window and source of the per-site history |

A site looks like this (abridged from the live file):

```json
{
  "id": "EZC-AMD-00051",
  "code": "AMD-00051",
  "lat": 38.787947,
  "lon": -9.2268,
  "region": "CONT",
  "city": "Amadora",
  "operator": "EZ - CHARG3, Lda",
  "payment": ["apps", "rfid"],
  "points": [
    {
      "id": "AMD-00051-1",
      "evse": "PT*EZC*E*AMD*00051*1",
      "kw": 11.0,
      "connector": "T2",
      "dc": false,
      "v": 400,
      "a": 16,
      "regime": "mobie",
      "opc": {"REGULAR": {"flat": [0.261], "energy": [0.1]}},
      "osmSame": ["kw", "v", "a"]
    }
  ],
  "phone": "918590002",
  "napLat": 38.78791,
  "napLon": -9.226767
}
```

Rules a consumer needs:

- **Join on ids, not on position.** A site's `id` is the NAP site id (with the operator prefix). A point's `id` is unique only inside its site: key a socket by `(site id, point id)`. `evse` is the NAP `point_external_id` printed on the sticker; use it for display or a link, not as a unique join key (a few operators repeat it).
- **`null` means unknown, not zero.** Numbers such as `kw`, `v`, `a` or a tariff value can be `null`; NaN and infinity are cleaned to `null` before publishing. Check before arithmetic.
- **Power can be OSM's.** `kw`, `v`, `a` and `cable` are the best value. When OSM overrode the NAP, `napKw`, `napV`, `napA`, `napCable` hold the NAP's value (possibly `null`). Do not compare `kw` with the NAP declaration and call it an error without reading these.
- **A bank card is not a terminal.** `payment` is the NAP's list, where `creditCard`, `debitCard`, `nfc` and `pinpad` can also mean a card typed on a web page after a QR code. For a terminal at the charger read `osm.cards`, and for a QR code `osm.qr`. `osm.cards` false means none is known, not that there is none, and `osm.payAsks` lists what someone still has to check on site.
- **Position can be OSM's too.** `lat`/`lon` are the linked OSM element's position; `napLat`/`napLon` keep the NAP's when they differ. `region`, `places` and `nearby` follow the OSM position.
- **Tariffs are raw OPC tariffs, without VAT.** `opc` has the plans (`REGULAR`, `AD_HOC_PAYMENT`, …) with components such as `flat`, `energy` and `time` (tiers with `eur`, `from`, `to`). They are not a final price. Never add or average different kinds of price; the Portuguese NAP prices are all without VAT and VAT differs by region.
- **No live status.** The model deliberately has no availability or charging state. For status read the NAP dynamic feed (or the AmpereArchive this project uses); for the history use `changes.json` and the shards.
- **Photos are not copied.** Each `photos[]` entry has `src`; the metadata (`credit`, `license`, `page`, `map`, `published`) is optional and missing values are dropped, so do not reject a photo for lacking them. The images are CC BY-SA 4.0 (or the photo's own licence): if `license` is absent, use CC BY-SA 4.0; show `credit` when present; link `page` (or `map`) only when present and https.
- **Locations are one level.** `stationAreas` groups sites at one station area, and a site carries its `stationArea` id when it belongs to one. Read [network-model.md](network-model.md) for the full rules.
- **Schema 2: no hubs.** Schema 1 also published `hubs` (places such as a shopping centre holding several station areas) and a per-site `hub`. Schema 2 drops both, for good. A schema 1 reader would take the missing key as "no new information" and keep its old hubs, so the change bumps `schema`: a reader of schema 2 drops any hubs it kept. The station areas inside such a place still take its name. Nothing else changed between 1 and 2.

The complete field reference is [network-model.md](network-model.md). It is long on purpose: read it once before relying on a field.

## `changes.json`

A net summary of the last 24 hours, not an event log:

```json
{
  "schema": 1,
  "from": "2026-12-09T11:00:00Z",
  "to": "2026-12-10T11:00:00Z",
  "gap_min": 0,
  "status_reads": 882,
  "sites_added": [{"site": "HRZ-FNC-00077", "name": "Decathlon - Funchal", "city": "Funchal", "op": "Powerdot, S.A", "n": 3, "kw": 100.0}],
  "sites_removed": [],
  "points_added": [],
  "points_removed": [],
  "op_changes": [{"site": "ATL-BRR-00143", "name": "…", "city": "Barreiro", "op": "…", "from": "Atlante", "to": "Atlante Infra Portugal S.A."}],
  "power_changes": [{"site": "GLP-BRG-00039", "name": "BRG-00039", "city": "Braga", "op": "Galp Power OPC", "point": "BRG-00039-02", "from": 11.0, "to": 7.4}],
  "fees": [{"site": "CNT-0930PR0001", "name": "…", "city": "Aroeira", "op": "…", "n": 2, "from": [{"policy": "pricePerDeliveryUnit", "eur": 0.37}], "to": [{"policy": "pricePerDeliveryUnit", "eur": 0.41}]}],
  "down": [{"site": "TSL-…", "name": "…", "city": "Matosinhos", "op": "Tesla", "n": 13, "t": "2026-12-10T10:15:03Z"}],
  "up": [],
  "totals": {"down": 381, "up": 319, "points_added": 63, "points_removed": 2},
  "generated": "2026-12-10T11:08:25Z",
  "source": "NAP (IMT / MOBI.E) via AmpereArchive (não oficial)"
}
```

- `from`/`to` is the window; `gap_min` sums only missing-time intervals longer than 15 minutes, so `0` does not prove uninterrupted coverage; `status_reads` is the number of status reads behind it.
- Every list is net per site or socket: a socket that went down and came back inside the window is not listed.
- `sites_added`/`sites_removed`/`points_added`/`points_removed` are aggregates: `n` is the number of sockets and `kw` the largest power among them, not one entry per socket.
- `fees` compares the first snapshot plus events before the window with the end of the window; `from`/`to` are lists of tariff components.
- `down`/`up` carry `t`, the latest change time in the window.
- `totals` counts sockets, not sites.
- `generated` and `source` are added after `to`; `source` says explicitly that this is not the official NAP product.

## Per-site history shards

Each shard is a gzip JSON file with the usage of every socket of the sites that hash to it.

### Choosing the shard

The shard is the FNV-1a 32-bit hash of the UTF-8 NAP site id, modulo 256, as two lowercase hex digits:

```python
def shard_of(site_id: str) -> str:
    h = 0x811c9dc5
    for b in site_id.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xffffffff
    return f"{h % 256:02x}"
```

```js
function shardOf(siteId) {
  let h = 0x811c9dc5;
  for (const b of new TextEncoder().encode(siteId)) {
    h ^= b;
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return (h % 256).toString(16).padStart(2, "0");
}
```

Known vectors: `EZC-AMD-00051` → `07`, `GLP-GDM-00060` → `fa`, `MOBI-AMD-00001` → `5d`. The front end and the producer are checked against each other on these vectors.

### File shape

```json
{
  "v": 1,
  "country": "PT",
  "generatedAt": "2026-12-10T11:08:44Z",
  "until": "2026-12-10T11:00:00Z",
  "hours": {"from": "2026-12-03T11:00:00Z", "n": 168},
  "days": {"from": "2026-11-11", "n": 30},
  "heat": {"from": "2026-11-13", "days": 28},
  "months": {"from": "2021-12", "list": ["2021-12", "..."], "res": [1.4, "..."]},
  "sites": {
    "AND-00013": {
      "tz": "Europe/Lisbon",
      "p": {
        "AND-00013-01": {"h": ["..."], "d": ["..."], "m": ["..."], "w": ["..."]}
      }
    }
  }
}
```

- `sites` is keyed by today's NAP site id; historical ids are folded into it only when the mapping is unambiguous. Look up by the current id.
- `p` is keyed by point id (unique within the site).
- `until` is the end of the latest hour with cells, not the publication time.
- `h` has `hours.n` (168) entries starting at `hours.from`, in **UTC** hours.
- `d` has `days.n` (30) entries starting at `days.from`, in **local** days.
- `w` has 168 entries: `(isodow - 1) * 24 + hour`, Monday 00 first, in local time.
- `m` has one entry per `months.list`, in the same order, in local months.
- `tz` is the site's time zone (`Europe/Lisbon`, or `Atlantic/Azores` for the Azores). Use it for `d`, `m` and `w`.
- `months.res[i]` is the average reads per hour behind month `i`. Below 2 the month is replayed/sampled history: draw it differently and do not compare it at face value with recent months.

### Buckets

Every entry is either `0` (no data) or a five-element array:

```
[cells, charging, available, down, in_use_by_pair]
```

- `cells` is a count of cells (one cell = one socket in one hour, using at most one read every 5 minutes).
- The other four are **hundredths of a cell**: `12000` means 120 cells' worth (12 000 / 100), not 12 000 cells.
- `in_use_by_pair` is time when a shared socket was in use by its pair, not broken. Treat it separately from `down`.
- An entry with no data is the number `0`, never `[0, 0, 0, 0, 0]`: no data is not zero usage.
- To show a percentage, divide by `cells` after summing the components across sockets; to aggregate, sum each component and `cells` independently.
- Months with fewer than two reads per hour are marked by `months.res`, not by a different bucket shape.

### Reading a shard

```js
async function shard(siteId, etag) {
  const name = shardOf(siteId);
  const url = `https://proximacentauri.ocarroeletrico.com/data/sites/${name}.json.gz`;
  const res = await fetch(url, etag ? {headers: {"If-None-Match": etag}} : {});
  if (res.status === 304) return null;               // keep the cached copy
  if (!res.ok) throw new Error(`shard ${name}: HTTP ${res.status}`);
  const text = await new Response(
    res.body.pipeThrough(new DecompressionStream("gzip"))
  ).text();
  return {etag: res.headers.get("ETag"), data: JSON.parse(text)};
}
```

```python
import gzip, json, urllib.error, urllib.request

def shard(site_id, etag=None):
    name = shard_of(site_id)
    url = f"https://proximacentauri.ocarroeletrico.com/data/sites/{name}.json.gz"
    headers = {"If-None-Match": etag} if etag else {}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req) as r:
            return {
                "etag": r.headers.get("ETag"),
                "data": json.loads(gzip.decompress(r.read())),
            }
    except urllib.error.HTTPError as e:
        if e.code == 304:
            return None
        raise
```

Both helpers return `{etag, data}`: keep `etag` and send it as `If-None-Match` next time. A `304` returns `null`; keep the cached copy then.

Do not set `Accept-Encoding` by hand in a browser (it is a forbidden header); `DecompressionStream` handles the gzip body because the response has no `Content-Encoding`.

## Site JSON (`/data`)

| File | What it is |
| --- | --- |
| `sites.json` | One record per site for search, filters and the map |
| `points.json` | One record per socket, for the detail view |
| `stats.json` | KPIs and chart data for the Network page |
| `opc.json` | Operator aggregates |
| `panels.json` | Pre-rendered PT/EN text blocks |
| `history.json` | Explore time series |
| `years.json` | Monthly aggregate |
| `outline.json` | Portugal outline polygons and labels |
| `confirmar.json` | Chargers to check on site ([pipeline.md](pipeline.md#chargers-to-check-to_confirmpy)), for this site's page. Other projects read `questions` of `chargers.json` instead |
| `basemap.json` | OSM places and main roads for the site map |

These are the site's own working data: abbreviated keys, shaped by `assets/site/*.js`, and changed whenever the front end changes. [site.md](site.md) documents what they mean. If you build an integration, use the R2 files and treat these as a convenience for matching the site.

## Attribution and licences

The hosted endpoints (`proximacentauri.ocarroeletrico.com`, `postos.ocarroeletrico.com/data/*`, `ohm-age.ocarroeletrico.com`, `maptiles.ocarroeletrico.com`) are free for individual drivers in personal use, non-commercial academic research and non-profit associations. They are also free for charge point operators (CPOs) that use the Operators page and its data to fix what their network publishes on the NAP. Any other commercial, professional or business consumption of these hosted endpoints requires a prior licence, and so does heavy use, even if non-commercial; downloading the files only when they change is not heavy use (<https://ocarroeletrico.com/en/licensing/>, `info@ocarroeletrico.com`); see [Terms of service](https://postos.ocarroeletrico.com/condicoes.html) and [O Carro Elétrico hosted services terms](https://ocarroeletrico.com/en/terms/).

The files mix data under several licences. Using them does not relicense them:

- This repository's own code, text and analysis are `PolyForm-Noncommercial-1.0.0`; credit <https://postos.ocarroeletrico.com/>.
- NAP/MOBI.E data: free use with source attribution, no lucrative or illicit use. MOBI.E tariffs are © MOBI.E.
- DGEG lists: attribution, no commercial use.
- OpenStreetMap-derived fields: © OpenStreetMap contributors, ODbL 1.0. If you publicly use a derived database, it must be shared under ODbL.
- CAOP outline: © DGT, CC BY 4.0.
- Photos: CC BY-SA 4.0 (or the photo's own licence), with author and a link to the photo page.

The full list, per resource, is [THIRD-PARTY-NOTICES.md](../THIRD-PARTY-NOTICES.md). Do not strip the attribution when you show data from these files.

## What is not in this interface

- Live socket status and live prices from the NAP feed.
- CEME energy prices (the price of the driver's card/app): ohmigo gets them from ceme-v2.
- Official NAP/MOBI.E identifiers or guarantees: `changes.json` says `source` is unofficial, and this project is an analysis, not the regulator.
- Any promise of uptime, rate limit or support. Use conditional requests, cache, and degrade gracefully; open an issue in the repository for a real gap.
