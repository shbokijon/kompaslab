// tg-bot/index.ts dagi toNew() nusxasi (2026-11-29). U yerda EX oʻzgarsa, bu yerga ham koʻchiring.
// ---------- Yangi alifbo (js/alifbo.js bilan bir xil boʻlishi kerak) ----------
// EX: sh/ch li xorijiy soʻzlar oʻgirilmaydi. Saytdagi EX roʻyxati kengaysa, bu yerga ham qoʻshiladi.
export const EX = new Set([
  "bachelor", "research", "scholarship", "scholarships", "school", "chevening", "fellowship",
  "english", "phd", "click", "telegram", "kompaslab", "check", "checklist", "brag", "sheet",
  "shortlist", "tech", "match", "pitch", "coach", "search", "fresh",
]);
const OK = "ʻ"; // ʻ
const TUTUQ = "ʼ"; // ʼ

function convertWord(w: string): string {
  if (EX.has(w.toLowerCase().replace(/[^a-z]/gi, ""))) return w;
  return w
    .replace(new RegExp("O" + OK, "g"), "Ö").replace(new RegExp("o" + OK, "g"), "ö")
    .replace(new RegExp("G" + OK, "g"), "Ğ").replace(new RegExp("g" + OK, "g"), "ğ")
    .replace(/SH/g, "Ş").replace(/Sh/g, "Ş").replace(/sh/g, "ş")
    .replace(/CH/g, "Ç").replace(/Ch/g, "Ç").replace(/ch/g, "ç");
}

// URL, email, /buyruq, @username va kod qismlariga tegmaydi.
export function toNew(s: string): string {
  return s.split(/(https?:\/\/\S+|[\w.+-]+@[\w-]+\.[\w.]+|\/[a-z_]+|@\w+|`[^`]*`)/g)
    .map((part, i) => (i % 2 === 1 ? part : part.replace(new RegExp("[\\p{L}" + OK + TUTUQ + "]+", "gu"), convertWord)))
    .join("");
}

