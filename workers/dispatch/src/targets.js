// What to dispatch and when. All times are UTC. A target is due when the cron
// slot matches every field it sets: `minutes` (required), `hours`, `weekdays`
// (0 = Sunday). A new minute also goes into the cron in wrangler.jsonc, and a
// new repository into the GitHub App's installation.

export const OWNER = "CarregaErvilhas";
export const REF = "main";

export const TARGETS = [
  { repo: "nap-dashboard", workflow: "hourly.yml", minutes: [7] },
  { repo: "nap-dashboard", workflow: "healthz.yml", minutes: [7, 22, 37, 52] },
  // O OSM de Portugal, ao minuto. O workflow tem o mesmo cron como reserva.
  { repo: "nap-dashboard", workflow: "osm-watch.yml", minutes: [0, 15, 30, 45] },
  { repo: "OlhaOPosto", workflow: "import-stations.yml", minutes: [23] },
  { repo: "nap-dashboard", workflow: "refresh.yml", minutes: [49], hours: [2, 8, 14, 20] },
  // Weekly report. refresh.yml keeps this slot in its own cron too: its gate job
  // makes whichever run comes second exit without work.
  { repo: "nap-dashboard", workflow: "refresh.yml", minutes: [0], hours: [6], weekdays: [1], inputs: { report: "true" } },
];
