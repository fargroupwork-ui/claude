# FlowIt Pro · demo clienti

| Cliente | Cartella | Contenuto |
| --- | --- | --- |
| Kung Fu Sapori (功夫美食), Corso Raffaello 0/C, Torino | `kungfu-sapori/` | Demo FlowIt Pro: menu QR bilingue con allergeni, ordini al tavolo, schermo cucina, pannello titolare, proposta |
| Bounty Killer Pub, Viale Ferrovia, Orta Nova (FG) | `bounty-killer/` | `flowit/`: il Flowit di sempre nella versione ristorazione (motore 00, preso dalla copia di Sound Check del 13/12 col bivio dell'ordine al tavolo rimesso: `_sorgenti/fw-ordina-ristorazione.js`) con i dati del Bounty: vetrina in video, ordine dal tavolo col numero del tavolo, prenotazione del tavolo anche senza piatti, `gestionale.html` (PIN demo 1234, link in fondo al Menu) · `presentazione/`: copia del deck Sound Check, 16 slide · `chiamata/`: foglio domande per la call · `_sorgenti/`: gli script che rigenerano Flowit (`fai_bounty.py`, dati in `dati_bounty.py`) e deck (`fai_deck.py`) · `media/`: reel del pub e clip d'esempio Pexels |

La demo è un singolo file HTML (`index.html`), senza dipendenze oltre ai Google Fonts.
Comande, prenotazioni e numeri del pannello sono simulati; menu e prezzi vengono dal PDF del ristorante.
