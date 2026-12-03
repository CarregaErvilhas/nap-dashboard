const API = "https://api.github.com";
const TIMEOUT_MS = 10_000;

export function buildRequest(path, bearer, { method = "GET", body } = {}) {
  const init = {
    method,
    headers: {
      Accept: "application/vnd.github+json",
      Authorization: `Bearer ${bearer}`,
      // GitHub refuses requests without one, and Workers send none.
      "User-Agent": "gh-dispatch",
      "X-GitHub-Api-Version": "2026-03-10",
    },
    // A redirect is a failure: credentials go to api.github.com only.
    redirect: "manual",
  };
  if (body) {
    init.headers["Content-Type"] = "application/json";
    init.body = JSON.stringify(body);
  }
  return { url: `${API}${path}`, init };
}

// Sends one request. Logs and throws unless the status is one of `expected`.
export async function send(label, { url, init }, expected, fetchFn) {
  let response;
  try {
    response = await fetchFn(url, { ...init, signal: AbortSignal.timeout(TIMEOUT_MS) });
  } catch (error) {
    // Never the message: an invalid header value is quoted in it, credential and all.
    console.error(`${label}: no response (${error.name})`);
    throw new Error(`${label} failed`);
  }
  if (expected.includes(response.status)) return response;
  // A successful answer can carry a token: only error bodies are logged.
  const detail = response.status < 300 ? "" : (await response.text().catch(() => "")).replace(/\s+/g, " ").slice(0, 300);
  console.error(`${label}: HTTP ${response.status} ${detail}`.trimEnd());
  throw new Error(`${label} failed`);
}
