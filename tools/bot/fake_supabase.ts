// test_bot.ts uchun xotiradagi baza: faqat bot ishlatadigan amallar.
// deno-lint-ignore-file no-explicit-any
export function createClient(..._a: any[]): any {
  const from = (t: string) => {
    const db = (globalThis as any).__db;
    let rows: any[] = db[t] ?? [], patch: any = null, head = false;
    const f = (fn: (r: any) => boolean) => { rows = rows.filter(fn); return q; };
    const run = () => { if (patch) rows.forEach((r) => Object.assign(r, patch)); return { data: rows, error: null, count: rows.length }; };
    const q: any = {
      select: (_: string, o?: any) => { head = !!o?.head; return q; },
      eq: (c: string, v: any) => f((r) => r[c] === v), gte: (c: string, v: any) => f((r) => r[c] >= v),
      in: (c: string, v: any[]) => f((r) => v.includes(r[c])), is: () => q, lt: () => q, like: () => q, order: () => q, limit: () => q,
      update: (p: any) => { patch = p; return q; },
      insert: (r: any) => { db[t].push({ created_at: new Date().toISOString(), ...r }); return Promise.resolve({ error: null }); },
      upsert: (r: any) => { if (!db[t].some((x: any) => x.dedup_key === r.dedup_key)) db[t].push(r); return Promise.resolve({ error: null }); },
      maybeSingle: () => Promise.resolve({ data: run().data[0] ?? null, error: null }),
      then: (res: any, rej: any) => Promise.resolve(run()).then(res, rej),
    };
    void head;
    return q;
  };
  return { from, rpc: () => Promise.resolve({ data: null, error: null }), auth: { admin: { getUserById: () => Promise.resolve({ data: null }) } } };
}
