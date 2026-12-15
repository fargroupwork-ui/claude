/* flowit-pixel.js — il pixel del Flowit · v1 · 07/09/2026
   Una riga nella vetrina, subito prima di </body>:
       <script src="flowit-pixel.js"></script>
   (la copia di prova della demo 11 lo prende da ../_GESTIONALE-DEFINITIVO/)

   Fa due cose, tutte e due SOLO dopo il «Va bene» del visitatore (il banner
   della vetrina mette window.__flwConsent e manda l'evento 'flw-consent'):
   1. manda al gestionale quello che succede (analytics.php): l'arrivo, i video
      visti, le schede aperte, le aggiunte, le rimozioni, i salvati, il tempo
      passato su una scheda. Si aggancia alla flowHit() che la vetrina ha già,
      senza toglierla: la sua continua a fare quello che faceva.
   2. accende i pixel pubblicitari che il titolare ha scritto nel gestionale
      (state.php → data.pixels: meta · tiktok · google). Niente id, niente script.
      Alla richiesta inviata (fwLiveOrder) segna la conversione su ognuno.
   Col doppio clic (file://) non fa NIENTE: la demo resta com'è. */
(function () {
  if (location.protocol === 'file:') return;
  var BASE = (typeof window.FLOWIT_PIXEL_BASE === 'string') ? window.FLOWIT_PIXEL_BASE : '';
  /* 10/09: window.FLOWIT_CLIENTE = '<cliente>' → ?c=<cliente> (piu' clienti nella stessa cartella,
     come le quattro copie dell'Osteria). Senza, non cambia niente. */
  var CLI = (typeof window.FLOWIT_CLIENTE === 'string') ? window.FLOWIT_CLIENTE.replace(/[^A-Za-z0-9_-]/g, '') : '';
  var QC = CLI ? '?c=' + CLI : '';
  var AN = BASE + 'analytics.php' + QC, ST = BASE + 'state.php' + QC;

  function ricorda(store, key) {
    try {
      var v = store.getItem(key);
      if (!v) {
        v = (self.crypto && crypto.randomUUID) ? crypto.randomUUID() : (Date.now().toString(36) + Math.random().toString(36).slice(2));
        store.setItem(key, v);
      }
      return v;
    } catch (e) { return ''; }
  }
  function consenso() {
    if (typeof window.__flwConsent === 'boolean') return window.__flwConsent;
    try { return localStorage.getItem('flowit_consent') === 'yes'; } catch (e) { return false; }
  }
  var SID = ricorda(sessionStorage, 'flowit_sid');
  function VID() { return consenso() ? ricorda(localStorage, 'flowit_vid') : ''; }

  /* ── 1. gli eventi, a pacchetti ── */
  var coda = [], timer = null, visti = {}, arrivato = false;
  function manda(keep) {
    if (!coda.length) return;
    var b = coda; coda = [];
    try {
      fetch(AN, { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ev: b, s: SID, v: VID() }), keepalive: !!keep }).catch(function () {});
    } catch (e) {}
  }
  function segna(t, id, x) {
    if (!consenso()) return;
    if (t === 'session') { if (arrivato) return; arrivato = true; }
    if (t === 'view') { if (!id || visti[id]) return; visti[id] = 1; }
    var ev = { t: t, id: id || '' };
    if (x && typeof x === 'object') ev.x = x;
    coda.push(ev);
    if (coda.length >= 20) { manda(false); return; }
    if (!timer) timer = setTimeout(function () { timer = null; manda(false); }, 4000);
  }
  var suaHit = window.flowHit;
  window.flowHit = function (t, id, x) {
    try { segna(t, id, x); } catch (e) {}
    if (typeof suaHit === 'function') { try { return suaHit.apply(this, arguments); } catch (e) {} }
  };
  window.addEventListener('flw-consent', function (e) {
    if (e && e.detail && e.detail.consent === 'yes') { segna('session'); accendi(); }
  });
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') manda(true); });
  window.addEventListener('pagehide', function () { manda(true); });

  /* ── 2. i pixel pubblicitari ── */
  var accesi = null;
  function accendi() {
    if (accesi || !consenso()) return;
    accesi = {};
    fetch(ST, { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (o) {
      var p = o && o.data && o.data.pixels;
      if (!p) return;
      if (p.meta)   { meta(p.meta);     accesi.meta = 1; }
      if (p.tiktok) { tiktok(p.tiktok); accesi.tiktok = 1; }
      if (p.google) { google(p.google); accesi.google = 1; }
    }).catch(function () {});
  }
  function meta(id) {
    !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; t.setAttribute('data-flowit-pixel', 'meta'); s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init', id); window.fbq('track', 'PageView');
  }
  function tiktok(id) {
    !function (w, d, t) { w.TiktokAnalyticsObject = t; var ttq = w[t] = w[t] || []; ttq.methods = ['page', 'track', 'identify', 'instances', 'debug', 'on', 'off', 'once', 'ready', 'alias', 'group', 'enableCookie', 'disableCookie']; ttq.setAndDefer = function (t, e) { t[e] = function () { t.push([e].concat(Array.prototype.slice.call(arguments, 0))); }; }; for (var i = 0; i < ttq.methods.length; i++) ttq.setAndDefer(ttq, ttq.methods[i]); ttq.instance = function (t) { for (var e = ttq._i[t] || [], n = 0; n < ttq.methods.length; n++) ttq.setAndDefer(e, ttq.methods[n]); return e; }; ttq.load = function (e, n) { var i = 'https://analytics.tiktok.com/i18n/pixel/events.js'; ttq._i = ttq._i || {}; ttq._i[e] = []; ttq._i[e]._u = i; ttq._t = ttq._t || {}; ttq._t[e] = +new Date; ttq._o = ttq._o || {}; ttq._o[e] = n || {}; var o = d.createElement('script'); o.type = 'text/javascript'; o.async = !0; o.src = i + '?sdkid=' + e + '&lib=' + t; o.setAttribute('data-flowit-pixel', 'tiktok'); var a = d.getElementsByTagName('script')[0]; a.parentNode.insertBefore(o, a); }; }(window, document, 'ttq');
    window.ttq.load(id); window.ttq.page();
  }
  function google(id) {
    var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id); s.setAttribute('data-flowit-pixel', 'google');
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date()); window.gtag('config', id);
  }
  /* 3. la prenotazione COMPLETA. La vetrina manda a orders.php solo le voci e
     «nome cognome - telefono»; giorno, ora, email e nota li tiene in window.__req e
     nel modulo. Qui, quando parte quella chiamata, si aggiungono: così l'Agenda del
     gestionale ha tutto. (In consegna, la vetrina può mandarli direttamente: questo
     resta come rete.) */
  var fetch0 = window.fetch;
  window.fetch = function (u, o) {
    try {
      var url = (typeof u === 'string') ? u : (u && u.url) || '';
      if (/orders\.php(\?|$)/.test(url) && o && String(o.method || '').toUpperCase() === 'POST' && typeof o.body === 'string') {
        var b = JSON.parse(o.body);
        if (b && b.items && !b.read && !b.reset) {
          var r = (typeof window.__req === 'object' && window.__req) ? window.__req : {};
          if (r.dayKey) b.quando = { giorno: String(r.dayKey), ora: String(r.time || '') };
          if (r.who) b.table = String(r.who);
          if (r.tel) b.contact = String(r.tel);
          if (r.note) b.nota = String(r.note);
          var m = document.querySelector('#bkMail');
          if (m && m.value && m.value.indexOf('@') > 0) b.email = m.value.trim();
          /* 16/09 (beauty) — quanto vale questo contatto, in euro. Lo legge il
             pixel qui sotto. Si calcola QUI perche' qui il carrello c'e' gia'
             tutto, riga per riga; e resta un numero, non un dato personale. */
          try {
            var val = 0;
            for (var ri = 0; ri < b.items.length; ri++)
              val += (+b.items[ri].price || 0) * (+b.items[ri].qty || 1);
            window.__flwValore = Math.round(val * 100) / 100;
          } catch (e2) { window.__flwValore = 0; }
          o = Object.assign({}, o, { body: JSON.stringify(b) });
        }
      }
    } catch (e) {}
    return fetch0.call(this, u, o);
  };

  /* la conversione: quando parte la richiesta (fwLiveOrder è la funzione della vetrina) */
  var suoOrdine = window.fwLiveOrder;
  window.fwLiveOrder = function () {
    var r;
    window.__flwValore = 0;      /* lo riempie il wrapper di fetch qui sopra, fra un attimo */
    if (typeof suoOrdine === 'function') { try { r = suoOrdine.apply(this, arguments); } catch (e) {} }
    try {
      /* 16/09 (beauty) — l'evento e' un CONTATTO, col suo valore in euro. Mai un
         acquisto: in un centro estetico (e da un barbiere, e al ristorante) si
         paga in negozio, e segnare un Purchase qui vorrebbe dire contare soldi
         che non sono ancora entrati.
         Il valore lo ha appena calcolato il wrapper di fetch: fwLiveOrder chiama
         fetch dentro di se', e succede prima di questa riga. Se manca — rete
         spenta, carrello vuoto — l'evento parte NUDO, come prima del 16/09. */
      var v = +window.__flwValore || 0;
      var dati = v > 0 ? { value: v, currency: 'EUR' } : undefined;
      if (accesi && accesi.meta && window.fbq) window.fbq('track', 'Lead', dati);
      if (accesi && accesi.tiktok && window.ttq) window.ttq.track('SubmitForm', dati);
      if (accesi && accesi.google && window.gtag) window.gtag('event', 'generate_lead', dati || {});
    } catch (e) {}
    return r;
  };

  if (consenso()) { segna('session'); accendi(); }
  window.flowitPixel = { versione: 1, manda: function () { manda(false); }, accesi: function () { return accesi || {}; } };
})();
