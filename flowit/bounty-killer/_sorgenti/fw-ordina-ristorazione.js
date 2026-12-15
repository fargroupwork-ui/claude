try{(function(){
  /* FW-ORDINA-RISTORAZIONE (Bounty Killer, 15/12/2026) — il bivio torna quello della
     ristorazione: «Ordina al tavolo» apre il passo del NUMERO DEL TAVOLO (.fwo-t2w, #fwoSend,
     #fwoBack: le classi di FW-ORDINA2 che il motore ha ancora), l'ordine va in orders.php
     senza giorno né ora e nella conferma il numero grosso è il tavolo (#dfTav .dt-n).
     «Prenota un tavolo» apre il wizard .bk, anche senza piatti in lista. */
  var foot=document.getElementById('ofoot');if(!foot)return;
  var tot=foot.querySelector('.tot');if(!tot)return;
  var panel=foot.parentElement;
  var ask=document.createElement('div');ask.className='fwo-ask';
  ask.innerHTML='<div class="fwo-q" data-i18n="bkAsk">'+t('bkAsk')+'</div><div class="fwo-row"><button type="button" class="fwo-btn fwo-yes" id="fwoYes" data-i18n="bkYes">'+t('bkYes')+'</button><button type="button" class="fwo-btn" id="fwoNo" data-i18n="bkNo">'+t('bkNo')+'</button></div>';
  tot.after(ask);
  var tw=document.createElement('div');tw.className='fwo-t2w';
  tw.innerHTML='<div class="fw-wnav"><button type="button" class="wback fwo-back" id="fwoBack" data-i18n="wizBack">'+t('wizBack')+'</button></div>'
   +'<div class="fwo-q" data-i18n="table">'+t('table')+'</div>'
   +'<div class="bk-form"><input id="fwoTav" class="bk-full" type="text" inputmode="numeric" maxlength="6" autocomplete="off" data-i18nph="tablePh" placeholder="'+t('tablePh')+'"></div>'
   +'<button type="button" class="bk-cta fwo-send" id="fwoSend"><span data-i18n="tavSend">'+t('tavSend')+'</span> <b id="fwoTot"></b></button>';
  ask.after(tw);
  function vestiti(on){
    if(!panel)return;
    [].slice.call(panel.children).forEach(function(c){
      if(c===foot||/pclose|close|phead/.test((c.className||'')+c.id))return;
      c.classList.toggle('fw-hidden-wiz',on);
    });
    panel.classList.toggle('fw-panel-full',on);
  }
  var toA=function(){foot.classList.remove('fwo-t2','fwo-tav');vestiti(false);};
  window.fwTornaAlBivio=toA;
  var yes=document.getElementById('fwoYes');
  var gate=function(){var on=false;try{on=Object.keys(order).length>0}catch(_e){}yes.classList.toggle('dis',!on);foot.classList.toggle('fwo-vuoto',!on);if(!on&&foot.classList.contains('fwo-tav'))toA();};
  yes.addEventListener('click',function(){
    foot.classList.add('fwo-tav');
    var x=document.getElementById('fwoTot');if(x)x.textContent=total()?'· '+CUR+(+total()).toFixed(2).replace('.',','):'';
    setTimeout(function(){var i=document.getElementById('fwoTav');if(i)i.focus();},60);
  });
  document.getElementById('fwoBack').addEventListener('click',toA);
  document.getElementById('fwoNo').addEventListener('click',function(){
    foot.classList.add('fwo-t2');vestiti(true);
    try{renderBooking();}catch(_e){}
    try{var p=foot.closest('.panel')||foot;p.scrollTop=0;foot.scrollTop=0;}catch(_e){}
  });
  var inv=false;
  document.getElementById('fwoSend').addEventListener('click',function(){
    if(inv)return;
    var ids=Object.keys(order);if(!ids.length){toast(t('emptyOrder'));return;}
    var i=document.getElementById('fwoTav'),n=(i&&i.value||'').trim();
    if(!n){if(i)i.focus();toast(t('tableReq'));return;}
    var righe=ids.map(function(k){var d=voceDi(k)||{};var q=Math.max(1,+order[k]||1);var ex=(+orderExtra[k])||0;
      return {id:dishOf(k),name:String(dname(d)||d.name||dishOf(k)),qty:q,price:Math.round((((+d.price)||0)+ex)*100)/100,
              dur:Math.max(5,Math.min(480,(+d.dur)||30)),scelta:String(orderVar[k]||''),nota:String(notes[k]||'').trim()};});
    var tt=Math.round(righe.reduce(function(a,r){return a+r.price*r.qty;},0)*100)/100;
    try{flowHit('prenota',righe[0]&&righe[0].id,{tavolo:n});}catch(_e){}
    var fine=function(esito){inv=false;
      $('#dfTav').innerHTML='<span class="dt-l">'+t('tavLbl')+'</span><span class="dt-n">'+String(n).replace(/[<>&"]/g,'')+'</span>';
      $('#dfTitle').textContent=t('tavDoneTitle');$('#dfMore').textContent=t('doneMore');
      $('#dfSub').textContent=(esito&&esito.ok===false)?t('tavFail'):t('tavDoneSub');
      $('#dfRecap').innerHTML=righe.map(function(r){return '<div class="r"><span>'+(r.qty>1?r.qty+'× ':'')+r.name+(r.scelta?' · '+r.scelta:'')+(r.nota?' · '+r.nota:'')+'</span><b>'+fwPz(r.price*r.qty,ALL[r.id])+'</b></div>';}).join('');
      $('#dfTot').textContent=fwPz(tt,null);
      $('#doneFull').classList.remove('df-solotav');var cal=document.getElementById('dfCal');if(cal)cal.style.display='none';
      document.body.classList.add('ordered');if(i)i.value='';
      setTimeout(function(){Object.keys(order).forEach(function(k){delete order[k];delete notes[k];});Object.keys(orderVar).forEach(function(k){delete orderVar[k];});Object.keys(orderExtra).forEach(function(k){delete orderExtra[k];});saveLS();sync();renderOrder();},500);};
    var p=null;try{p=fwLiveOrder('Tavolo '+n,'',null,'',righe,'ok');}catch(_e){}
    if(!p||typeof p.then!=='function'){fine(null);return;}
    inv=true;p.then(fine).catch(function(){fine({ok:false});});
  });
  var badge=document.getElementById('tOrd');
  if(badge&&window.MutationObserver)new MutationObserver(gate).observe(badge,{childList:true,characterData:true,subtree:true});
  if(window.MutationObserver)new MutationObserver(function(){if(!document.body.classList.contains('ord')||document.body.classList.contains('ordered'))toA();}).observe(document.body,{attributes:true,attributeFilter:['class']});
  gate();
})()}catch(e){}
