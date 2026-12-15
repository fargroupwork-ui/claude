// Screenshot del gestionale (Agenda › Elenco, 2560x1600) con prenotazioni d'esempio. Stesso server di fai_screenshot_telefono.js; esce in ./shots
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:800},deviceScaleFactor:2});
await ctx.addInitScript(()=>{if(localStorage.getItem('fwdemo-bountykiller-pro-all'))return;
 const d=n=>{const x=new Date();x.setDate(x.getDate()+n);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
 const now=Math.floor(Date.now()/1000),o={};
 const add=(k,ago,g,ora,min,nome,tel,items,tot)=>{const id=now*10+k;o[id]={id,ts:now-ago*3600,table:nome,contact:tel,items,total:tot,quando:{giorno:d(g),ora,min},risorsa:'',stato:'ok',origine:'flowit'}};
 add(1,15,0,'20:00',150,'Squadra di esempio','3200000010',[{id:'il-cervellone',name:'Il Cervellone',qty:1,price:0,dur:150}],0);
 add(2,6,0,'21:00',90,'Cliente di esempio','3200000011',[{id:'bounty-burger',name:'Bounty Burger',qty:2,price:9.9,dur:15},{id:'birre-alla-spina',name:'Birre alla spina',qty:2,price:0,dur:15}],19.8);
 add(3,12,1,'20:30',180,'Festa di esempio','3200000012',[{id:'compleanni-feste',name:'Compleanni e feste',qty:1,price:0,dur:180}],0);
 add(4,3,3,'20:00',120,'Tavolo di esempio','3200000013',[{id:'mangia-e-vinci',name:'Mangia e Vinci',qty:1,price:0,dur:120}],0);
 localStorage.setItem('fwdemo-bountykiller-pro-all',JSON.stringify({stato:null,v:0,ordini:o,eventi:[]}));});
const g=await ctx.newPage();const errs=[];g.on('pageerror',e=>errs.push(e.message));
await g.goto('http://localhost:8771/gestionale.html');await g.waitForTimeout(2500);await g.fill('#pw','1234');await g.keyboard.press('Enter');await g.waitForTimeout(3000);
const tab=async t=>{await g.evaluate(t=>{const e=[...document.querySelectorAll('button,a,[role=tab]')].filter(x=>x.offsetParent&&(' '+x.innerText.trim().replace(/\s+/g,' ')+' ').includes(' '+t+' '));e[0].click()},t);await g.waitForTimeout(2000);};
await tab('Agenda');await tab('Elenco');await g.screenshot({path:'shots/gestionale-elenco.png'});
console.log(errs.join('\n')||'ok');await b.close();})();
