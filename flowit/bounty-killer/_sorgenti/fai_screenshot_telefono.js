// Screenshot del telefono per la presentazione (1179x2394). Serve il Flowit su http://localhost:8771 (python3 -m http.server 8771 dentro flowit/), crea ./shots e lancia: node fai_screenshot_telefono.js
const {chromium}=require('playwright');
const B='http://localhost:8771/';
(async()=>{const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:393,height:798},deviceScaleFactor:3,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'});
const errs=[];
const nuova=async()=>{const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));await p.goto(B+'index.html');await p.waitForTimeout(4500);
 const s=p.locator('button:visible:has-text("Sì, lo so usare")');if(await s.count())await s.first().click();await p.waitForTimeout(1200);
 const c=p.locator('[data-flw="yes"]');if(await c.count())await c.first().click().catch(()=>{});await p.waitForTimeout(1000);
 await p.evaluate(()=>{const f=document.getElementById('feed');f.scrollTo({top:f.clientHeight,behavior:'instant'})});await p.waitForTimeout(2200);return p;};
const ev=(p,f,a)=>p.evaluate(f,a);
let p=await nuova();await p.screenshot({path:'shots/video.png'});
await ev(p,()=>document.querySelector('#langBtn').click());await p.waitForTimeout(900);await p.screenshot({path:'shots/lingue.png'});await p.close();
p=await nuova();await ev(p,()=>document.querySelector('.fm-toggle').click());await p.waitForTimeout(1200);await p.screenshot({path:'shots/servizi.png'});await p.close();
p=await nuova();await ev(p,()=>document.querySelector('.reel.on [data-info]').click());await p.waitForTimeout(1500);await p.screenshot({path:'shots/scheda.png'});await p.close();
p=await nuova();await ev(p,()=>{const f=document.getElementById('feed');f.scrollTo({top:0,behavior:'instant'})});await p.waitForTimeout(1800);   /* l'ordine si fa col Bounty Burger, il primo del feed */
await ev(p,()=>document.querySelector('.reel.on [data-add]').click());await p.waitForTimeout(1500);
const ck=async s=>{await ev(p,s=>{const e=[...document.querySelectorAll(s)].filter(x=>x.offsetParent);e[0].click()},s);await p.waitForTimeout(1100);};
await ck('#fwoYes');await p.fill('#fwoTav','12');await ev(p,()=>document.activeElement.blur());await p.waitForTimeout(700);
await p.screenshot({path:'shots/prenotazione.png'});await p.close();   /* il passo del numero del tavolo (ristorazione) */
console.log(errs.join('\n')||'ok');await b.close();})();
