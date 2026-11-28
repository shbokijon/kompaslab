"""UI2 (2026-11-20, asoschi): pullik modullarning telefondagi kamçiliklari.

1. Jadval: 640px dan tor ekranda har qator kartochka, ustun nomi har qiymat ustida (td[data-label]).
2. Dars tablari (Diqqat, Asosiy qism, Xulosa, Topshiriq) ekranga teng boʻlinadi, gorizontal surish yoʻq.
3. Modul xaritasi: tugallangan (.done), joriy (.cur, ramka va sokin pulsatsiya), keyingi (xira) holatlari.
4. Modul ichidagi emoji va ✓ ✗ ★ ⚠️ belgilari yagona chiziqli SVG ikonkaga almashadi
   (Lucide uslubi, ISC litsenziyasi, stroke 2). 3D ikonkalar (img/3d) oʻzgarmaydi.

Qoʻllanadigan dasturlar: UI2_LABS. Hammasi faqat <main data-ui2> ichida ishlaydi,
shuning uchun roʻyxatda yoʻq dastur oʻzgarmaydi. Belgilar faqat HTML belgilashda almashtiriladi,
<script> ichidagi satrlarga tegilmaydi (JS yasaydigan qismlar oʻz belgisi bilan qoladi).
"""
import re

UI2_LABS = ("master-lab", "bachelor-lab", "gks-lab")  # bachelor-lab: 2026-11-21 (Bakalavr v2); gks-lab: 2026-11-28


def enabled(name):
    return name.startswith(UI2_LABS) and not name.endswith("-m0")


_P = {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "list": '<rect width="8" height="4" x="8" y="2" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>',
    "copy": '<rect width="14" height="14" x="8" y="8" rx="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/>',
    "ccheck": '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M16 13H8"/><path d="M16 17H8"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "pen": '<path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/>',
    "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "filter": '<path d="M22 3H2l8 9.46V19l4 2v-8.54L22 3z"/>',
    "brief": '<rect width="20" height="14" x="2" y="7" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><path d="M12 19v3"/>',
    "star": '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
    "print": '<path d="M6 9V2h12v7"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect width="12" height="8" x="6" y="14"/>',
    "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m17 8-5-5-5 5"/><path d="M12 3v12"/>',
    "ban": '<circle cx="12" cy="12" r="10"/><path d="m4.9 4.9 14.2 14.2"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    "compass": '<circle cx="12" cy="12" r="10"/><path d="m16.24 7.76-1.8 5.41a2 2 0 0 1-1.27 1.27L7.76 16.24l1.8-5.41a2 2 0 0 1 1.27-1.27z"/>',
    "unlock": '<rect width="18" height="11" x="3" y="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 9.9-1"/>',
    "map": '<path d="M14.1 5.55a2 2 0 0 0 1.8 0l3.65-1.83A1 1 0 0 1 21 4.62v12.76a1 1 0 0 1-.55.9l-4.55 2.27a2 2 0 0 1-1.8 0l-4.2-2.1a2 2 0 0 0-1.8 0l-3.65 1.83A1 1 0 0 1 3 19.38V6.62a1 1 0 0 1 .55-.9l4.55-2.27a2 2 0 0 1 1.8 0z"/><path d="M15 5.76v15"/><path d="M9 3.24v15"/>',
    "calc": '<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M8 6h8"/><path d="M16 14v4"/><path d="M16 10h.01"/><path d="M12 10h.01"/><path d="M8 10h.01"/><path d="M12 14h.01"/><path d="M8 14h.01"/><path d="M12 18h.01"/><path d="M8 18h.01"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "scale": '<path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/>',
    "hand": '<path d="M18 11V6a2 2 0 0 0-4 0"/><path d="M14 10V4a2 2 0 0 0-4 0v2"/><path d="M10 10.5V6a2 2 0 0 0-4 0v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-6-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
    "folder": '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "building": '<rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01"/><path d="M16 6h.01"/><path d="M12 6h.01"/><path d="M12 10h.01"/><path d="M12 14h.01"/><path d="M16 10h.01"/><path d="M16 14h.01"/><path d="M8 10h.01"/><path d="M8 14h.01"/>',
    "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
}

# Belgi -> ikonka (VS16 U+FE0F bilan ham, bilmasdan ham)
_SYM = {
    "✓": "check", "✔": "check", "✗": "x", "✘": "x", "✅": "ccheck", "📋": "list", "📊": "chart",
    "📄": "file", "✉": "mail", "👥": "users", "📒": "book", "📚": "book", "📝": "pen", "✍": "pen",
    "🎯": "target", "🔍": "search", "🔻": "filter", "💼": "brief", "🧳": "brief", "🎙": "mic",
    "🎤": "mic", "★": "starf", "☆": "star", "⚠": "alert", "🖨": "print", "📤": "upload",
    # 2026-11-28: eski M0 lar (Musofir, Tadbirkor) uchun
    "⛔": "ban", "🛡": "shield", "🧭": "compass", "🔓": "unlock", "🗺": "map", "🧮": "calc", "📞": "phone",
    "⚖": "scale", "🙋": "hand", "✋": "hand", "🧑": "user", "🏢": "building", "🛠": "wrench", "🔎": "search", "🔬": "search", "🗓": "calendar", "📁": "folder",
}


def icon(name, cls="ki"):
    # "starf" = toʻla yulduz (★), "star" = boʻsh (☆): "★★★★☆" kabi baho maʼnosi saqlanadi
    fill = "currentColor" if name == "starf" else "none"
    return ('<svg class="%s" viewBox="0 0 24 24" width="1em" height="1em" fill="%s" stroke="currentColor" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>') % (cls, fill, _P["star" if name == "starf" else name])


_SYM_RE = re.compile("(" + "|".join(re.escape(k) for k in sorted(_SYM, key=len, reverse=True)) + ")️?")


def _icons_markup(html):
    """Faqat teglar orasidagi matnda (script/style/textarea dan tashqari) belgilarni almashtiradi."""
    out, pos = [], 0
    for m in re.finditer(r"<(script|style|textarea)\b.*?</\1>", html, flags=re.S | re.I):
        out.append(_icons_chunk(html[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(_icons_chunk(html[pos:]))
    return "".join(out)


def _icons_chunk(s):
    # teg atributlariga tegmaslik: faqat >...< oraligʻidagi matn
    def text(m):
        t = m.group(0)
        # "📋 Nusxa" kabi: belgidan keyingi boʻshliq ikonka oraligʻiga aylanadi
        return _SYM_RE.sub(lambda k: icon(_SYM[k.group(1)]), t)
    return re.sub(r">[^<]+<", text, s)


CSS = """<style id="kui2">
[data-ui2] svg.ki{width:1.05em;height:1.05em;vertical-align:-.16em;flex-shrink:0}
[data-ui2] .node .dot svg.ki{width:20px;height:20px;vertical-align:0}
[data-ui2] .ok svg.ki{width:.9em;height:.9em;vertical-align:-.1em}
/* 2. Tablar: teng boʻlinadi, surish yoʻq */
[data-ui2] .tabs{overflow:visible;gap:0;padding:6px 4px 0}
[data-ui2] .tab{flex:1 1 auto;min-width:0;padding:10px 4px;text-align:center;font-size:14px;white-space:nowrap}
[data-ui2] .tab .seen{margin-left:3px;width:6px;height:6px}
@media(max-width:420px){[data-ui2] .tab{font-size:13.5px;padding:10px 2px}}
@media(max-width:360px){[data-ui2] .tab{font-size:12.5px;white-space:normal;line-height:1.2}}
/* 3. Xarita holatlari */
[data-ui2] .node.cur{color:var(--accent)}
[data-ui2] .node.cur .dot{border:3px solid var(--accent);color:var(--accent);background:var(--surface);animation:kui2p 2.4s ease-in-out infinite}
[data-ui2] .node:not(.done):not(.cur){opacity:.5}
[data-ui2] .node:not(.done):not(.cur):hover{opacity:.8}
@keyframes kui2p{0%,100%{box-shadow:0 0 0 2px rgba(45,74,62,.16)}50%{box-shadow:0 0 0 7px rgba(45,74,62,0)}}
@media(prefers-reduced-motion:reduce){[data-ui2] .node.cur .dot{animation:none;box-shadow:0 0 0 3px rgba(45,74,62,.16)}}
/* 1. Jadval -> kartochka */
@media(max-width:640px){
[data-ui2] .tbl{overflow:visible}
[data-ui2] table.kst{min-width:0;font-size:14.5px}
[data-ui2] table.kst thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
[data-ui2] table.kst,[data-ui2] table.kst tbody,[data-ui2] table.kst tr,[data-ui2] table.kst td,[data-ui2] table.kst tbody th{display:block;width:100%}
[data-ui2] table.kst tr{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:8px 14px;margin:0 0 10px}
[data-ui2] table.kst td,[data-ui2] table.kst tbody th{border:0;padding:5px 0;background:none;color:inherit;text-align:left}
[data-ui2] table.kst td+td{border-top:1px dashed var(--border)}
[data-ui2] table.kst td[data-label]::before{content:attr(data-label);display:block;font-size:12px;font-weight:700;color:var(--muted);margin-bottom:1px}
[data-ui2] table.kst td:first-child{font-weight:700}
[data-ui2] table.kst td:first-child::before{font-weight:700}
[data-ui2] table.kst td:empty{display:none}
[data-ui2] table.kst input,[data-ui2] table.kst select,[data-ui2] table.kst textarea{width:100%}
}
@media print{[data-ui2] .node.cur .dot{animation:none}}
</style>
"""

JS = """<script id="kui2-js">(function(){
var main=document.querySelector("main[data-ui2]");if(!main)return;
function lab(t){var hs=[].map.call(t.querySelectorAll("thead th"),function(h){return (h.textContent||"").replace(/\\s+/g," ").trim();});
 if(hs.length<2)return;t.classList.add("kst");
 [].forEach.call(t.querySelectorAll("tbody tr"),function(r){var i=0;[].forEach.call(r.children,function(c){var n=+(c.getAttribute("colspan")||1);if(hs[i]&&c.getAttribute("data-label")!==hs[i])c.setAttribute("data-label",hs[i]);i+=n;});});}
function tables(){[].forEach.call(main.querySelectorAll("table"),lab);}
function nodes(){var f=false;[].forEach.call(main.querySelectorAll(".map .node"),function(n){var c=!f&&!n.classList.contains("done");if(c)f=true;if(n.classList.contains("cur")!==c)n.classList.toggle("cur",c);if(c){if(n.getAttribute("aria-current")!=="step")n.setAttribute("aria-current","step");}else if(n.hasAttribute("aria-current"))n.removeAttribute("aria-current");});}
var q=0;function run(){q=0;tables();nodes();}
run();
new MutationObserver(function(){if(!q)q=requestAnimationFrame(run);}).observe(main,{subtree:true,childList:true,attributes:true,attributeFilter:["class"]});
})();</script>
"""


# Eski andozadagi M0 lar: faqat ikonka (jadval, tab va xarita qoidalari qoʻllanmaydi; 2026-11-28, asoschi)
M0_ICON = ("musofir-lab-m0", "tadbirkor-talaba-m0")
CSS_M0 = """<style id="kui2-ic">svg.ki{width:1.05em;height:1.05em;vertical-align:-.16em;flex-shrink:0}.ok svg.ki{width:.9em;height:.9em;vertical-align:-.1em}</style>"""


def apply_m0_icons(name, html):
    if name not in M0_ICON or 'id="kui2-ic"' in html:
        return html
    html = _icons_markup(html)
    return html.replace("</head>", CSS_M0 + "</head>", 1)


def apply(name, html):
    if not enabled(name) or "data-ui2" in html:
        return html
    html = re.sub(r"<main\b", "<main data-ui2", html, count=1)
    html = _icons_markup(html)
    html = html.replace("</head>", CSS + "</head>", 1)
    i = html.rfind("</body>")
    return html[:i] + JS + html[i:]
