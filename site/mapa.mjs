// "Mapa detalhado": the streets around the sites, on demand. Procurar's canvas
// map stays the light default; this module and MapLibre (~1.7 MB) load only
// when someone presses the button. The basemap is a Portugal extract of the
// Protomaps OSM build on our own R2 (maptiles.ocarroeletrico.com, refreshed
// monthly by basemap-tiles.yml): current.json names the dated .pmtiles file,
// so a new month never mixes with ranges of the old one in a cache.
// Glyphs and sprites live next to it. Nothing here talks to a third party.
// The "Rede elétrica" overlay is OSM's power=* features from the same bucket
// (power-AAAAMMDD.pmtiles, scripts/power_tiles.py), named by current.json's
// `power`; it is fetched only while the overlay is on.

const BASE = 'https://maptiles.ocarroeletrico.com';
const VENDOR = new URL('./vendor/', import.meta.url).href;
const ATTRIBUTION = '<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap</a> · <a href="https://protomaps.com" target="_blank" rel="noopener">Protomaps</a>';

// The map does not leave the country and its islands: [w, s, e, n].
const LIMITS = [-33, 29, -4.5, 43.5];

let ready = null;
function loadScript(src) {
  return new Promise((ok, ko) => {
    const s = document.createElement('script');
    s.src = src; s.onload = ok; s.onerror = () => ko(new Error('script ' + src));
    document.head.appendChild(s);
  });
}
function loadCss(href) {
  if (document.querySelector('link[data-maplibre]')) return;
  const l = document.createElement('link');
  l.rel = 'stylesheet'; l.href = href; l.setAttribute('data-maplibre', '');
  document.head.appendChild(l);
}
// MapLibre, the PMTiles reader and the style generator, once per page.
function libs() {
  if (!ready) {
    loadCss(VENDOR + 'maplibre/maplibre-gl.css');
    ready = Promise.all([
      import(VENDOR + 'maplibre/maplibre-gl.mjs'),
      import(VENDOR + 'basemaps/basemaps.mjs'),
      loadScript(VENDOR + 'pmtiles/pmtiles.js'),
      fetch(BASE + '/current.json', { credentials: 'omit', cache: 'no-store' }).then((r) => {
        if (!r.ok) throw new Error('current.json ' + r.status);
        return r.json();
      }),
    ]).then(([ml, bm, , cur]) => {
      if (!/^[\w.-]+\.pmtiles$/.test(cur && cur.pmtiles || '')) throw new Error('current.json');
      const maplibregl = ml.default || ml;
      const protocol = new window.pmtiles.Protocol();
      // The reader answers a tile the file lacks with no bytes, which MapLibre
      // draws as an empty tile (the grey background). As a 404, a sparse source
      // (style() below) draws it from a wider tile. It has to be MapLibre's own
      // error: only that class keeps the status between its threads.
      maplibregl.addProtocol('pmtiles', async (req, abort) => {
        const res = await protocol.tile(req, abort);
        if (req.type !== 'json' && !(res.data && res.data.byteLength)) throw new maplibregl.AJAXError(404, 'Not Found', req.url, new Blob());
        return res;
      });
      // No `power` yet (before its first build): the map works, the overlay says it is missing.
      const power = /^power-\d{8}(-\d+-\d+)?\.pmtiles$/.test(cur.power || '') ? 'pmtiles://' + BASE + '/' + cur.power : null;
      return { maplibregl, bm, url: 'pmtiles://' + BASE + '/' + cur.pmtiles, power };
    });
    ready.catch(() => { ready = null; });  // a failed load can be retried
  }
  return ready;
}

function style(bm, url, lang, dark) {
  const flavor = dark ? 'dark' : 'light';
  return {
    version: 8,
    glyphs: BASE + '/fonts/{fontstack}/{range}.pbf',
    sprite: BASE + '/sprites/v4/' + flavor,
    // The file only has the tiles that touch Portugal: sparse fills the rest, in
    // all of the map's area and not just the file's own bounds.
    sources: { protomaps: { type: 'vector', url, attribution: ATTRIBUTION, sparse: true, bounds: LIMITS } },
    layers: bm.layers('protomaps', bm.namedFlavor(flavor), { lang }),
  };
}

// "Rede elétrica": line colour by voltage, [lowest kV, colour], lowest first.
// The bins are Portugal's levels: LV, MV (6 to 15 kV), 30 kV, 60 kV (E-REDES
// HV), then REN's 150, 220 and 400 kV. The usual power-map order of hues, so
// a reader of other grid maps reads this one. find.js draws the legend from
// it ([kV, colour, label]; no label: LV or no voltage, which find.js names).
export const POWER_KV = [
  [0, '#7a7a85', null], [1, '#6e97b8', '6–15 kV'], [20, '#55b555', '30 kV'], [45, '#b59f10', '60 kV'],
  [100, '#b55d00', '150 kV'], [200, '#c73030', '220 kV'], [300, '#b54eb2', '400 kV'],
];
const PLANT = { solar: '#d9a400', hydro: '#3f7fbf', wind: '#4aa39a' };
const PW_LAYERS = ['pw-points', 'pw-lines', 'pw-cables'];

function kvColor() {
  const e = ['step', ['to-number', ['get', 'kv'], 0], POWER_KV[0][1]];
  POWER_KV.slice(1).forEach(([kv, c]) => e.push(kv, c));
  return e;
}
// Wider for higher voltage, and all wider closer in.
function kvWidth(hv, mv, lv) {
  return ['case', ['>=', ['to-number', ['get', 'kv'], 0], 100], hv, ['>=', ['to-number', ['get', 'kv'], 0], 1], mv, lv];
}
function powerLayers(dark) {
  const ink = dark ? '#e4e4e4' : '#2b2b2b', halo = dark ? '#1b1b1b' : '#ffffff';
  const pole = dark ? '#b7a68e' : '#6b5a45';
  const width = ['interpolate', ['linear'], ['zoom'],
    5, kvWidth(1, 0.6, 0.4), 10, kvWidth(2, 1.2, 0.6), 14, kvWidth(3.5, 2, 1.2), 18, kvWidth(6, 3.5, 2)];
  const text = { 'text-font': ['Noto Sans Regular'], 'text-size': 11 };
  const textPaint = { 'text-color': ink, 'text-halo-color': halo, 'text-halo-width': 1.5 };
  const big = ['any', ['in', ['coalesce', ['get', 'sub'], ''], ['literal', ['transmission', 'distribution']]], ['==', ['get', 'k'], 'plant']];
  const pointLabel = { ...text, 'text-field': ['coalesce', ['get', 'name'], ['get', 'v'], ''], 'text-offset': [0, 0.9], 'text-anchor': 'top', 'text-optional': true };
  return {
    // Under the basemap's names, so towns stay readable.
    under: [
      { id: 'pw-areas', type: 'fill', source: 'power', 'source-layer': 'areas',
        paint: { 'fill-color': kvColor(), 'fill-opacity': 0.15, 'fill-outline-color': kvColor() } },
      { id: 'pw-lines', type: 'line', source: 'power', 'source-layer': 'lines', filter: ['!=', ['get', 'k'], 'cable'],
        layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': kvColor(), 'line-width': width } },
      { id: 'pw-cables', type: 'line', source: 'power', 'source-layer': 'lines', filter: ['==', ['get', 'k'], 'cable'],
        paint: { 'line-color': kvColor(), 'line-width': width, 'line-dasharray': [2, 1.5] } },
      { id: 'pw-towers', type: 'circle', source: 'power', 'source-layer': 'towers',
        paint: { 'circle-color': pole, 'circle-stroke-color': halo, 'circle-stroke-width': ['interpolate', ['linear'], ['zoom'], 14, 0.5, 18, 1],
          'circle-radius': ['interpolate', ['linear'], ['zoom'], 13, ['match', ['get', 'k'], 'tower', 2, 1.5], 16, ['match', ['get', 'k'], 'tower', 3.5, 2.8], 18, ['match', ['get', 'k'], 'tower', 5, 4]] } },
    ],
    // Above the basemap, under the sites.
    over: [
      { id: 'pw-line-labels', type: 'symbol', source: 'power', 'source-layer': 'lines', minzoom: 13,
        filter: ['all', ['has', 'v'], ['!', ['has', 'bay']]],
        layout: { ...text, 'symbol-placement': 'line', 'symbol-spacing': 350, 'text-field': ['get', 'v'], 'text-size': 10 },
        paint: textPaint },
      { id: 'pw-points', type: 'circle', source: 'power', 'source-layer': 'points',
        paint: {
          'circle-color': ['case', ['==', ['get', 'k'], 'plant'], ['match', ['get', 'src'], 'solar', PLANT.solar, 'hydro', PLANT.hydro, 'wind', PLANT.wind, '#8a7f72'], kvColor()],
          'circle-radius': ['interpolate', ['linear'], ['zoom'], 6, ['case', big, 3.5, 1.5], 12, ['case', big, 6, 3], 16, ['case', big, 8, 5]],
          'circle-stroke-color': halo, 'circle-stroke-width': 1.2,
        } },
      // Substations and plants named from z10; secondary substations (thousands) only up close.
      { id: 'pw-big-labels', type: 'symbol', source: 'power', 'source-layer': 'points', minzoom: 10, filter: big,
        layout: pointLabel, paint: textPaint },
      { id: 'pw-small-labels', type: 'symbol', source: 'power', 'source-layer': 'points', minzoom: 16, filter: ['!', big],
        layout: pointLabel, paint: textPaint },
    ],
  };
}

// A site inside a location marker (g) shows only from LOC_Z, where the
// marker gives way to its sites.
const LOC_Z = 16;
function features(sites, statusOf, groups) {
  const inLoc = new Set();
  groups.forEach((x) => x.exts.forEach((e) => inLoc.add(e)));
  return {
    type: 'FeatureCollection',
    features: sites.map((s) => ({
      type: 'Feature',
      geometry: { type: 'Point', coordinates: [s.lon, s.lat] },
      properties: { ext: s.ext, st: statusOf(s), g: inLoc.has(s.ext) ? 1 : 0 },
    })),
  };
}
function locFeatures(groups) {
  return {
    type: 'FeatureCollection',
    features: groups.map((x) => ({
      type: 'Feature',
      geometry: { type: 'Point', coordinates: [x.lon, x.lat] },
      properties: { key: x.key, img: x.img },
    })),
  };
}

// opts: box (element), bounds [w, s, e, n] or center + zoom, lang, dark,
// sites, statusOf(site), statuses (icon ids), icon(status, px) -> ImageData,
// groups ([{key, lon, lat, img, exts}], the location markers), locIcon(img, px)
// -> ImageData, selected (ext), here ({lon, lat}), onPick(ext), onPickLoc(key),
// onMove([w, s, e, n]), power (the "Rede elétrica" overlay on at start),
// powerInfo(props) -> Node (a power feature's popup).
export async function open(opts) {
  const { maplibregl, bm, url, power } = await libs();
  const map = new maplibregl.Map({
    container: opts.box,
    style: style(bm, url, opts.lang, opts.dark),
    bounds: opts.bounds, center: opts.center, zoom: opts.zoom,
    maxBounds: LIMITS,
    minZoom: 5, maxZoom: 19,
    attributionControl: { compact: true },
    dragRotate: false, pitchWithRotate: false, touchPitch: false,
  });
  map.touchZoomRotate.disableRotation();
  map.keyboard.enable();
  let sites = opts.sites, groups = opts.groups, selected = opts.selected, here = opts.here;
  // styled: this style has its sites layers (isStyleLoaded() is false while tiles load).
  let powerOn = !!(opts.power && power), dark = opts.dark, popup = null, styled = false;
  const px = Math.max(1, Math.round(window.devicePixelRatio || 1));

  // The overlay's source and layers join the style the first time it is
  // switched on (no tile request before that) and again after a theme switch.
  function showPower() {
    if (!map.getSource('power')) {
      if (!powerOn) return;
      map.addSource('power', { type: 'vector', url: power });
      const L = powerLayers(dark);
      // The basemap's first label layer: power lines go under the place names.
      const label = (map.getStyle().layers.find((l) => l.type === 'symbol' && l.source === 'protomaps') || {}).id;
      L.under.forEach((l) => map.addLayer(l, label || 'sel'));
      L.over.forEach((l) => map.addLayer(l, 'sel'));
    }
    const vis = powerOn ? 'visible' : 'none';
    map.getStyle().layers.forEach((l) => { if (l.source === 'power') map.setLayoutProperty(l.id, 'visibility', vis); });
    if (!powerOn && popup) { popup.remove(); popup = null; }
  }

  // The sites go on top of whatever basemap style is loaded: on the first
  // load and again after a theme switch, which replaces the whole style.
  map.on('style.load', () => {
    opts.statuses.forEach((st) => { if (!map.hasImage('st-' + st)) map.addImage('st-' + st, opts.icon(st, 22 * px), { pixelRatio: px }); });
    map.addSource('sites', { type: 'geojson', data: features(sites, opts.statusOf, groups) });
    map.addSource('locs', { type: 'geojson', data: locFeatures(groups) });
    map.addSource('sel', { type: 'geojson', data: point(selectedSite()) });
    map.addSource('here', { type: 'geojson', data: point(here) });
    map.addLayer({ id: 'sel', type: 'circle', source: 'sel',
      paint: { 'circle-radius': 16, 'circle-color': 'rgba(0,0,0,0)', 'circle-stroke-width': 4, 'circle-stroke-color': opts.ink } });
    const siteLayout = { 'icon-image': ['concat', 'st-', ['get', 'st']], 'icon-allow-overlap': true, 'icon-ignore-placement': true,
      'icon-size': ['interpolate', ['linear'], ['zoom'], 6, 0.5, 12, 0.8, 16, 1] };
    map.addLayer({ id: 'sites', type: 'symbol', source: 'sites', filter: ['==', ['get', 'g'], 0], layout: siteLayout });
    map.addLayer({ id: 'sites-in', type: 'symbol', source: 'sites', filter: ['==', ['get', 'g'], 1], minzoom: LOC_Z, layout: siteLayout });
    map.addLayer({ id: 'locs', type: 'symbol', source: 'locs', maxzoom: LOC_Z,
      layout: { 'icon-image': ['get', 'img'], 'icon-allow-overlap': true, 'icon-ignore-placement': true,
        'icon-size': ['interpolate', ['linear'], ['zoom'], 6, 0.65, 12, 0.85, 15, 1] } });
    map.addLayer({ id: 'here', type: 'circle', source: 'here',
      paint: { 'circle-radius': 7, 'circle-color': opts.ink, 'circle-stroke-width': 3, 'circle-stroke-color': '#fff' } });
    styled = true;
    if (powerOn) showPower();
  });
  // A location marker's image is drawn the first time the map asks for it: its
  // id carries everything it shows (find.js locImg), so a change is a new id.
  map.on('styleimagemissing', (e) => {
    if (e.id.startsWith('loc|') && !map.hasImage(e.id)) map.addImage(e.id, opts.locIcon(e.id, 34 * px), { pixelRatio: px });
  });
  ['sites', 'sites-in'].forEach((id) => {
    map.on('click', id, (e) => { const f = e.features && e.features[0]; if (f) opts.onPick(f.properties.ext); });
  });
  map.on('click', 'locs', (e) => { const f = e.features && e.features[0]; if (f) opts.onPickLoc(f.properties.key); });
  ['sites', 'sites-in', 'locs'].forEach((id) => {
    map.on('mouseenter', id, () => { map.getCanvas().style.cursor = 'pointer'; });
    map.on('mouseleave', id, () => { map.getCanvas().style.cursor = ''; });
  });
  // A tap on a substation, plant or line (not on a site, which has its own
  // handler) opens what OSM says about it. Lines are thin: a few px of slack,
  // more for a finger.
  map.on('click', (e) => {
    if (!powerOn || !map.getLayer('pw-points')) return;
    if (map.queryRenderedFeatures(e.point, { layers: ['sites', 'sites-in', 'locs'] }).length) return;
    const r = window.matchMedia('(pointer: coarse)').matches ? 12 : 6;
    const box = [[e.point.x - r, e.point.y - r], [e.point.x + r, e.point.y + r]];
    const hits = map.queryRenderedFeatures(box, { layers: PW_LAYERS });
    const f = hits.find((h) => h.layer.id === 'pw-points') || hits[0];
    if (!f) return;
    if (popup) popup.remove();
    popup = new maplibregl.Popup({ maxWidth: '280px', className: 'gridpop' })
      .setLngLat(f.geometry.type === 'Point' ? f.geometry.coordinates : e.lngLat)
      .setDOMContent(opts.powerInfo(f.properties)).addTo(map);
    popup.on('close', () => { popup = null; });
  });
  map.on('mouseenter', 'pw-points', () => { map.getCanvas().style.cursor = 'pointer'; });
  map.on('mouseleave', 'pw-points', () => { map.getCanvas().style.cursor = ''; });
  map.on('moveend', () => {
    const b = map.getBounds();
    opts.onMove([b.getWest(), b.getSouth(), b.getEast(), b.getNorth()]);
  });

  function selectedSite() { return sites.find((s) => s.ext === selected) || null; }
  function point(p) {
    return { type: 'FeatureCollection', features: p ? [{ type: 'Feature', geometry: { type: 'Point', coordinates: [p.lon, p.lat] }, properties: {} }] : [] };
  }
  function set(id, data) { const src = map.getSource(id); if (src) src.setData(data); }

  return {
    update(next) {
      sites = next.sites; groups = next.groups; selected = next.selected; here = next.here;
      set('sites', features(sites, opts.statusOf, groups)); set('locs', locFeatures(groups));
      set('sel', point(selectedSite())); set('here', point(here));
    },
    fit(bounds) { map.fitBounds(bounds, { duration: 0 }); },
    fly(center, zoom) { map.jumpTo({ center, zoom: Math.max(map.getZoom(), zoom) }); },
    zoomBy(d) { if (d > 0) map.zoomIn(); else map.zoomOut(); },
    bounds() { const b = map.getBounds(); return [b.getWest(), b.getSouth(), b.getEast(), b.getNorth()]; },
    theme(d, lang) { dark = d; styled = false; if (popup) { popup.remove(); popup = null; } map.setStyle(style(bm, url, lang, d), { diff: false }); },
    // Switch the "Rede elétrica" overlay; false when there are no power tiles to show.
    power(on) {
      if (!power) return false;
      powerOn = !!on;
      if (styled) showPower(); // else style.load adds it
      return true;
    },
    hasPower: !!power,
    resize() { map.resize(); },
    remove() { map.remove(); },
  };
}
