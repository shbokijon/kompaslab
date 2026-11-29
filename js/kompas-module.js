// ═══════════════════════════════════════════════════════════════
//  KOMPAS LAB — kompas-module.js (2026-10-18)
//  M0 modulining uch koʻrinishi (bitta manbadan tools/modules/build.py yigʻadi):
//    hub    <nom>.html          — modul: maqsad, darslar yoʻli, nishonlar
//    lesson <nom>-N.html        — bitta dars (toʻrt qism), oldingi/keyingi
//    yakun  <nom>-yakun.html    — vositalar, nishonlar, qaror va rozilik
//  Modulning oʻz JS kodi (XP, darslar, vositalar) oʻzgarmaydi: sahifa toʻliq DOM bilan
//  keladi, bu fayl faqat koʻrinishni tanlaydi va navigatsiyani quradi.
//  Progress: modulning localStorage kaliti (KMOD.key), hamma sahifalarga umumiy.
// ═══════════════════════════════════════════════════════════════
(function () {
  var M = window.KMOD; if (!M) return;
  // Progressni hisobga bogʻlash va oʻqish voqealari (js/kompas-sync.js)
  if (!window.KompasSync && !document.querySelector('script[src$="kompas-sync.js"]')) {
    var ks = document.createElement("script"); ks.src = "js/kompas-sync.js"; ks.defer = true; document.head.appendChild(ks);
  }
  // M0 is free for authenticated users only. Never override each page's auth gate.
  // Vercel middleware also enforces access before HTML is served.
  var body = document.body, view = body.getAttribute("data-kview"), curId = body.getAttribute("data-klesson");
  // Video joyi boʻlgan hub/yakun sahifalarida ham pleyer (2026-11-19)
  if (view !== "lesson" && document.querySelector("[data-kvideo]") && !document.querySelector('script[src$="m0-video.js"]')) {
    var kv0 = document.createElement("script"); kv0.src = "js/m0-video.js"; kv0.defer = true; document.head.appendChild(kv0);
  }
  var L = M.lessons, N = L.length;
  function $(s, r) { return (r || document).querySelector(s); }
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function state() { try { return JSON.parse(localStorage.getItem(M.key) || "{}") || {}; } catch (e) { return {}; } }
  function page(i) { return M.base + "-" + (i + 1) + ".html"; }
  var YAKUN = M.base + "-yakun.html", HUB = M.base + ".html";
  // Soʻz va yakun nomi (2026-11-19, Master M0 v2): KMOD.word "Qadam" boʻlsa "Dars 0.1" oʻrniga "Qadam 1"
  var W = M.word || "", YN = M.yakunName || "Yakun: vositalar va qaror", YS = W ? "Natija" : "Yakun";
  function lname(i) { return W ? W + " " + (i + 1) : "Dars " + L[i].num; }
  var UNIT = W ? W.toLowerCase() : "dars";
  function idx(id) { for (var i = 0; i < N; i++) if (L[i].id === id) return i; return -1; }

  // ── Sahifa ichidagi havolalarni alohida sahifalarga yoʻnaltirish ──
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    var h = a.getAttribute("href").slice(1); if (!h) return;
    var i = idx(h);
    if (i >= 0) { a.setAttribute("href", page(i)); return; }
    if (/^(tool-|qaror$|vositalar$|nishonlar$)/.test(h) && view !== "yakun") a.setAttribute("href", YAKUN + "#" + h);
  });

  function crumb(extra) {
    return '<nav class="kl-crumb" aria-label="Yoʻl"><a href="index.html">Kompas Lab</a><span aria-hidden="true">/</span><a href="' + M.lab + '">' + esc(M.labName) + '</a><span aria-hidden="true">/</span>' +
      (extra ? '<a href="' + HUB + '">' + esc(M.mod) + '</a><span aria-hidden="true">/</span><span>' + esc(extra) + "</span>" : "<span>" + esc(M.mod) + "</span>") + "</nav>";
  }
  function steps(S, cur) {
    var done = S.done || {}, h = "";
    L.forEach(function (l, i) {
      var c = l.id === cur ? "cur" : done[l.id] ? "done" : "";
      h += '<a class="' + c + '" href="' + page(i) + '"' + (c === "cur" ? ' aria-current="page"' : "") + ' title="' + esc(lname(i) + ": " + l.title) + '"><i>' + (done[l.id] && c !== "cur" ? "✓" : esc(l.num.split(".").pop())) + "</i><span>" + esc(l.short || l.num) + "</span></a>";
    });
    var yc = cur === "yakun" ? "cur" : done.dec ? "done" : "";
    h += '<a class="' + yc + '" href="' + YAKUN + '"' + (yc === "cur" ? ' aria-current="page"' : "") + ' title="' + esc(YN) + '"><i>' + (done.dec && yc !== "cur" ? "✓" : "★") + "</i><span>" + YS + "</span></a>";
    return '<div class="kl-steps" aria-label="Modul darslari">' + h + "</div>";
  }
  function firstOpen(S) { var d = S.done || {}; for (var i = 0; i < N; i++) if (!d[L[i].id]) return i; return -1; }
  var wrap = $("main .wrap");

  // ═══ HUB ═══
  if (view === "hub") {
    var S = state(), d = S.done || {}, nd = 0; L.forEach(function (l) { if (d[l.id]) nd++; });
    var fo = firstOpen(S);
    // Hero ostida asosiy tugma
    var facts = $(".hero .facts");
    if (facts) {
      var go = fo < 0 ? (d.dec ? HUB + "#nishonlar" : YAKUN) : page(fo);
      var label = fo < 0 ? (d.dec ? (W ? "Natijamni koʻrish" : "Modul yakunlangan") : (W ? "Natijamni koʻrish" : "Yakuniy bosqichga oʻtish")) : nd ? "Davom etish: " + lname(fo) : (W ? "Boshladik" : "Birinchi darsni boshlash");
      if (W && fo < 0) go = YAKUN;
      var act = el("div", "kl-hub-actions");
      act.innerHTML = '<a class="btn btn-p" href="' + go + '" data-dir="next">' + esc(label) + '</a><a class="btn btn-g" href="' + M.lab + '">' + esc(M.labName) + " sahifasi</a>";
      facts.parentNode.insertBefore(act, facts.nextSibling);
    }
    // Darslar yoʻli
    var sec = $("#darslar");
    if (sec) {
      var sub = $(".sub", sec);
      if (sub) sub.textContent = "Jarayon hisobingizda saqlanadi: " + nd + " / " + N + " " + UNIT + " yakunlangan.";
      var ol = el("ol", "kl-route kl-hub-route"); ol.setAttribute("data-needle", "");
      L.forEach(function (l, i) {
        var done = !!d[l.id], cur = i === fo;
        var li = el("li", "kl-st" + (done ? " is-done" : cur ? " is-current" : ""));
        li.innerHTML = '<a href="' + page(i) + '"><span class="kl-st-n">' + (done ? "✓" : esc(W ? String(i + 1) : l.num)) + '</span><span class="kl-st-b"><b>' + esc(l.title) + "</b><small>" + esc(l.meta || "") + '</small></span><span class="kl-st-s">' + (done ? "Yakunlangan" : cur ? (nd ? "Davom etish" : "Boshlash") : esc(lname(i))) + "</span></a>";
        ol.appendChild(li);
      });
      var yk = el("li", "kl-st" + (d.dec ? " is-done" : fo < 0 ? " is-current" : ""));
      yk.innerHTML = '<a href="' + YAKUN + '"><span class="kl-st-n">' + (d.dec ? "✓" : "★") + '</span><span class="kl-st-b"><b>' + esc(YN) + '</b><small>' + esc(M.yakunMeta) + '</small></span><span class="kl-st-s">' + (d.dec ? (W ? "Tayyor" : "Tasdiqlangan") : YS) + "</span></a>";
      ol.appendChild(yk);
      (sub || $("h2", sec)).insertAdjacentElement("afterend", ol);
    }
  }

  // ═══ DARS ═══
  if (view === "lesson") {
    var i = idx(curId), art = document.getElementById(curId);
    if (i < 0 || !art) return;
    // Dars videosi (YouTube, 2026-11-19): roʻyxat data/m0-video.json, pleyer js/m0-video.js
    if (!document.querySelector('script[src$="m0-video.js"]')) { var kv = document.createElement("script"); kv.src = "js/m0-video.js"; kv.defer = true; document.head.appendChild(kv); }
    var S2 = state(), l = L[i];
    art.classList.add("kl-cur", "open");
    var hd = $(".l-head", art); if (hd) { hd.setAttribute("aria-expanded", "true"); hd.hidden = true; }
    // Birinchi qism ochilgan deb belgilanadi (modul kodi: tab bosilishi)
    var t0 = $(".tab", art); if (t0 && !((S2.seen || {})[curId] || []).length) t0.click();
    // "Keyingi qism" tugmasi (2026-11-17): 4 qism oʻqilmaguncha asosiy tugma keyingi qismni ochadi,
    // "Darsni yakunlash" faqat hammasi oʻqilganda koʻrinadi (CSS: .kl-all).
    var tabs = [].slice.call(art.querySelectorAll(".tab")), lf = $(".l-foot", art), cbtn = $("[data-complete]", art);
    // Tabsiz dars (Master M0 v2): yakunlash tugmasi darhol koʻrinadi
    if (tabs.length <= 1) art.classList.add("kl-all");
    if (tabs.length > 1 && lf && cbtn) {
      var nb = el("button", "btn btn-p kl-nextpart"); nb.type = "button"; lf.insertBefore(nb, cbtn);
      var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
      var curTab = function () { for (var k = 0; k < tabs.length; k++) if (tabs[k].getAttribute("aria-selected") === "true") return k; return 0; };
      var updParts = function () {
        var all = true, k, firstUnseen = -1;
        for (k = 0; k < tabs.length; k++) if (!tabs[k].classList.contains("v")) { all = false; if (firstUnseen < 0) firstUnseen = k; }
        art.classList.toggle("kl-all", all);
        if (all) { nb.hidden = true; return; }
        var c = curTab(), n = c + 1 < tabs.length ? c + 1 : firstUnseen;
        nb.hidden = false; nb.setAttribute("data-to", n);
        nb.textContent = "Keyingi: " + tabs[n].textContent.replace(/\s+/g, " ").trim() + " →";
      };
      nb.addEventListener("click", function () {
        var n = +nb.getAttribute("data-to"); if (!tabs[n]) return;
        tabs[n].click();
        var tb = $(".tabs", art);
        if (tb) { var y = tb.getBoundingClientRect().top + window.pageYOffset - 90; if (y < window.pageYOffset) window.scrollTo({ top: y, behavior: reduce ? "auto" : "smooth" }); }
        tabs[n].focus({ preventScroll: true });
        setTimeout(updParts, 40);
      });
      art.addEventListener("click", function () { setTimeout(updParts, 40); });
      updParts();
    }
    var tags = $(".l-m", art), ic = $(".l-ic img", art);
    var head = el("div", "kl-lhead");
    head.innerHTML = crumb(lname(i)) + steps(S2, curId) + '<h1>' + esc(l.title) + '</h1><div class="kl-lmeta">' + (tags ? tags.innerHTML : "") + "</div>";
    wrap.insertBefore(head, wrap.firstChild);
    var prev = i > 0 ? [page(i - 1), W ? "Oldingi " + UNIT : "Oldingi dars", lname(i - 1) + ": " + L[i - 1].title] : [HUB, "Modul sahifasi", M.mod + ": " + (W ? "boshiga qaytish" : "barcha darslar")];
    var next = i < N - 1 ? [page(i + 1), W ? "Keyingi " + UNIT : "Keyingi dars", lname(i + 1) + ": " + L[i + 1].title] : [YAKUN, W ? "Natija" : "Yakuniy bosqich", W ? YN : "Vositalar, nishonlar va qaror"];
    var foot = el("div", "kl-lfoot");
    foot.innerHTML = '<div class="kl-pager"><a class="pv" rel="prev" data-kkey data-dir="prev" href="' + prev[0] + '"><small>' + prev[1] + "</small><b>" + esc(prev[2]) + '</b></a><a class="nx" rel="next" data-kkey data-dir="next" href="' + next[0] + '"><small>' + next[1] + "</small><b>" + esc(next[2]) + '</b></a></div><p class="kl-keys"><kbd>←</kbd> <kbd>→</kbd> oldingi va keyingi sahifa</p>';
    $("#darslar").appendChild(foot);
    document.title = lname(i) + ": " + l.title + " · " + M.labName + " " + M.mod + " | Kompas Lab";

    // Oʻqish progressi
    var rb = el("div", "kl-read", "<i></i>"); rb.setAttribute("aria-hidden", "true"); body.appendChild(rb);
    var bar = rb.firstChild, tick = false;
    function read() {
      tick = false; var r = art.getBoundingClientRect(), h = r.height - window.innerHeight * 0.6;
      var p = h > 0 ? Math.min(1, Math.max(0, -r.top / h)) : 1; bar.style.width = (p * 100).toFixed(1) + "%";
    }
    window.addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(read); } }, { passive: true });
    art.addEventListener("click", function () { setTimeout(read, 50); });
    read();

    // Dars yakunlanganda: tabrik oynasi va keyingi qadam
    var was = !!(S2.done || {})[curId];
    var DXP = (($("[data-complete]", art) || { getAttribute: function () { return null; } }).getAttribute("data-xp")) || 20;
    var dlg = el("div", "kl-done");
    dlg.setAttribute("role", "dialog"); dlg.setAttribute("aria-modal", "true"); dlg.setAttribute("aria-labelledby", "klDoneT");
    dlg.innerHTML = '<div class="kl-done-c"><svg viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="38"/><path d="M26 43 L37 54 L59 31"/></svg><span class="kl-xp">+' + DXP + ' XP</span><h2 id="klDoneT">' + esc(lname(i)) + ' yakunlandi</h2><p>' + (i < N - 1 ? "Keyingisi: " + esc(lname(i + 1)) + ". " + esc(L[i + 1].title) : (W ? "Hamma javoblar tayyor. Natijangiz hisoblandi." : "Hamma darslar oʻqildi. Endi vositalar va qaror.")) + '</p><a class="btn btn-p" rel="next" data-dir="next" href="' + next[0] + '">' + (i < N - 1 ? (W ? "Keyingi " + UNIT + "ga oʻtish" : "Keyingi darsga oʻtish") : (W ? "Natijamni koʻrish" : "Yakuniy bosqichga oʻtish")) + '</a><button type="button" class="btn btn-g" data-close>' + (W ? "Shu yerda qolish" : "Shu darsda qolish") + '</button></div>';
    body.appendChild(dlg);
    function close() { dlg.classList.remove("on"); }
    // 2026-11-29 (asoschi): 1-dars tugaganda Telegram botni ulash taklifi (ulanmagan va kirgan boʻlsa).
    // Sabab: 32 foydalanuvchidan 5 tasi ulangan, davom etish eslatmasi qolganlarga yetmaydi.
    function tgOffer() {
      var box = el("div", "kl-tg"); box.hidden = true;
      var c = $(".kl-done-c", dlg); if (!c) return;
      c.appendChild(box);
      function go() {
        if (!window.KompasTgLink) return;
        var pr = KompasTgLink.mountCard(box, {
          title: "Davom etishni unutmaslik uchun",
          text: "Telegram botni ulang: M0 da toʻxtab qolsangiz, shu botga eslatma yozamiz. Haftasiga koʻpi bilan bitta.",
          hideKey: "kompas_tg_l1_hide_v1", hideDays: 30
        });
        if (pr && pr.catch) pr.catch(function () { box.hidden = true; });
      }
      if (window.KompasTgLink) go();
      else { var s = document.createElement("script"); s.src = "js/tg-link.js"; s.onload = go; document.head.appendChild(s); }
    }
    dlg.addEventListener("click", function (e) { if (e.target === dlg || e.target.hasAttribute("data-close")) close(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
    var cb = $("[data-complete]", art);
    if (cb) cb.addEventListener("click", function () {
      setTimeout(function () {
        var now = !!(state().done || {})[curId];
        if (now && !was) {
          was = true;
          var st = $(".kl-steps a.cur i", head); if (st) st.textContent = "✓";
          dlg.classList.add("on"); setTimeout(function () { var a = $("a", dlg); if (a) a.focus(); }, 60);
          if (i === 0) tgOffer();
          if (window.KSfx) setTimeout(function () { KSfx.play("chime"); }, 520);
        }
      }, 80);
    });
  }

  // ═══ YAKUN ═══
  if (view === "yakun") {
    var S3 = state();
    var hd3 = el("div", "kl-lhead");
    hd3.innerHTML = crumb(YS) + steps(S3, "yakun") + "<h1>" + esc((($("[data-yakun-title]") || {}).getAttribute ? $("[data-yakun-title]").getAttribute("data-yakun-title") : "") || "Yakun: vositalar, nishonlar va qaror") + "</h1><div class=\"kl-lmeta\"><span>" + esc(M.yakunMeta) + "</span></div>";
    wrap.insertBefore(hd3, wrap.firstChild);
    var f3 = el("div", "kl-lfoot");
    f3.innerHTML = '<div class="kl-pager"><a class="pv" rel="prev" data-kkey data-dir="prev" href="' + page(N - 1) + '"><small>Oldingi ' + UNIT + '</small><b>' + esc(lname(N - 1)) + ": " + esc(L[N - 1].title) + '</b></a><a class="nx' + (W ? "" : " primary") + '" rel="next" data-kkey data-dir="next" href="' + HUB + '"><small>Modul sahifasi</small><b>' + esc(M.mod) + ": umumiy koʻrinish</b></a></div>";
    var q = $("#qaror"); (q || wrap).insertAdjacentElement("afterend", f3);
    document.title = YN + " · " + M.labName + " " + M.mod + " | Kompas Lab";

    // Tayyorgarlik koʻrsatkichi (2026-11-18, asoschi): ochiq dastur sahifasidan olib tashlandi, faqat M0 oxirida.
    // Vositalar roʻyxatida oxirgi boʻladi; natija saqlangach ostida obunaga yoʻl chiqadi (narx sahifasi sotuv holatini oʻzi hal qiladi).
    var rs = $("#tool-rs"), vs = $("#vositalar");
    // Modulning oʻz reja bloki boʻlsa (#klPlan, Master M0 2026-11-19), umumiy obuna tugmasi qoʻshilmaydi
    if (rs && vs && rs.parentNode && !document.getElementById("klPlan")) {
      var last = vs.querySelectorAll(".tool"); last = last[last.length - 1];
      if (last && last !== rs) last.insertAdjacentElement("afterend", rs);
      var price = M.lab.replace(/\.html$/, "") + "-narxlar.html";
      var cta = el("div", "kl-rs-cta", '<p><b>Natijangiz tayyor.</b> Keyingi qadamlar obuna bilan ochiladi: 1 ta bosqich yoki toʻliq dastur.</p><div class="row"><a class="btn btn-p" href="' + price + '" data-snd="nav">Davom etish: narx va obuna</a></div>');
      var btn = $("#rsBtn"), res = $("#rsRes");
      (res || btn || rs).insertAdjacentElement("afterend", cta);
      function rsDone() { var t = state().rs; return t && (t.total != null || t.avg != null || t.ans); }
      cta.hidden = !rsDone();
      if (btn) btn.addEventListener("click", function () { setTimeout(function () { if (rsDone()) cta.hidden = false; }, 60); });
    }
  }
})();
