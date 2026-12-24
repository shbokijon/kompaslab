// tg-bot sinovi: Telegram va baza soxta, tarmoqqa chiqmaydi.
// deno run -A --import-map=tools/bot/import_map.json tools/bot/test_bot.ts
// Ikki holat: sinov (LIVE_FOR_ALL=false) va hammaga (true).
// deno-lint-ignore-file no-explicit-any
const SRC_DIR = new URL("../../supabase/functions/tg-bot/", import.meta.url);
const ADMIN = 255077744, NEW = 111, LINKED = 222;
let fails = 0;
const ok = (c: unknown, n: string) => { console.log((c ? "ok   " : "XATO ") + n); if (!c) fails++; };

for (const [k, v] of Object.entries({ TG_USER_BOT_TOKEN: "U", TG_ADMIN_BOT_TOKEN: "A", TG_WEBHOOK_SECRET: "sirsir", TG_FLUSH_SECRET: "fl", SUPABASE_URL: "http://x", SUPABASE_SERVICE_ROLE_KEY: "k" })) Deno.env.set(k, v);

let calls: { m: string; b: any }[] = [], mid = 1000;
globalThis.fetch = ((u: any, i: any) => {
  const b = JSON.parse(i.body);
  calls.push({ m: String(u).split("/").pop()!, b });
  return Promise.resolve(new Response(JSON.stringify({ ok: true, result: { message_id: ++mid, url: "https://w" } })));
}) as any;
let handler: any;
(Deno as any).serve = (h: any) => { handler = h; };
const db: any = (globalThis as any).__db = {};

for (const live of [false, true]) {
  console.log(`\n== LIVE_FOR_ALL = ${live}`);
  Object.assign(db, {
    tg_admins: [{ chat_id: ADMIN, active: true }, { chat_id: 333, active: true }],
    tg_links: [{ user_id: "u2", chat_id: LINKED, tg_username: "ali", blocked_at: "2026-12-01" }],
    profiles: [{ id: "u2", full_name: "Ali Valiyev", first_name: "Ali" }],
    enrollments: [], tg_support: [], conversion_events: [], outreach_queue: [],
    kompas_user_state: [{ user_id: "u2", key: "kompas_master_m0_v1", value: { seen: { l1: 1, l2: 1 }, done: { l1: 1 } } }],
  });
  const dir = await Deno.makeTempDir();
  for (const f of ["index.ts", "welcome.ts", "start.ts"]) {
    let s = await Deno.readTextFile(new URL(f, SRC_DIR));
    if (f === "index.ts") s = s.replace(/const LIVE_FOR_ALL = \w+;/, `const LIVE_FOR_ALL = ${live};`);
    await Deno.writeTextFile(`${dir}/${f}`, s);
  }
  await import(`file://${dir}/index.ts`);
  const hook = async (u: any, sec = "sirsir") => {
    calls = [];
    const r = await handler(new Request("http://x/tg-bot/webhook", { method: "POST", headers: { "x-telegram-bot-api-secret-token": sec }, body: JSON.stringify(u) }));
    return r.status;
  };
  const msg = (id: number, x: any) => ({ message: { message_id: 5, chat: { id, type: "private" }, from: { id, username: "u" + id }, ...x } });
  const cb = (id: number, data: string) => ({ callback_query: { id: "1", from: { id }, data, message: { message_id: 7, chat: { id, type: "private" } } } });
  const to = (id: number) => calls.filter((c) => c.b.chat_id === id);
  const kb = (c: any) => (c?.b.reply_markup?.inline_keyboard ?? []).flat();

  ok(await hook(msg(NEW, { text: "/start" }), "yolgon") === 403 && !calls.length, "notoʻgʻri sir rad etiladi");

  await hook(msg(NEW, { text: "/start insta" }));
  ok(kb(to(NEW)[0]).length === (live ? 6 : 0), "yangi odam /start insta: " + (live ? "6 tugma" : "eski matn"));
  ok(db.conversion_events.length === (live ? 1 : 0), "oʻlchov yozuvi: " + (live ? 1 : 0));
  if (live) {
    ok(!JSON.stringify(db.conversion_events).includes(":" + NEW) && db.conversion_events[0].visitor_id.length === 27, "Telegram ID ochiq yozilmaydi");
    await hook(msg(NEW, { text: "/start insta" }));
    ok(db.conversion_events.length === 1, "takror /start bir marta sanaladi");
    for (const d of ["bak", "mag", "phd", "gks", "usa"]) {
      await hook(cb(NEW, `d:${d}:insta`));
      const u = kb(to(NEW)[0])[0]?.url ?? "";
      const file = new URL(u).pathname.slice(1);
      ok(u.includes("utm_source=instagram") && (await Deno.stat(new URL("../../" + file, import.meta.url)).then(() => true, () => false)), `${d}: ${file} bor, UTM toʻgʻri`);
    }
    await hook(cb(NEW, "q"));
    ok(to(NEW)[0]?.b.text.includes("ekran rasmini"), "Savolim bor");
    await hook(cb(NEW, "d:constructor:x")); await hook(cb(NEW, "d:abc:insta"));
    ok(to(NEW).length === 0, "nomaʼlum tugma eʼtiborsiz");
  }

  await hook(msg(NEW, { text: "/yordam" }));
  ok(to(NEW)[0]?.b.text.includes("ekran rasmini") === live, "/yordam rasm haqida faqat rasm qabul qilinganda aytadi");
  await hook(msg(NEW, { photo: [{}], caption: "Click xato berdi" }));
  const cp = calls.filter((c) => c.m === "copyMessage");
  ok(cp.length === (live ? 2 : 0), "rasm adminlarga: " + (live ? "2 ta" : "sinovda yoʻq"));
  if (live) {
    ok(cp[0].b.caption.endsWith("Click xato berdi"), "rasm izohi saqlanadi");
    ok(db.tg_support.length === 2 && to(NEW).length === 1, "javob yoʻli yozildi, talabaga tasdiq");
    const aid = db.tg_support[0].admin_message_id;
    await hook(msg(ADMIN, { text: "Qarab chiqdik", reply_to_message: { message_id: aid } }));
    ok(to(NEW)[0]?.b.text.includes("Qarab çiqdik"), "admin javobi talabaga yetadi");
    await hook(msg(ADMIN, { voice: {}, reply_to_message: { message_id: aid } }));
    ok(to(NEW)[0]?.m === "copyMessage", "admin ovozli javobi yetadi");
    await hook(msg(NEW, { sticker: {} }));
    ok(to(NEW)[0]?.b.text.startsWith("Buni jamoaga"), "stikerga izoh");
    await hook(msg(NEW, { pinned_message: {} }));
    ok(!calls.length, "xizmat xabariga javob yoʻq");
    await hook(msg(NEW, { photo: [{}], media_group_id: "g" })); await hook(msg(NEW, { photo: [{}], media_group_id: "g" }));
    ok(to(NEW).length === 0 && calls.length === 2, "albomga bitta tasdiq");
    await hook(msg(NEW, { text: "a" })); await hook(msg(NEW, { text: "b" })); await hook(msg(NEW, { text: "c" }));
    ok(to(NEW)[0]?.b.text.includes("5 ta xabar"), "soatiga 5 ta chegarasi");
  }

  await hook(msg(LINKED, { text: "/start" }));
  ok(db.tg_links[0].blocked_at === null, "blokdan chiqqan odam tiklanadi");
  if (live) ok(kb(to(LINKED)[0])[0]?.url.includes("master-lab-m0-2") && to(LINKED)[0].b.text.startsWith("Salom, Ali!"), "ulangan odam: keyingi dars");
  await hook(msg(ADMIN, { text: "/start sinov" }));
  ok(kb(to(ADMIN)[0]).length === 6, "admin /start sinov: yangi koʻrinish");
  const all = calls.map((c) => JSON.stringify(c.b)).join();
  ok(!/[ʻ]|sh|ch/i.test(to(ADMIN)[0].b.text), "matn yangi alifboda"); void all;
  if (live) {
    await hook(msg(ADMIN, { text: "/start sinov" })); console.log("\n--- 1-xabar\n" + to(ADMIN)[0].b.text + "\n" + kb(to(ADMIN)[0]).map((b: any) => `[${b.text}]`).join(" "));
    await hook(cb(ADMIN, "d:mag:kanal")); console.log("\n--- 2-xabar\n" + to(ADMIN)[0].b.text + "\n" + kb(to(ADMIN)[0]).map((b: any) => `[${b.text}]`).join(" "));
  }
}
console.log(fails ? `\n${fails} ta xato` : "\nHammasi oʻtdi");
Deno.exit(fails ? 1 : 0);
