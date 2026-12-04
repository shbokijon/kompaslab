// Kompas Lab — tg-login (2026-12-04): Telegram orqali roʻyxatdan oʻtish va kirish.
// Telegram OpenID Connect (https://core.telegram.org/bots/telegram-login), PKCE bilan.
//   GET  /tg-login/config    → { client_id } (sirlar qoʻyilmagan boʻlsa null: saytda tugma chiqmaydi)
//   POST /tg-login/exchange  { code, code_verifier, redirect_uri, consent }
//        → { token_hash, is_new }  — sayt supabase.auth.verifyOtp({ token_hash, type: "magiclink" }) bilan sessiya oladi
//        → { error: "NEED_CONSENT" } — hisob yoʻq va rozilik belgisi qoʻyilmagan
// Hisobni topish: avval tg_links.chat_id = Telegram ID (bot orqali ulangan eski email hisoblar ham shu yerda),
// boʻlmasa yangi hisob: email "tg<ID>@tg.kompaslab.uz" (soxta, xat yuborilmaydi: mail_outbox trigger uni oʻtkazadi).
// Sirlar (Supabase secrets): TG_LOGIN_CLIENT_ID (bot ID), TG_LOGIN_CLIENT_SECRET (BotFather → Login Widget).
// Deploy: supabase functions deploy tg-login --no-verify-jwt (foydalanuvchi hali kirmagan).

import { createClient } from "jsr:@supabase/supabase-js@2";
import { createRemoteJWKSet, jwtVerify } from "npm:jose@5.9.6";

const CLIENT_ID = (Deno.env.get("TG_LOGIN_CLIENT_ID") ?? "").trim();
const CLIENT_SECRET = (Deno.env.get("TG_LOGIN_CLIENT_SECRET") ?? "").trim();
const ISSUER = "https://oauth.telegram.org";
const TOKEN_URL = "https://oauth.telegram.org/token";
const JWKS = createRemoteJWKSet(new URL("https://oauth.telegram.org/.well-known/jwks.json"));
export const TG_EMAIL_DOMAIN = "tg.kompaslab.uz";

const ORIGINS = ["https://www.kompaslab.uz", "https://kompaslab.uz", "http://localhost:8814"];
// Qoʻshimcha (Vercel preview) manzillar: TG_LOGIN_EXTRA_ORIGINS="https://a.vercel.app,https://b.vercel.app"
const EXTRA = (Deno.env.get("TG_LOGIN_EXTRA_ORIGINS") ?? "").split(",").map((s) => s.trim()).filter(Boolean);
const ALLOWED = [...ORIGINS, ...EXTRA];

const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, {
  auth: { persistSession: false, autoRefreshToken: false },
});

function cors(req: Request): Record<string, string> {
  const o = req.headers.get("origin") ?? "";
  return {
    "Access-Control-Allow-Origin": ALLOWED.includes(o) ? o : ORIGINS[0],
    "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
    "Access-Control-Allow-Headers": "content-type, authorization, apikey, x-client-info",
    "Vary": "Origin",
  };
}
function json(req: Request, body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...cors(req), "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });
}

// "+998911234567" → "+998 91-123-4567" (saytdagi KompasPhone.value bilan bir xil)
export function normPhone(p: unknown): string | null {
  const d = String(p ?? "").replace(/\D/g, "");
  if (!d) return null;
  if (d.length === 12 && d.startsWith("998")) return `+998 ${d.slice(3, 5)}-${d.slice(5, 8)}-${d.slice(8)}`;
  return "+" + d;
}

export function splitName(c: Record<string, unknown>): { first: string; last: string } {
  let first = String(c.given_name ?? "").trim();
  let last = String(c.family_name ?? "").trim();
  if (!first && !last) {
    const parts = String(c.name ?? "").trim().split(/\s+/).filter(Boolean);
    first = parts.shift() ?? "";
    last = parts.join(" ");
  }
  return { first: first.slice(0, 80), last: last.slice(0, 80) };
}

function redirectOk(uri: string): boolean {
  try {
    const u = new URL(uri);
    return ALLOWED.includes(u.origin) && (u.pathname === "/tg-callback" || u.pathname === "/tg-callback.html");
  } catch {
    return false;
  }
}

async function exchange(req: Request): Promise<Response> {
  if (!CLIENT_ID || !CLIENT_SECRET) return json(req, { error: "NOT_CONFIGURED" }, 503);
  let b: Record<string, unknown>;
  try {
    b = await req.json();
  } catch {
    return json(req, { error: "BAD_REQUEST" }, 400);
  }
  const code = String(b.code ?? ""), verifier = String(b.code_verifier ?? ""), redirect = String(b.redirect_uri ?? "");
  if (!code || code.length > 512 || !/^[A-Za-z0-9\-._~]{43,128}$/.test(verifier) || !redirectOk(redirect)) {
    return json(req, { error: "BAD_REQUEST" }, 400);
  }

  // 1. Kodni tokenga almashtirish (Basic auth: client_id:client_secret)
  const tr = await fetch(TOKEN_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/x-www-form-urlencoded",
      "Authorization": "Basic " + btoa(`${CLIENT_ID}:${CLIENT_SECRET}`),
    },
    body: new URLSearchParams({
      grant_type: "authorization_code", code, redirect_uri: redirect, client_id: CLIENT_ID, code_verifier: verifier,
    }),
  });
  const tj = await tr.json().catch(() => ({}));
  if (!tr.ok || !tj.id_token) {
    console.error("tg-login token", tr.status, JSON.stringify(tj).slice(0, 300));
    return json(req, { error: "TG_CODE" }, 400);
  }

  // 2. id_token imzosi, iss, aud, exp
  let c: Record<string, unknown>;
  try {
    const v = await jwtVerify(tj.id_token, JWKS, { issuer: ISSUER, audience: CLIENT_ID });
    c = v.payload as Record<string, unknown>;
  } catch (e) {
    console.error("tg-login jwt", String(e));
    return json(req, { error: "TG_TOKEN" }, 400);
  }
  const tgId = Number(c.id);
  if (!Number.isSafeInteger(tgId) || tgId <= 0) return json(req, { error: "TG_NO_ID" }, 400);
  const username = c.preferred_username ? String(c.preferred_username).slice(0, 64) : null;
  const phone = c.phone_number_verified === false ? null : normPhone(c.phone_number);
  const { first, last } = splitName(c);

  // 3. Hisobni topish yoki yaratish
  let email: string | null = null, userId: string | null = null, isNew = false;
  const { data: link } = await sb.from("tg_links").select("user_id").eq("chat_id", tgId).maybeSingle();
  if (link?.user_id) {
    const { data: u } = await sb.auth.admin.getUserById(link.user_id);
    if (u?.user?.email) { email = u.user.email; userId = u.user.id; }
  }
  if (!email) {
    email = `tg${tgId}@${TG_EMAIL_DOMAIN}`;
    // Avval Telegram bilan ochilgan, lekin tg_links yoʻqolgan hisob (generateLink yangi hisob yaratib yubormasin)
    const { data: pr } = await sb.from("profiles").select("id").eq("email", email).maybeSingle();
    if (pr?.id) userId = pr.id;
    else if (b.consent !== true) return json(req, { error: "NEED_CONSENT" }, 409);
  }
  if (!userId) {
    const now = new Date().toISOString();
    const { data: cu, error: ce } = await sb.auth.admin.createUser({
      email,
      email_confirm: true,
      user_metadata: {
        first_name: first, last_name: last, full_name: `${first} ${last}`.trim(), phone,
        signup: "telegram", tg_id: tgId, tg_username: username, terms_at: now,
        utm: b.utm && typeof b.utm === "object" && JSON.stringify(b.utm).length < 2000 ? b.utm : null,
      },
    });
    if (ce && !/already|registered|exists/i.test(ce.message)) {
      console.error("tg-login create", ce.message);
      return json(req, { error: "CREATE" }, 500);
    }
    isNew = !ce;
    userId = cu?.user?.id ?? null;
  }

  // 4. Bir martalik kirish tokeni (xat yuborilmaydi)
  const { data: gl, error: ge } = await sb.auth.admin.generateLink({ type: "magiclink", email });
  if (ge || !gl?.properties?.hashed_token) {
    console.error("tg-login link", ge?.message);
    return json(req, { error: "LINK" }, 500);
  }
  await linkTg(userId ?? gl.user.id, tgId, username);
  return json(req, { token_hash: gl.properties.hashed_token, is_new: isNew });
}

// Bot xabar yubora olishi uchun (telegram:bot_access ruxsati) hisobni Telegram ID bilan bogʻlash
async function linkTg(userId: string, tgId: number, username: string | null) {
  const { error } = await sb.from("tg_links").insert({ user_id: userId, chat_id: tgId, tg_username: username });
  if (error && !/duplicate|unique/i.test(error.message)) console.error("tg-login link tg", error.message);
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  const path = new URL(req.url).pathname;
  try {
    if (req.method === "GET" && path.endsWith("/config")) {
      return json(req, { client_id: CLIENT_ID && CLIENT_SECRET ? CLIENT_ID : null });
    }
    if (req.method === "POST" && path.endsWith("/exchange")) return await exchange(req);
    return json(req, { error: "NOT_FOUND" }, 404);
  } catch (e) {
    console.error("tg-login", String(e));
    return json(req, { error: "SERVER" }, 500);
  }
});
