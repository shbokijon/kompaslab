const {chromium}=require(process.env.PW||'playwright');const fs=require('fs');
// Tungi rejim kontrast tekshiruvi (2026-12-04). Server 8814 da: PW=$(npm root -g)/playwright node tools/site/dark_contrast.cjs [sahifa.html ...]
// Sahifa berilmasa sitemap.xml + kirish sahifalari. Matn va uning amaldagi foni orasidagi kontrast 4.5 dan past boʻlsa chiqaradi.
// Eslatma: joriy bekat raqami (kl-st-n, kompas strelkasi ostida) ataylab shaffof.
const path=require('path');const ROOT=path.resolve(__dirname,'../..');
let pages=process.argv.slice(2);
if(!pages.length){pages=(fs.readFileSync(path.join(ROOT,'sitemap.xml'),'utf8').match(/<loc>[^<]*/g)||[]).map(x=>x.replace(/.*kompaslab\.uz\/?/,'')).map(x=>x?(x.endsWith('.html')?x:x+'.html'):'index.html');pages.push('login.html','register.html','reset-password.html','tolov.html')}
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1440,height:900},colorScheme:'dark'});
await ctx.route(/supabase|jsdelivr|googleapis|gstatic|ytimg|youtube|open-meteo/,r=>r.abort());
await ctx.addInitScript(()=>localStorage.setItem('kompas_theme','dark'));
const agg={};
for(const p of pages){const pg=await ctx.newPage();try{await pg.goto('http://localhost:8814/'+p,{waitUntil:'load',timeout:15000});await pg.waitForTimeout(300);
const r=await pg.evaluate(()=>{if(document.documentElement.getAttribute('data-theme')!=='dark')return null;
function rgba(s){const m=s.match(/[\d.]+/g);if(!m)return null;return m.map(Number).concat(m.length<4?[1]:[])}
function L(c){const f=v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])}
function bgOf(e){let layers=[];while(e){const cs=getComputedStyle(e);if(cs.backgroundImage!=='none'&&!cs.backgroundImage.includes('gradient'))return null;const c=rgba(cs.backgroundColor);if(c&&c[3]>0){layers.push(c);if(c[3]>=.95)break}e=e.parentElement}
let base=[15,21,18];for(let i=layers.length-1;i>=0;i--){const c=layers[i];base=base.map((v,k)=>v*(1-c[3])+c[k]*c[3])}return base}
const out=[];const seen=new Set();
for(const el of document.querySelectorAll('body *')){if(!el.childNodes.length)continue;let txt='';for(const n of el.childNodes)if(n.nodeType===3)txt+=n.textContent;txt=txt.trim();if(txt.length<2)continue;
const cs=getComputedStyle(el);if(cs.visibility==='hidden'||+cs.opacity<.2)continue;const rc=el.getBoundingClientRect();if(!rc.width||!rc.height)continue;if(el.closest('[hidden],details:not([open])>*:not(summary)'))continue;
const fg=rgba(cs.color);const bg=bgOf(el);if(!bg)continue;const f=fg.slice(0,3).map((v,k)=>v*fg[3]+bg[k]*(1-fg[3]));
const l1=L(f),l2=L(bg);const cr=(Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);
if(cr<4.5&&!el.classList.contains('kl-st-n')){const key=el.tagName+'.'+el.className+'|'+txt.slice(0,25);if(seen.has(key))continue;seen.add(key);out.push(cr.toFixed(2)+' '+el.tagName.toLowerCase()+'.'+String(el.className).slice(0,40)+' "'+txt.slice(0,40)+'" fg='+f.map(Math.round)+' bg='+bg.map(Math.round))}}
return out});
if(r&&r.length){console.log('== '+p);r.slice(0,12).forEach(x=>console.log('  '+x))}}catch(e){console.log('ERR',p,e.message.slice(0,80))}await pg.close()}
await b.close()})();
