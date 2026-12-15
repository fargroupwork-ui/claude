/* fw-demo-server.js — il server della demo, dentro la pagina.
   Il Flowit vero parla con state.php, orders.php, liberi.php, carica.php, analytics.php,
   report.php e azzera.php su Hostinger. Nella demo pubblicata come pagina Claude quei file
   non ci sono: qui si risponde al loro posto, con le stesse forme, e si salva nel database
   condiviso della pagina (window.claude db), così una prenotazione fatta dal telefono
   compare nel gestionale aperto sul computer. Senza database si salva in questo browser.
   Il motore (index.html, gestionale.html) non si tocca: questo file si carica prima. */
(function () {
  'use strict';
  var PIN = '1234';                       /* il PIN del gestionale nella demo */
  var CLIENTE = 'bountykiller-pro';
  var POSTAZIONI = 12;                    /* tavoli: quante prenotazioni nella stessa ora (il gestionale arriva a 12) */
  var LSK = 'fwdemo-' + CLIENTE + '-';
  var mem = { stato: null, v: 0, ordini: {}, eventi: [] };
  var db = null, pronto = null;

  function leggiLocale() {
    try { var x = JSON.parse(localStorage.getItem(LSK + 'all') || 'null'); if (x) { mem.stato = x.stato || null; mem.v = x.v || 0; mem.ordini = x.ordini || {}; mem.eventi = x.eventi || []; } } catch (e) {}
  }
  function scriviLocale() {
    try { localStorage.setItem(LSK + 'all', JSON.stringify({ stato: mem.stato, v: mem.v, ordini: mem.ordini, eventi: mem.eventi.slice(-400) })); } catch (e) {}
  }
  leggiLocale();

  function avvia() {
    if (pronto) return pronto;
    pronto = new Promise(function (fatto) {
      var finito = false; function ok() { if (!finito) { finito = true; fatto(); } }
      setTimeout(ok, 4000);
      try {
        if (!window.claude || typeof window.claude.use !== 'function') return ok();
        window.claude.use('db').then(function (d) {
          if (!d) return ok();
          db = d; var visti = 0;
          function uno() { visti++; if (visti >= 2) ok(); }
          db.doc('flowit/stato').onSnapshot(function (s) {
            var x = s.exists ? s.data() : null;
            if (x) { mem.stato = x.data ? JSON.parse(x.data) : null; mem.v = x.v || 0; }
            if (!s.metadata || !s.metadata.fromCache) uno();
          }, function () { uno(); });
          db.collection('ordini').onSnapshot(function (s) {
            var o = {}; s.docs.forEach(function (d) { o[d.id] = d.data(); }); mem.ordini = o; scriviLocale();
            if (!s.metadata || !s.metadata.fromCache) uno();
          }, function () { uno(); });
        }, function () { ok(); });
      } catch (e) { ok(); }
    });
    return pronto;
  }
  avvia();

  function salvaStato() {
    scriviLocale();
    if (db) { try { db.doc('flowit/stato').set({ data: JSON.stringify(mem.stato || {}), v: mem.v }); } catch (e) {} }
  }
  function salvaOrdine(o) {
    mem.ordini[String(o.id)] = o; scriviLocale();
    if (db) { try { db.doc('ordini/' + o.id).set(JSON.parse(JSON.stringify(o))); } catch (e) {} }
  }
  function togliOrdine(id) {
    delete mem.ordini[String(id)]; scriviLocale();
    if (db) { try { db.doc('ordini/' + id).delete(); } catch (e) {} }
  }
  function elenco() {
    return Object.keys(mem.ordini).map(function (k) { return mem.ordini[k]; }).sort(function (a, b) { return (a.ts || 0) - (b.ts || 0); });
  }

  function risposta(obj, status) {
    return new Response(obj === undefined ? '' : JSON.stringify(obj), { status: status || 200, headers: { 'Content-Type': 'application/json' } });
  }
  function min(s) { var x = String(s || '').split(':'); return (+x[0] || 0) * 60 + (+x[1] || 0); }
  function hhmm(m) { return Math.floor(m / 60) + ':' + String(m % 60).padStart(2, '0'); }
  function sovrapposti(q, escludi) {
    if (!q || !q.giorno || !q.ora) return 0;
    var a = min(q.ora), z = a + Math.max(5, +q.min || 30), n = 0;
    elenco().forEach(function (o) {
      if (o.id === escludi || !o.quando || o.quando.giorno !== q.giorno) return;
      if (String(o.stato || '').toLowerCase() === 'annullato') return;
      var s = min(o.quando.ora), e = s + Math.max(5, +o.quando.min || 30);
      if (s < z && e > a) n += (o.origine === 'blocco') ? POSTAZIONI : 1;
    });
    return n;
  }
  function vicini(q) {
    var out = [], base = min(q.ora);
    [-60, -30, 30, 60, 90].forEach(function (d) {
      var t = base + d; if (t < 0 || out.length >= 2) return;
      var q2 = { giorno: q.giorno, ora: hhmm(t), min: q.min };
      if (sovrapposti(q2) < POSTAZIONI) out.push(hhmm(t));
    });
    return out;
  }
  function nuovoId() { return Date.now() * 10 + Math.floor(Math.random() * 10); }

  function analitiche() {
    var ora = Math.floor(Date.now() / 1000), oggi0 = new Date(); oggi0.setHours(0, 0, 0, 0);
    var t0 = oggi0.getTime() / 1000, m0 = new Date(oggi0.getFullYear(), oggi0.getMonth(), 1).getTime() / 1000;
    function finestra(da, a) {
      var ses = {}, ev = 0, r = 0, inc = 0;
      mem.eventi.forEach(function (e) { if (e.ts >= da && e.ts < a) { ses[e.s] = 1; ev += e.n || 1; } });
      elenco().forEach(function (o) { if (o.origine === 'blocco' || o.origine === 'mano') return; if ((o.ts || 0) >= da && (o.ts || 0) < a) { r++; inc += +o.total || 0; } });
      return { s: Object.keys(ses).length, r: r, i: Math.round(inc * 100) / 100, a: ev };
    }
    var W = [], i;
    for (i = 0; i < 4; i++) W.push(finestra(ora - (i + 1) * 7 * 86400, ora - i * 7 * 86400));
    /* persone per ora (24) e per giorno della settimana (lun..dom), ultimi 28 giorni */
    var ore = [], giorni = [0, 0, 0, 0, 0, 0, 0], visti = {};
    for (i = 0; i < 24; i++) ore.push(0);
    mem.eventi.forEach(function (e) { if (e.ts < ora - 28 * 86400) return; var k = e.s + '|' + Math.floor(e.ts / 3600); if (visti[k]) return; visti[k] = 1;
      var d = new Date(e.ts * 1000); ore[d.getHours()]++; giorni[(d.getDay() + 6) % 7]++; });
    var voci = {}, recenti = [];
    elenco().forEach(function (o) { if (o.origine === 'blocco' || o.origine === 'mano') return;
      (o.items || []).forEach(function (it) { var v = voci[it.id] || (voci[it.id] = { a: 0, r: 0 }); v.a += it.qty || 1; v.r += it.qty || 1; });
      recenti.push({ t: 'ordine', ts: o.ts, voci: (o.items || []).map(function (it) { return { id: it.id, q: it.qty || 1, n: it.name }; }), quando: o.quando, nome: o.table }); });
    recenti.sort(function (a, b) { return b.ts - a.ts; });
    var tot = { incasso: 0, ordini: 0 };
    elenco().forEach(function (o) { if (o.origine === 'blocco' || o.origine === 'mano') return; tot.ordini++; tot.incasso += +o.total || 0; });
    var attivi = {}; mem.eventi.forEach(function (e) { if (e.ts > ora - 300) attivi[e.s] = 1; });
    return { ora: ora, attivi: Object.keys(attivi).length, oggi: finestra(t0, ora + 1), mese: finestra(m0, ora + 1),
      finestre: W, totali: tot, voci: voci, voci7: voci, ore: ore, giorni: giorni, recenti: recenti.slice(0, 30) };
  }

  function corpo(init) {
    if (!init || init.body == null) return Promise.resolve({});
    var b = init.body;
    if (typeof FormData !== 'undefined' && b instanceof FormData) { var o = {}; b.forEach(function (v, k) { o[k] = v; }); return Promise.resolve(o); }
    try { return Promise.resolve(JSON.parse(String(b))); } catch (e) { return Promise.resolve({}); }
  }

  function rispondi(nome, url, init) {
    var metodo = String((init && init.method) || 'GET').toUpperCase();
    return avvia().then(function () { return corpo(init); }).then(function (b) {
      var pinOk = String(b.secret || '') === PIN;

      if (nome === 'state') {
        if (metodo === 'GET') return risposta({ v: mem.v, data: mem.stato || {} });
        if (b.verify) return pinOk ? risposta({ ok: true }) : risposta({ ok: false }, 403);
        if (!pinOk) return risposta({ ok: false }, 403);
        var s = {}; Object.keys(b).forEach(function (k) { if (k !== 'secret') s[k] = b[k]; });
        mem.stato = s; mem.v = (mem.v || 0) + 1; salvaStato();
        return risposta({ ok: true, v: mem.v });
      }

      if (nome === 'orders') {
        var tit = b.read || b.fatto || b.mano || b.blocco || b.annulla || b.sposta || b.nota;
        if (tit && !pinOk) return risposta({ ok: false }, 403);
        if (b.read) return risposta(elenco());
        if (b.fatto) { var f = mem.ordini[String(b.fatto.id)]; if (!f) return risposta({ ok: false }, 404); f.fatto = +b.fatto.stato ? 1 : 0; salvaOrdine(f); return risposta({ ok: true }); }
        if (b.annulla) { var a = mem.ordini[String(b.annulla.id)]; if (!a) return risposta({ ok: false }, 404); a.stato = String(b.annulla.stato || 'annullato'); salvaOrdine(a); return risposta({ ok: true }); }
        if (b.sposta) {
          var sp = mem.ordini[String(b.sposta.id)]; if (!sp) return risposta({ ok: false }, 404);
          var q = { giorno: b.sposta.giorno, ora: b.sposta.ora, min: b.sposta.min || (sp.quando && sp.quando.min) || 60 };
          if (sovrapposti(q, sp.id) >= POSTAZIONI) return risposta({ ok: false, err: 'occupato', vicini: vicini(q) }, 409);
          sp.quando = q; if (b.sposta.risorsa != null) sp.risorsa = String(b.sposta.risorsa); salvaOrdine(sp); return risposta({ ok: true });
        }
        if (b.nota) { var n = mem.ordini[String(b.nota.id)]; if (!n) return risposta({ ok: false }, 404); n.note_titolare = String(b.nota.testo || ''); salvaOrdine(n); return risposta({ ok: true }); }
        if (b.mano || b.blocco) {
          var m = b.mano || b.blocco, bl = !!b.blocco;
          if (!bl && sovrapposti(m.quando) >= POSTAZIONI) return risposta({ ok: false, err: 'occupato', vicini: vicini(m.quando) }, 409);
          var om = { id: nuovoId(), ts: Math.floor(Date.now() / 1000), table: String(bl ? (m.titolo || 'Chiuso') : (m.table || '')),
            contact: String(m.contact || ''), items: m.items || [], total: 0, quando: m.quando || null, risorsa: String(m.risorsa || ''),
            stato: 'ok', origine: bl ? 'blocco' : 'mano', note_titolare: String(m.note_titolare || '') };
          (om.items || []).forEach(function (it) { om.total += (+it.price || 0) * (+it.qty || 1); });
          salvaOrdine(om); return risposta({ ok: true, id: om.id });
        }
        /* la richiesta dal Flowit */
        if (b.quando && sovrapposti(b.quando) >= POSTAZIONI) return risposta({ ok: false, err: 'occupato', vicini: vicini(b.quando), quando: b.quando }, 409);
        var tot = 0; (b.items || []).forEach(function (it) { tot += (+it.price || 0) * (+it.qty || 1); });
        var o = { id: nuovoId(), ts: Math.floor(Date.now() / 1000), table: String(b.table || ''), contact: String(b.contact || ''),
          items: b.items || [], total: Math.round(tot * 100) / 100, quando: b.quando || null, risorsa: String(b.risorsa || ''),
          stato: String(b.stato || 'ok'), origine: String(b.origine || 'flowit') };
        salvaOrdine(o); return risposta({ ok: true, id: o.id });
      }

      if (nome === 'liberi') {
        var presi = [];
        elenco().forEach(function (o) {
          if (!o.quando || String(o.stato || '').toLowerCase() === 'annullato') return;
          var k = o.origine === 'blocco' ? POSTAZIONI : 1;
          for (var i = 0; i < k; i++) presi.push({ g: o.quando.giorno, o: o.quando.ora, m: o.quando.min || 30, r: '' });
        });
        return risposta({ presi: presi });
      }

      if (nome === 'carica') {
        if (!pinOk) return risposta({ ok: false }, 403);
        if (b.tipo === 'chi') return risposta({ ok: true, chi: 'titolare', piano: 'pro', canone: 'analitiche', foto: false, video: false, maxFoto: 0, maxVideo: 0 });
        return risposta({ ok: false, err: 'Nella demo le foto e i video non si caricano: li carichiamo noi alla consegna.' });
      }

      if (nome === 'analytics') {
        if (b.read) return pinOk ? risposta(analitiche()) : risposta({ ok: false }, 403);
        var evs = Array.isArray(b.ev) ? b.ev : [];
        mem.eventi.push({ ts: Math.floor(Date.now() / 1000), s: String(b.s || ''), n: evs.length || 1 });
        if (mem.eventi.length > 400) mem.eventi = mem.eventi.slice(-400);
        scriviLocale();
        return risposta({ ok: true });
      }

      if (nome === 'azzera') {
        if (!pinOk) return risposta({ ok: false }, 403);
        Object.keys(mem.ordini).forEach(togliOrdine); mem.eventi = []; scriviLocale();
        return risposta({ ok: true });
      }

      if (nome === 'report') return risposta({ ok: false }, 503);
      return risposta({ ok: false }, 404);
    });
  }

  var RE = /(?:^|\/)(state|orders|liberi|carica|analytics|report|azzera)\.php(?:\?|$)/;
  var fetchVero = window.fetch ? window.fetch.bind(window) : null;
  window.fetch = function (input, init) {
    var url = (typeof input === 'string') ? input : (input && input.url) || '';
    var m = RE.exec(url);
    if (m) return rispondi(m[1], url, init);
    return fetchVero ? fetchVero(input, init) : Promise.reject(new Error('fetch'));
  };
  /* eventi.php (gli aggiornamenti in diretta) non c'è: il motore passa da solo al controllo ogni 15 secondi */
  var ESvero = window.EventSource;
  if (ESvero) {
    window.EventSource = function (url, cfg) {
      if (/eventi\.php/.test(String(url))) throw new Error('demo: niente eventi.php');
      return new ESvero(url, cfg);
    };
    window.EventSource.prototype = ESvero.prototype;
  }
  window.FW_DEMO_PIN = PIN;

  /* SOLO DEMO: dentro l'artifact vetrina e gestionale sono due pagine dello stesso link.
     In fondo al menu della vetrina c'è il passaggio al gestionale; «Apri il tuo Flowit»
     nel gestionale torna alla vetrina nella stessa scheda. Su Hostinger non c'è. */
  document.addEventListener('DOMContentLoaded', function () {
    var foot = document.querySelector('#navPanel .mfoot');
    if (foot && !document.getElementById('fwDemoGest')) {
      var a = document.createElement('a');
      a.id = 'fwDemoGest'; a.href = 'gestionale.html';
      a.textContent = 'Gestionale del pub · demo, PIN ' + PIN;
      a.style.cssText = 'display:block;margin:10px auto 0;font-size:12px;opacity:.55;color:inherit;text-decoration:underline;text-align:center';
      foot.appendChild(a);
    }
    var torna = document.getElementById('apriFlowit');
    if (torna) { torna.removeAttribute('target'); setTimeout(function () { torna.href = 'index.html'; }, 0); }
  });
})();
