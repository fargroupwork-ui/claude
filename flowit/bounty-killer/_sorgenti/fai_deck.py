# -*- coding: utf-8 -*-
"""Presentazione Bounty Killer: copia del deck di Sound Check Studio (13/12/2026).
Stessa grafica, stesse slide, stessi prezzi: cambiano solo i testi del cliente,
gli screenshot del telefono, il logo e il QR.

uso: python3 _sorgenti/fai_deck.py <cartella deck Sound Check> <cartella screenshot> <uscita>
     la cartella screenshot ha video, lingue, servizi, scheda, prenotazione (1179x2394),
     gestionale-elenco (2560x1600) e qr.png. Li fanno fai_screenshot_telefono.js e
     fai_screenshot_gestionale.js; il QR porta al Flowit (claude.ai/artifact/XwCw6iVnd4VkZP2UBeHg3g).
     Le copie usate sono già in presentazione/assets/telefoni e presentazione/assets/qr.png.
"""
import os, re, shutil, sys

SRC, SHOTS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "media", "img", "logo.png")


def cambia(s, vecchio, nuovo, volte=1):
    n = s.count(vecchio)
    if n != volte:
        raise SystemExit("trovato %d volte (attese %d): %s" % (n, volte, vecchio[:90]))
    return s.replace(vecchio, nuovo)


s = open(os.path.join(SRC, "index.html"), encoding="utf8").read()

TESTI = [
    # testa
    ("<title>Flowit × Sound Check Studio</title>", "<title>Flowit × Bounty Killer Pub</title>"),
    ("Presentazione a slide di Flowit per uno studio di registrazione e sala prove", "Presentazione a slide di Flowit per un pub con cucina e serate"),
    # 1 · copertina
    ('alt="Sound Check Studio"', 'alt="Bounty Killer Pub"'),
    ('<div class="ey">Flowit × Sound Check Studio</div>', '<div class="ey">Flowit × Bounty Killer Pub</div>'),
    ("Una proposta per il vostro studio.", "Una proposta per il vostro pub."),
    # 2 · da dove partiamo
    ("<h2>35 recensioni a 4,8 su Google.<br>Ora serve un posto dove si prenota.</h2>",
     "<h2>Il Bounty si vede già nei reel.<br>Ora serve un posto dove si ordina e si prenota.</h2>"),
    ("Per un turno in sala, la prima lezione o un posto a un evento si scrive un’email o si chiama.",
     "Per un tavolo, una squadra al Cervellone o una festa si scrive su WhatsApp o si chiama."),
    ("Si sceglie la sala, la lezione o l’evento, il giorno e l’ora: la prenotazione arriva a voi.",
     "Al tavolo si ordina dal telefono col numero del tavolo; da casa si prenota il tavolo. Tutto arriva a voi."),
    ("Multitraccia, presa diretta, mixing, mastering: per chi non vi conosce sono parole in una bio.",
     "Burger, burrito e carne alla brace, sul sito, sono un nome, due righe e un prezzo."),
    ("Ogni servizio in un video di pochi secondi: si vede la sala, la regia, la lezione.",
     "Ogni piatto e ogni serata in un video di pochi secondi: si vede prima di venire."),
    ("Sulla scheda Google c’è il telefono, ma nessun sito e nessun tasto per prenotare.",
     "Il Cervellone e Mangia e Vinci vivono nei reel: chi li guarda non ha un tasto per esserci."),
    ("Il link del Flowit va su Google e in bio: chi vi cerca vede tutto lo studio e prenota.",
     "Il link del Flowit va su Google e in bio: chi vi cerca vede tutto il pub e prenota."),
    # 3 · cos'è Flowit
    ("Il vostro catalogo in video.<br>", "Il vostro menu in video.<br>"),
    ("<p>Dal QR in sala, dal link in bio o da Google.</p>", "<p>Dal QR sul tavolo, dal link in bio o da Google.</p>"),
    ("<p>Come su TikTok: una sala, un corso, un servizio dopo l’altro.</p>",
     "<p>Come su TikTok: un burger, una serata, una grigliata dopo l’altra.</p>"),
    ("<p>Il turno, la prima lezione o il posto all’evento, con voi.</p>",
     "<p>Il tavolo, la squadra al Cervellone o la festa, con voi.</p>"),
    # 4 · perché proprio voi
    ("<h2>Sound Check Studio è il tipo di studio<br>a cui pensavamo quando abbiamo creato Flowit.</h2>",
     "<h2>Il Bounty Killer è il tipo di pub<br>a cui pensavamo quando abbiamo creato Flowit.</h2>"),
    ("<h3>Una sala va vista</h3><p>Batteria, amplificatori, regia: in movimento si capisce subito dove si suonerà.</p>",
     "<h3>Un burger va visto</h3><p>Il Triple Triple Triple, la T-Bone sulla brace: in movimento fanno venire fame.</p>"),
    ("<h3>Sala, studio, corsi, eventi</h3><p>Tutto lo studio in un solo link, ogni parte col suo feed.</p>",
     "<h3>Cucina, birre, serate</h3><p>Tutto il pub in un solo link, ogni parte col suo feed.</p>"),
    ("<h3>Turni, lezioni, posti</h3>", "<h3>Tavoli, squadre, feste</h3>"),
    ("<b>Fate già video ed eventi.</b> Manca il posto dove chi vi scopre vede tutto lo studio e prenota, tutto insieme.",
     "<b>Fate già video e serate.</b> Manca il posto dove chi vi scopre vede tutto il pub e prenota, tutto insieme."),
    # 5 · dal telefono
    ('<div class="cap" style="margin-top:22px">I servizi</div>', '<div class="cap" style="margin-top:22px">Il menu</div>'),
    # 6 · dentro il Flowit
    ('<h3 style="font-size:17px">I servizi</h3><p style="font-size:14px">Sala prove, studio, corsi ed eventi: ognuno col suo feed.</p>',
     '<h3 style="font-size:17px">Il menu</h3><p style="font-size:14px">Serate, panini, carne alla brace, antipasti e dolci: ognuno col suo feed.</p>'),
    ("La sala prove e quello che volete spingere, subito in alto.",
     "Il Bounty Burger, il Cervellone e quello che volete spingere, subito in alto."),
    ("Due righe sul servizio, con le vostre parole.", "Due righe sul piatto, con le vostre parole."),
    ("Trova lo strumento o il servizio in due tocchi.", "Trova il burger o la serata in due tocchi."),
    ("Mette da parte i corsi che gli interessano e ci torna dopo.", "Mette da parte i piatti che gli interessano e ci torna dopo."),
    ("Manda lo studio alla sua band con un tocco.", "Manda il Cervellone alla sua squadra con un tocco."),
    # 7 · dal video al contatto
    ("<h3>Prenota il turno</h3><p>Dalla sala che ha visto sceglie il giorno e l’ora: entra nella vostra agenda.</p>",
     "<h3>Ordina dal tavolo</h3><p>Al pub sceglie dai video, scrive il numero del tavolo e invia: l’ordine arriva al banco.</p>"),
    ("<h3>Arriva già completa</h3><p>Sapete prima chi viene, per cosa, il giorno e l’ora.</p>",
     "<h3>Prenota il tavolo</h3><p>Da casa sceglie il giorno e l’ora, anche senza scegliere i piatti: entra nella vostra agenda.</p>"),
    ("<h2>Guarda, sceglie, prenota.</h2>", "<h2>Guarda, sceglie, ordina o prenota.</h2>"),
    ("<b>Senza intermediari.</b> Le prenotazioni arrivano a voi.", "<b>Senza intermediari.</b> Ordini e prenotazioni arrivano a voi."),
    ('<div class="cap" style="margin-top:22px">La prenotazione', '<div class="cap" style="margin-top:22px">L’ordine al tavolo'),
    ("<h3>Anche a studio chiuso</h3><p>Il sabato, la domenica, di notte: la prenotazione arriva lo stesso.</p>",
     "<h3>Anche col locale pieno</h3><p>Il sabato sera nessuno deve rispondere al telefono: la prenotazione arriva lo stesso.</p>"),
    # 8 · pub, social e Google
    ('<div class="ey">Studio, social e Google</div><h2>Un QR in sala,<br>un link per tutto il resto.</h2>',
     '<div class="ey">Pub, social e Google</div><h2>Un QR sul tavolo,<br>un link per tutto il resto.</h2>'),
    ("<b>In sala e in regia</b><span>Chi aspetta il turno inquadra il QR e scopre corsi ed eventi.</span>",
     "<b>Sui tavoli e al bancone</b><span>Chi aspetta il burger inquadra il QR e scopre le prossime serate.</span>"),
    ("<span>Un link apre tutto lo studio. Ogni servizio ha il suo link.</span>",
     "<span>Un link apre tutto il pub. Ogni piatto e ogni serata ha il suo link.</span>"),
    ("<span>A chi vi chiede della jam mandate il suo link: la trova già pronta da prenotare.</span>",
     "<span>A chi vi chiede del Cervellone mandate il suo link: lo trova già pronto da prenotare.</span>"),
    ('<div class="gs">Guarda lo studio</div>', '<div class="gs">Guarda il menu</div>'),
    # 9 · multilingua
    ("chi vive a Prato e parla un’altra lingua legge tutto nella sua.",
     "chi passa da Orta Nova e parla un’altra lingua legge tutto nella sua."),
    # 10 · i video
    ("<p>Avete già video del vostro lavoro senza scritte: partiamo da quelli.</p>",
     "<p>I reel del Cervellone e di Mangia e Vinci: partiamo da quelli.</p>"),
    # 11 · il gestionale
    ("<li>Turni, lezioni e posti agli eventi arrivano nel gestionale, con giorno e ora già scritti</li>",
     "<li>Ordini dal tavolo e prenotazioni arrivano nel gestionale, col tavolo o con giorno e ora già scritti</li>"),
    ("<li>Servizi, corsi, eventi, video e orari li cambiate dal telefono</li>",
     "<li>Piatti, prezzi, serate, video e orari li cambiate dal telefono</li>"),
    ("<li>Con il Gestionale Pro, il report del mese: quali servizi guardano di più</li>",
     "<li>Con il Gestionale Pro, il report del mese: quali piatti e serate guardano di più</li>"),
    ("<li>Prezzi, pagamenti e regole dei turni restano i vostri</li>", "<li>Prezzi, cassa e pagamenti restano i vostri</li>"),
    ("<li>Il vostro lavoro in sala e in regia</li>", "<li>Il vostro lavoro in sala e in cucina</li>"),
    ("<b>Flowit sta davanti, lo studio resta il vostro.</b> Noi portiamo il musicista fino alla prenotazione, voi fate quello che sapete fare.",
     "<b>Flowit sta davanti, il pub resta il vostro.</b> Noi portiamo il cliente fino alla prenotazione, voi fate quello che sapete fare."),
    # 12 · Flowit Voce
    ("«sabato c’è la jam»", "«lunedì c’è il Cervellone»"),
    ("Conferme dei turni, promemoria, risposte su sale, corsi e orari.",
     "Conferme delle prenotazioni, promemoria, risposte su menu, serate e orari."),
]
for a, b in TESTI:
    s = cambia(s, a, b)

# niente deve restare di Sound Check
resti = re.findall(r"(?i)sound check|studio|prato|sala prove|\bjam\b|musicist|\bband\b|regia|lezion|\bcors[oi]\b|\bturn[oi]\b", re.sub(r"<style.*?</style>", "", s, flags=re.S))
if resti:
    raise SystemExit("resti di Sound Check: %s" % sorted(set(resti)))

os.makedirs(os.path.join(OUT, "assets", "telefoni"), exist_ok=True)
open(os.path.join(OUT, "index.html"), "w", encoding="utf8").write(s)
for f in ["flowit-icon.png", "flowit-wordmark.png"]:
    shutil.copy(os.path.join(SRC, "assets", f), os.path.join(OUT, "assets", f))
shutil.copy(os.path.join(SHOTS, "qr.png"), os.path.join(OUT, "assets", "qr.png"))
shutil.copy(LOGO, os.path.join(OUT, "assets", "logo-cliente.png"))
for f in ["video", "lingue", "servizi", "scheda", "prenotazione", "gestionale-elenco"]:
    shutil.copy(os.path.join(SHOTS, f + ".png"), os.path.join(OUT, "assets", "telefoni", f + ".png"))
print("presentazione pronta in", OUT)
