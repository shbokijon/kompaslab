// Kompas Lab — admin-msg (2026-11-29): Admin → Xabarlar boʻlimining serverdagi qismi.
//   POST /admin-msg            — admin paneldan (Authorization: Bearer <admin sessiya tokeni>)
//        {action:"status"}                     → kanallar sozlanganmi (token va kalit qiymati qaytmaydi)
//        {action:"outreach_send", id, i}       → murojaat kartasining A/B matnini talabaga Telegramda yuborish
//        {action:"broadcast_send", id}         → eʼlonni (broadcasts) navbatdagi qabul qiluvchilarga yuborish
//   POST /admin-msg/mail-flush — mail_outbox navbatini Resend orqali yuborish (x-kompas-flush, pg_net)
// Sirlar (Supabase secrets): TG_USER_BOT_TOKEN, TG_FLUSH_SECRET, RESEND_API_KEY, ixtiyoriy MAIL_FROM.
// Matnlar manbada amaldagi alifboda; yuborishda toNew() yangi alifboga oʻgiradi (tg-bot bilan bir xil).
// Deploy: supabase functions deploy admin-msg --no-verify-jwt (JWT ni funksiya oʻzi tekshiradi).

import { createClient } from "jsr:@supabase/supabase-js@2";
import { toNew } from "./alifbo.ts";

const USER_TOKEN = Deno.env.get("TG_USER_BOT_TOKEN") ?? "";
const FLUSH_SECRET = Deno.env.get("TG_FLUSH_SECRET") ?? "";
const RESEND_KEY = Deno.env.get("RESEND_API_KEY") ?? "";
const MAIL_FROM = Deno.env.get("MAIL_FROM") ?? "Kompas Lab <xabar@mail.kompaslab.uz>";
const REPLY_TO = "kompaslab.uz@gmail.com";
const SITE = "https://www.kompaslab.uz";
const ORIGINS = ["https://www.kompaslab.uz", "https://kompaslab.uz", "http://localhost:8814"];

const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, {
  auth: { persistSession: false },
});

function safeEq(a: string, b: string): boolean {
  if (!a || !b || a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}
function cors(req: Request): Record<string, string> {
  const o = req.headers.get("origin") ?? "";
  const ok = ORIGINS.includes(o) || /^https:\/\/kompaslab-[\w-]+\.vercel\.app$/.test(o);
  return {
    "Access-Control-Allow-Origin": ok ? o : ORIGINS[0],
    "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Vary": "Origin",
  };
}
const json = (req: Request, o: unknown, status = 200) =>
  new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json", ...cors(req) } });
const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));

// ---------- Telegram ----------
// deno-lint-ignore no-explicit-any
type TgResult = { ok: boolean; status: number; result?: any; description?: string };
async function tg(method: string, payload: Record<string, unknown>): Promise<TgResult> {
  if (!USER_TOKEN) return { ok: false, status: 0, description: "TG_USER_BOT_TOKEN yoʻq" };
  const r = await fetch(`https://api.telegram.org/bot${USER_TOKEN}/${method}`, {
    method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(payload),
  });
  const j = await r.json().catch(() => ({}));
  return { ok: !!j.ok, status: r.status, result: j.result, description: j.description };
}
function rows2<T>(xs: T[]): T[][] {
  const out: T[][] = [];
  for (let i = 0; i < xs.length; i += 2) out.push(xs.slice(i, i + 2));
  return out;
}

// ---------- Email (Resend) ----------
function esc(s: string) {
  return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}
function html(text: string): string {
  const body = esc(text).replace(/(https?:\/\/[^\s<]+)/g, '<a href="$1" style="color:#2d4a3e">$1</a>').replace(/\n/g, "<br>");
  return `<!doctype html><html><body style="margin:0;background:#f4f3ef;padding:24px 12px;font-family:Arial,Helvetica,sans-serif">
<div style="max-width:560px;margin:0 auto;background:#fff;border:1px solid #e4e1d8;border-radius:12px;padding:24px;color:#1f2a24;font-size:15px;line-height:1.6">
<div style="font-weight:700;color:#2d4a3e;margin-bottom:14px">Kompas Lab</div>${body}</div></body></html>`;
}
async function unsubToken(userId: string | null): Promise<string | null> {
  if (!userId) return null;
  await sb.from("email_prefs").upsert({ user_id: userId }, { onConflict: "user_id", ignoreDuplicates: true });
  const { data } = await sb.from("email_prefs").select("token").eq("user_id", userId).maybeSingle();
  return data?.token ?? null;
}
async function mail(to: string, subjectSrc: string, bodySrc: string, marketing: boolean, userId: string | null) {
  if (!RESEND_KEY) return { ok: false, error: "RESEND_API_KEY yoʻq" };
  const tok = marketing ? await unsubToken(userId) : null;
  const unsub = tok ? `${SITE}/xabar-ochirish.html?t=${tok}` : null;
  const foot = marketing
    ? "\n\nBu xatni Kompas Labda xat olishga rozilik berganingiz uchun oldingiz. Xatlarni oʻchirish: " + unsub
    : "\n\nBu Kompas Lab hisobingiz boʻyicha xizmat xabari.";
  const text = toNew(bodySrc + foot);
  const payload: Record<string, unknown> = {
    from: MAIL_FROM, to: [to], reply_to: REPLY_TO, subject: toNew(subjectSrc), text, html: html(text),
  };
  if (unsub) payload.headers = { "List-Unsubscribe": `<${unsub}>`, "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" };
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { "content-type": "application/json", authorization: `Bearer ${RESEND_KEY}` },
    body: JSON.stringify(payload),
  });
  const j = await r.json().catch(() => ({}));
  return r.ok ? { ok: true, id: j.id as string } : { ok: false, error: `${r.status} ${j.message ?? j.name ?? ""}`.slice(0, 300) };
}

async function mailFlush() {
  const { data } = await sb.from("mail_outbox").select("id, user_id, email, subject, body, marketing, attempts")
    .is("sent_at", null).lt("attempts", 5).order("id").limit(25);
  let sent = 0, failed = 0;
  for (const m of data ?? []) {
    const r = await mail(m.email, m.subject, m.body, m.marketing, m.user_id);
    if (r.ok) {
      await sb.from("mail_outbox").update({ sent_at: new Date().toISOString(), provider_id: r.id, last_error: null }).eq("id", m.id);
      sent++;
    } else {
      await sb.from("mail_outbox").update({ attempts: m.attempts + 1, last_error: r.error }).eq("id", m.id);
      failed++;
      if (!RESEND_KEY) break;
    }
    await sleep(250);
  }
  return { sent, failed };
}

// ---------- Admin ----------
async function adminOf(req: Request): Promise<string | null> {
  const jwt = (req.headers.get("authorization") ?? "").replace(/^Bearer\s+/i, "");
  if (!jwt) return null;
  const { data } = await sb.auth.getUser(jwt);
  const uid = data?.user?.id;
  if (!uid) return null;
  const { data: p } = await sb.from("profiles").select("role").eq("id", uid).maybeSingle();
  return p?.role === "admin" ? uid : null;
}

async function outreachSend(id: number, i: number) {
  const { data: o } = await sb.from("outreach_queue").select("id, user_id, status, variants").eq("id", id).maybeSingle();
  if (!o) return { ok: false, error: "Karta topilmadi" };
  if (!["new", "carded"].includes(o.status)) return { ok: false, error: "Allaqachon hal qilingan: " + o.status };
  // deno-lint-ignore no-explicit-any
  const v = ((o.variants ?? []) as any[])[i];
  if (!v) return { ok: false, error: "Variant yoʻq" };
  const { data: l } = await sb.from("tg_links").select("chat_id, blocked_at").eq("user_id", o.user_id).maybeSingle();
  if (!l || l.blocked_at) return { ok: false, error: "Talaba Telegramga ulanmagan yoki botni bloklagan" };
  const kb = v.kb?.length
    ? { inline_keyboard: rows2((v.kb as [string, string][]).map(([t, k]) => ({ text: toNew(t), callback_data: `r:${o.id}:${k}` }))) }
    : undefined;
  const r = await tg("sendMessage", { chat_id: l.chat_id, text: toNew(v.t), disable_web_page_preview: true, ...(kb ? { reply_markup: kb } : {}) });
  const now = new Date().toISOString();
  if (r.ok) {
    await sb.from("outreach_queue").update({ status: "sent", chosen: i, decided_at: now, last_error: "admin panel" }).eq("id", id);
    return { ok: true };
  }
  if (r.status === 403) await sb.from("tg_links").update({ blocked_at: now }).eq("chat_id", l.chat_id);
  await sb.from("outreach_queue").update({ status: "failed", decided_at: now, last_error: `${r.status} ${r.description ?? ""}`.slice(0, 300) }).eq("id", id);
  return { ok: false, error: r.description ?? String(r.status) };
}

function personalize(body: string, name: string | null): string {
  const n = (name ?? "").trim();
  return n ? body.replace(/\{ism\}/g, n) : body.replace(/,\s*\{ism\}/g, "").replace(/\{ism\}/g, "");
}

async function broadcastSend(id: number) {
  const { data: b } = await sb.from("broadcasts").select("*").eq("id", id).maybeSingle();
  if (!b) return { ok: false, error: "Eʼlon topilmadi" };
  if (b.status !== "draft") return { ok: false, error: "Holati: " + b.status };
  await sb.from("broadcasts").update({ status: "sending", approved_at: new Date().toISOString() }).eq("id", id).eq("status", "draft");
  const { data: rs } = await sb.from("broadcast_recipients").select("id, user_id, channel").eq("broadcast_id", id).eq("status", "queued");
  let sent = 0, failed = 0;
  for (const r of rs ?? []) {
    const { data: p } = await sb.from("profiles").select("first_name, full_name, email").eq("id", r.user_id).maybeSingle();
    const name = (p?.first_name || (p?.full_name ?? "").split(" ")[0] || "").trim() || null;
    const text = personalize(b.body, name);
    const now = new Date().toISOString();
    let res: { ok: boolean; id?: string; error?: string };
    if (r.channel === "telegram") {
      const { data: l } = await sb.from("tg_links").select("chat_id, blocked_at").eq("user_id", r.user_id).maybeSingle();
      if (!l || l.blocked_at) res = { ok: false, error: "Telegram ulanmagan" };
      else {
        const t = await tg("sendMessage", { chat_id: l.chat_id, text: toNew(text), disable_web_page_preview: true });
        if (!t.ok && t.status === 403) await sb.from("tg_links").update({ blocked_at: now }).eq("chat_id", l.chat_id);
        res = t.ok ? { ok: true, id: String(t.result?.message_id ?? "") } : { ok: false, error: `${t.status} ${t.description ?? ""}` };
      }
    } else {
      const { data: u } = await sb.auth.admin.getUserById(r.user_id);
      const to = u?.user?.email;
      res = to ? await mail(to, b.subject ?? "Kompas Lab", text, b.kind === "marketing", r.user_id) : { ok: false, error: "Email yoʻq" };
    }
    await sb.from("broadcast_recipients").update(res.ok
      ? { status: "sent", sent_at: now, provider_id: res.id ?? null }
      : { status: "failed", error: (res.error ?? "").slice(0, 300) }).eq("id", r.id);
    res.ok ? sent++ : failed++;
    await sleep(r.channel === "telegram" ? 60 : 250);
  }
  await sb.from("broadcasts").update({ status: "sent", sent_at: new Date().toISOString() }).eq("id", id);
  return { ok: true, sent, failed };
}

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors(req) });
  if (req.method !== "POST") return json(req, { error: "Method Not Allowed" }, 405);
  const path = new URL(req.url).pathname;

  if (path.endsWith("/mail-flush")) {
    if (!safeEq(req.headers.get("x-kompas-flush") ?? "", FLUSH_SECRET)) return json(req, { error: "Forbidden" }, 403);
    return json(req, await mailFlush());
  }

  const admin = await adminOf(req);
  if (!admin) return json(req, { error: "Faqat admin" }, 403);
  // deno-lint-ignore no-explicit-any
  const body: any = await req.json().catch(() => ({}));
  try {
    switch (body.action) {
      case "status":
        return json(req, { telegram: !!USER_TOKEN, email: !!RESEND_KEY, from: MAIL_FROM });
      case "outreach_send":
        return json(req, await outreachSend(Number(body.id), Number(body.i)));
      case "broadcast_send":
        return json(req, await broadcastSend(Number(body.id)));
      case "mail_flush":
        return json(req, await mailFlush());
      default:
        return json(req, { error: "Nomaʼlum amal" }, 400);
    }
  } catch (e) {
    return json(req, { ok: false, error: e instanceof Error ? e.message : String(e) }, 500);
  }
});
