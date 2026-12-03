// What to dispatch and when. All times are UTC. A target is due when the cron
// slot matches every field it sets: `minutes` (required), `hours`, `weekdays`
// (0 = Sunday). `enabled: false` keeps an entry without dispatching it.
// A new minute also goes into the cron in wrangler.jsonc.

export const OWNER = "CarregaErvilhas";
export const REF = "main";

export const TARGETS = [
  { repo: "nap-dashboard", workflow: "hourly.yml", minutes: [7] },
  { repo: "nap-dashboard", workflow: "healthz.yml", minutes: [7, 22, 37, 52] },
  { repo: "OlhaOPosto", workflow: "import-stations.yml", minutes: [23] },
  { repo: "nap-dashboard", workflow: "refresh.yml", minutes: [49], hours: [2, 8, 14, 20] },
  // Weekly report. Off while refresh.yml still has its own Monday cron: GitHub
  // delivers that one late, and a second report on the same day compares
  // against the census just committed, so it rewrites novidades.md with next to
  // nothing and starts agents.yml again.
  {
    repo: "nap-dashboard",
    workflow: "refresh.yml",
    minutes: [0],
    hours: [6],
    weekdays: [1],
    inputs: { report: "true" },
    enabled: false,
  },
];
