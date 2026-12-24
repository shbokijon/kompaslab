// Kompas Lab · tg-bot · yangi odam uchun /start (2026-12-24)
// Manba (kanal, Instagram) → "Qayerga topshirmoqchisiz?" → dastur tugmasi → M0 1-darsi.
// Matn manbada amaldagi alifboda; yuborishda index.ts dagi toNew() oʻgiradi. Narx va toʻlov havolasi bu yerda yoʻq.

const SITE = "https://www.kompaslab.uz/";

// Havola: t.me/yordam_klab_bot?start=<kalit>. Qiymat: [utm_source, utm_medium] (docs/UTM.md)
export const SRC: Record<string, [string, string]> = {
  kanal: ["telegram_kompaslab", "bot"],
  insta: ["instagram", "bot"],
  bot: ["bot", "bot"], // belgisiz kelgan
};

// Kalit → [tugma matni, dastur nomi, M0 fayl prefiksi]
export const DEST: Record<string, [string, string, string]> = {
  bak: ["Bakalavrga", "Bakalavr dasturi", "bachelor-lab"],
  mag: ["Magistraturaga", "Magistratura dasturi", "master-lab"],
  phd: ["PhD ga", "PhD dasturi", "phd-lab"],
  gks: ["Koreyaga, GKS bilan", "GKS dasturi", "gks-lab"],
  usa: ["AQShga", "USA dasturi", "usa-lab"],
};

export const srcOf = (arg: string): string => (Object.hasOwn(SRC, arg) ? arg : "bot");

export function m0Url(dest: string, src: string): string {
  const [s, m] = SRC[srcOf(src)];
  return `${SITE}${DEST[dest][2]}-m0-1.html?utm_source=${s}&utm_medium=${m}&utm_campaign=tg_start`;
}

export const START_TEXT =
  "Assalomu alaykum! Bu Kompas Lab boti.\n\n" +
  "Xorijda oʻqishga tayyorgarlikni nimadan boshlashni shu yerda aniqlaymiz.\n\n" +
  "Qayerga topshirmoqchisiz?";

type Btn = { text: string; callback_data?: string; url?: string };

export function startKb(src: string): Btn[][] {
  const b = (k: string): Btn => ({ text: DEST[k][0], callback_data: `d:${k}:${srcOf(src)}` });
  return [[b("bak"), b("mag")], [b("phd"), b("usa")], [b("gks")], [{ text: "Savolim bor", callback_data: "q" }]];
}

export function destReply(dest: string, src: string): { text: string; kb: Btn[][] } {
  return {
    text: `Sizga ${DEST[dest][1]} mos keladi.\n\n` +
      "Birinchi modul (M0) bepul. 1-darsda ariza muddatingizni belgilaysiz.\n\n" +
      "Dars saytda ochiladi. Kirish uchun hisob kerak, roʻyxatdan oʻtish ham bepul.",
    kb: [
      [{ text: "1-darsni boshlash", url: m0Url(dest, src) }],
      [{ text: "Boshqa dastur", callback_data: `b:${srcOf(src)}` }, { text: "Savolim bor", callback_data: "q" }],
    ],
  };
}
