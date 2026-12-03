// GitHub App authentication: a short JWT signed with the App's key buys an
// installation token (1 h) limited to the repositories asked for.
import { buildRequest, send } from "./github.js";
import { OWNER } from "./targets.js";

const ALGORITHM = { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" };
// DER of AlgorithmIdentifier { rsaEncryption, NULL }.
const RSA_IDENTIFIER = [0x30, 0x0d, 0x06, 0x09, 0x2a, 0x86, 0x48, 0x86, 0xf7, 0x0d, 0x01, 0x01, 0x01, 0x05, 0x00];

function der(tag, content) {
  const length = [];
  for (let rest = content.length; rest > 0; rest >>= 8) length.unshift(rest & 0xff);
  const header = content.length < 0x80 ? [content.length] : [0x80 | length.length, ...length];
  return Uint8Array.from([tag, ...header, ...content]);
}

// GitHub hands out PKCS#1 keys ("RSA PRIVATE KEY") and WebCrypto only imports
// PKCS#8, which is the same key inside an envelope. Line breaks may arrive as
// pasted, as spaces or as a literal \n.
export function pkcs8(pem) {
  // The body is cut out by position: one expression spanning it backtracks badly.
  const begin = /-----BEGIN (RSA )?PRIVATE KEY-----/.exec(pem);
  const start = begin ? begin.index + begin[0].length : 0;
  const end = pem.indexOf("-----END ", start);
  if (!begin || end < 0) throw new SyntaxError("not a PEM private key");
  const base64 = pem.slice(start, end).replace(/\\[rn]|\s/g, "");
  const bytes = Uint8Array.from(atob(base64), (char) => char.charCodeAt(0));
  if (!begin[1]) return bytes;
  return der(0x30, [0x02, 0x01, 0x00, ...RSA_IDENTIFIER, ...der(0x04, bytes)]);
}

const base64url = (bytes) => btoa(String.fromCharCode(...bytes)).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const encode = (value) => base64url(new TextEncoder().encode(JSON.stringify(value)));

export async function appJwt(clientId, pem, now = Date.now()) {
  let key;
  try {
    key = await crypto.subtle.importKey("pkcs8", pkcs8(pem), ALGORITHM, false, ["sign"]);
  } catch (error) {
    // Never the message: it must not be able to quote the key.
    throw new Error(`DISPATCH_APP_PRIVATE_KEY is not a usable RSA private key (${error.name})`);
  }
  const seconds = Math.floor(now / 1000);
  // Backdated for clock drift; GitHub accepts at most 10 minutes ahead.
  const payload = { iat: seconds - 60, exp: seconds + 540, iss: clientId };
  const data = `${encode({ alg: "RS256", typ: "JWT" })}.${encode(payload)}`;
  const signature = await crypto.subtle.sign(ALGORITHM.name, key, new TextEncoder().encode(data));
  return `${data}.${base64url(new Uint8Array(signature))}`;
}

async function readField(label, response, field) {
  // A parse error would quote the body, which can be the token.
  const value = (await response.json().catch(() => null))?.[field];
  if (!value) throw new Error(`${label}: no ${field} in the answer`);
  return value;
}

export async function installationToken(repositories, jwt, fetchFn) {
  const found = await send("app installation", buildRequest(`/orgs/${OWNER}/installation`, jwt), [200], fetchFn);
  const id = await readField("app installation", found, "id");
  const request = buildRequest(`/app/installations/${id}/access_tokens`, jwt, {
    method: "POST",
    body: { repositories, permissions: { actions: "write" } },
  });
  const created = await send("installation token", request, [201], fetchFn);
  return readField("installation token", created, "token");
}
