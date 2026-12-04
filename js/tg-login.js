/* Kompas Lab — Telegram orqali kirish (2026-12-04).
 * Telegram OpenID Connect + PKCE. Server qismi: supabase/functions/tg-login.
 * KompasTgLogin.config()  → client_id yoki null (sirlar qoʻyilmagan boʻlsa tugma koʻrinmaydi)
 * KompasTgLogin.start({ consent, next }) → oauth.telegram.org ga oʻtadi, qaytish tg-callback sahifasiga
 * KompasTgLogin.finish()  → tg-callback.html chaqiradi: kodni sessiyaga almashtiradi
 */
(function () {
  var FN = "https://usxpkmbjrdllnitlzdpq.supabase.co/functions/v1/tg-login";
  var KEY = "kompas_tg_login";
  var SCOPE = "openid profile phone telegram:bot_access";

  function b64url(bytes) {
    var s = "";
    for (var i = 0; i < bytes.length; i++) s += String.fromCharCode(bytes[i]);
    return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function rand(n) { var a = new Uint8Array(n); crypto.getRandomValues(a); return b64url(a); }
  async function sha256(s) {
    var d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
    return b64url(new Uint8Array(d));
  }
  function redirectUri() { return location.origin + "/tg-callback"; }

  var cfg = null;
  async function config() {
    if (cfg) return cfg.client_id;
    try {
      var c = sessionStorage.getItem(KEY + "_cfg");
      if (c) { cfg = JSON.parse(c); return cfg.client_id; }
    } catch (e) {}
    try {
      var r = await fetch(FN + "/config", { cache: "no-store" });
      cfg = r.ok ? await r.json() : { client_id: null };
    } catch (e) { cfg = { client_id: null }; }
    try { if (cfg.client_id) sessionStorage.setItem(KEY + "_cfg", JSON.stringify(cfg)); } catch (e) {}
    return cfg.client_id;
  }

  async function start(o) {
    o = o || {};
    var id = await config();
    if (!id) throw new Error("NOT_CONFIGURED");
    var v = rand(48), st = rand(18);
    var rec = { v: v, s: st, consent: !!o.consent, next: o.next || "", at: Date.now() };
    // localStorage: Telegram ilovasidan qaytishda brauzer yangi oyna ochishi mumkin
    try { localStorage.setItem(KEY, JSON.stringify(rec)); } catch (e) {}
    var q = new URLSearchParams({
      client_id: id, redirect_uri: redirectUri(), response_type: "code", scope: SCOPE,
      state: st, code_challenge: await sha256(v), code_challenge_method: "S256"
    });
    location.href = "https://oauth.telegram.org/auth?" + q.toString();
  }

  // Natija: { ok, isNew, next } yoki { error: "NEED_CONSENT" | "DENIED" | "STATE" | "SERVER" | "NET" ... }
  async function finish(sb) {
    var p = new URLSearchParams(location.search);
    var rec = null;
    try { rec = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {}
    if (p.get("error")) return { error: p.get("error") === "access_denied" ? "DENIED" : "TG" };
    var code = p.get("code");
    if (!code || !rec || rec.s !== p.get("state") || Date.now() - rec.at > 15 * 60 * 1000) return { error: "STATE" };
    try { localStorage.removeItem(KEY); } catch (e) {}
    var res, j;
    try {
      res = await fetch(FN + "/exchange", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          code: code, code_verifier: rec.v, redirect_uri: redirectUri(), consent: rec.consent,
          utm: (window.KompasUTM && window.KompasUTM.get()) || null
        })
      });
      j = await res.json();
    } catch (e) { return { error: "NET" }; }
    if (!res.ok || !j.token_hash) return { error: (j && j.error) || "SERVER", next: rec.next };
    var v = await sb.auth.verifyOtp({ token_hash: j.token_hash, type: "magiclink" });
    if (v.error || !v.data || !v.data.session) return { error: "SESSION" };
    return { ok: true, isNew: !!j.is_new, next: rec.next };
  }

  window.KompasTgLogin = { config: config, start: start, finish: finish };
})();
