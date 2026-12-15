# -*- coding: utf-8 -*-
"""Genera il Flowit del Bounty Killer dalla copia vera di Sound Check Studio (Hostinger, 13/12/2026).
Il motore non si tocca: si cambiano solo i dati del cliente (le parti «CONFIG» e i testi).
Uso: python3 fai_bounty.py <cartella con index.html e gestionale.html di Sound Check> <cartella di uscita>"""
import json, re, sys, os, shutil
sys.path.insert(0, os.path.dirname(__file__))
import dati_bounty as B

SRC, OUT = sys.argv[1], sys.argv[2]
VER = "bk151226"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDIA = os.path.join(ROOT, "media")
LANGS = ["en", "fr", "es", "zh"]
ID_CON_VIDEO = {v["id"]: v["video"] for v in B.V if v.get("video")}

def js(x):
    return json.dumps(x, ensure_ascii=False)

def sostituisci(s, vecchio, nuovo, almeno=1):
    n = s.count(vecchio)
    if n < almeno:
        raise SystemExit("non trovato: " + vecchio[:80])
    return s.replace(vecchio, nuovo)

def riga(s, inizio, nuova):
    """sostituisce la riga che comincia con `inizio`"""
    pat = re.compile(r"^" + re.escape(inizio) + r".*$", re.M)
    s2, n = pat.subn(lambda m: nuova, s, count=1)
    if n != 1:
        raise SystemExit("riga non trovata: " + inizio)
    return s2

def blocco(s, inizio, fine, nuovo):
    a = s.index(inizio)
    z = s.index(fine, a)
    return s[:a] + nuovo + s[z:]

# ── testi dell'interfaccia: solo le chiavi che parlano del cliente ─────────────────────
STR = {
 "it": dict(add="Prenota", addOrder="Aggiungi alla prenotazione", addOrder_serate="Prenota il posto",
   addr=B.ADDR, bkCalHint="Scegli il giorno qui sopra: si apre l’agenda del pub.",
   bkDueRep="Le cose che hai scelto si prenotano a parte: servono due prenotazioni.", bkMore="Aggiungi altro",
   bkOp="La prenotazione è al", bkReqOp="Scegli la sala",
   cardChef1="Si prenota il tavolo dal telefono: i piatti li confermi in sala.", cardPair1="Da dividere al centro del tavolo.",
   classic="Tutto il menu", classicCta="Guarda il menu", demo="Demo: la richiesta arriva al pub ed entra in agenda.",
   dolceNudge="Prima di salutarti, un dolce?", doneAdd="Aggiungi altro", doneSub="Invia la richiesta: ti confermiamo il tavolo.",
   emptyOrder="Ancora niente nella prenotazione. Scorri il menu e tocca Prenota.", emptySaved="Niente di salvato. Tocca Salva per ritrovarlo qui.",
   esploraSub="Trova un piatto o filtra il menu", expLead="Al Bounty Killer guardi i piatti e le serate in video e prenoti il tavolo in un tocco, dal telefono.",
   extraNudge="Prima di confermare, aggiungi qualcos’altro?", filterGf="Da dividere", filterVeg="Specialità",
   kitchen=B.ORARI_TESTO["it"], menu="Il menu", menuSub="Scegli la sezione", noFilt="Niente con questo filtro",
   noRes="Nessun piatto trovato", notePh="Es. quanti siete, un compleanno…", opRuolo1="Sala", opRuolo2="Sala", opRuolo3="Sala",
   orderSubSaved="Le cose che hai messo da parte.", reqOpt="Una nota per il pub (es. quanti siete), facoltativa",
   searchPh="Cerca un piatto…", waHi="Ciao Bounty Killer! Vorrei prenotare:", wizOp="La sala"),
 "en": dict(add="Book", addOrder="Add to the booking", addOrder_serate="Book your spot",
   addr=B.ADDR, bkCalHint="Pick a day above: the pub’s diary opens.",
   bkDueRep="What you picked is booked separately: it needs two bookings.", bkMore="Add something else",
   bkOp="Your booking is at", bkReqOp="Choose the room",
   cardChef1="You book the table from your phone: you confirm the dishes at the pub.", cardPair1="Made to share in the middle of the table.",
   classic="The whole menu", classicCta="See the menu", demo="Demo: the request reaches the pub and goes into the diary.",
   dolceNudge="Before you go, a dessert?", doneAdd="Add something else", doneSub="Send the request: we confirm your table.",
   emptyOrder="Nothing in the booking yet. Browse the menu and tap Book.", emptySaved="Nothing saved yet. Tap Save to find it here.",
   esploraSub="Find a dish or filter the menu", expLead="At Bounty Killer you watch the dishes and the nights on video and book your table in one tap, from your phone.",
   extraNudge="Before confirming, add something else?", filterGf="To share", filterVeg="House specials",
   kitchen=B.ORARI_TESTO["en"], menu="The menu", menuSub="Pick a section", noFilt="Nothing with this filter",
   noRes="No dish found", notePh="E.g. how many of you, a birthday…", opRuolo1="Room", opRuolo2="Room", opRuolo3="Room",
   orderSubSaved="The things you set aside.", reqOpt="A note for the pub (e.g. how many of you), optional",
   searchPh="Search a dish…", waHi="Hi Bounty Killer! I’d like to book:", wizOp="The room"),
 "fr": dict(add="Réserver", addOrder="Ajouter à la réservation", addOrder_serate="Réserver votre place",
   addr=B.ADDR, bkCalHint="Choisissez le jour ci-dessus : l’agenda du pub s’ouvre.",
   bkDueRep="Ce que vous avez choisi se réserve à part : il faut deux réservations.", bkMore="Ajouter autre chose",
   bkOp="La réservation est au", bkReqOp="Choisissez la salle",
   cardChef1="On réserve la table depuis le téléphone : les plats se confirment en salle.", cardPair1="À partager au milieu de la table.",
   classic="Tout le menu", classicCta="Voir le menu", demo="Démo : la demande arrive au pub et entre dans l’agenda.",
   dolceNudge="Avant de partir, un dessert ?", doneAdd="Ajouter autre chose", doneSub="Envoyez la demande : nous confirmons votre table.",
   emptyOrder="Rien dans la réservation pour l’instant. Parcourez le menu et touchez Réserver.", emptySaved="Rien de gardé. Touchez Garder pour le retrouver ici.",
   esploraSub="Trouvez un plat ou filtrez le menu", expLead="Au Bounty Killer vous regardez les plats et les soirées en vidéo et réservez la table en un geste, depuis le téléphone.",
   extraNudge="Avant de confirmer, autre chose ?", filterGf="À partager", filterVeg="Spécialités",
   kitchen=B.ORARI_TESTO["fr"], menu="Le menu", menuSub="Choisissez la section", noFilt="Rien avec ce filtre",
   noRes="Aucun plat trouvé", notePh="Ex. combien vous êtes, un anniversaire…", opRuolo1="Salle", opRuolo2="Salle", opRuolo3="Salle",
   orderSubSaved="Ce que vous avez mis de côté.", reqOpt="Une note pour le pub (ex. combien vous êtes), facultative",
   searchPh="Chercher un plat…", waHi="Bonjour Bounty Killer ! Je voudrais réserver :", wizOp="La salle"),
 "es": dict(add="Reservar", addOrder="Añadir a la reserva", addOrder_serate="Reservar tu plaza",
   addr=B.ADDR, bkCalHint="Elige el día aquí arriba: se abre la agenda del pub.",
   bkDueRep="Lo que has elegido se reserva aparte: hacen falta dos reservas.", bkMore="Añadir algo más",
   bkOp="La reserva es en", bkReqOp="Elige la sala",
   cardChef1="La mesa se reserva desde el móvil: los platos se confirman en sala.", cardPair1="Para compartir en el centro de la mesa.",
   classic="Toda la carta", classicCta="Ver la carta", demo="Demo: la solicitud llega al pub y entra en la agenda.",
   dolceNudge="Antes de irte, ¿un postre?", doneAdd="Añadir algo más", doneSub="Envía la solicitud: te confirmamos la mesa.",
   emptyOrder="Todavía nada en la reserva. Recorre la carta y toca Reservar.", emptySaved="Nada guardado. Toca Guardar para encontrarlo aquí.",
   esploraSub="Encuentra un plato o filtra la carta", expLead="En el Bounty Killer ves los platos y las noches en vídeo y reservas la mesa con un toque, desde el móvil.",
   extraNudge="Antes de confirmar, ¿añades algo más?", filterGf="Para compartir", filterVeg="Especialidades",
   kitchen=B.ORARI_TESTO["es"], menu="La carta", menuSub="Elige la sección", noFilt="Nada con este filtro",
   noRes="Ningún plato encontrado", notePh="P. ej. cuántos sois, un cumpleaños…", opRuolo1="Sala", opRuolo2="Sala", opRuolo3="Sala",
   orderSubSaved="Lo que has guardado.", reqOpt="Una nota para el pub (p. ej. cuántos sois), opcional",
   searchPh="Busca un plato…", waHi="¡Hola Bounty Killer! Quiero reservar:", wizOp="La sala"),
 "zh": dict(add="预约", addOrder="加入预约", addOrder_serate="预约名额",
   addr=B.ADDR, bkCalHint="请先在上方选日期：会打开酒吧的日程。",
   bkDueRep="你选的内容需要分开预约：需要两次预约。", bkMore="再加点别的",
   bkOp="预约地点", bkReqOp="请选择区域",
   cardChef1="用手机预订桌位：菜品到店再确认。", cardPair1="适合放在桌子中间分享。",
   classic="完整菜单", classicCta="查看菜单", demo="演示：请求会直接到酒吧，并进入日程。",
   dolceNudge="走之前，来份甜点？", doneAdd="再加点别的", doneSub="发送请求：我们会确认你的桌位。",
   emptyOrder="预约里还没有内容。滑动看看菜单，点“预约”。", emptySaved="还没有收藏。点“收藏”就能在这里找到。",
   esploraSub="搜索菜品，或筛选菜单", expLead="在 Bounty Killer，用手机看菜品和主题之夜的视频，一键预订桌位。",
   extraNudge="确认之前，再加点别的？", filterGf="适合分享", filterVeg="招牌菜",
   kitchen=B.ORARI_TESTO["zh"], menu="菜单", menuSub="选择分类", noFilt="此筛选下没有内容",
   noRes="没有找到菜品", notePh="例如：几位、过生日…", opRuolo1="大厅", opRuolo2="大厅", opRuolo3="大厅",
   orderSubSaved="你收藏的内容。", reqOpt="给酒吧的备注（例如几位），可选",
   searchPh="搜索菜品…", waHi="你好 Bounty Killer！我想预约：", wizOp="区域"),
}
# ── ristorazione: «Ordina al tavolo» (numero del tavolo, come l'Ostería) o «Prenota un tavolo» ──
# Le chiavi table/tablePh/tableReq sono quelle del motore 00 (il passo del numero del tavolo).
RIST = {
 "it": dict(cardChef1="Al pub ordini dal telefono col numero del tavolo; da casa prenoti il tavolo.", expLead="Al Bounty Killer guardi i piatti e le serate in video: al tavolo ordini dal telefono, da casa prenoti il tavolo.", demo="Demo: l’ordine e la prenotazione arrivano al pub ed entrano nel gestionale.", add="Aggiungi", addOrder="Aggiungi all'ordine", addOrder_serate="Aggiungi la serata", order="Il tuo ordine", seeOrder="Ordine",
   tabOrder="Ordine", toOrder="Da ordinare", bkAsk="Come vuoi fare?", bkYes="Ordina al tavolo", bkNo="Prenota un tavolo",
   orderSub="Sei al pub? Ordina. Non ancora? Prenota.", orderSubTav="Giorno e ora: poi prenoti il tavolo.",
   table="Numero del tavolo", tablePh="es. 12", tableReq="Scrivi il numero del tavolo", tavSend="Invia l'ordine", wizBack="Indietro",
   tavDoneTitle="Ordine inviato", tavDoneSub="È arrivato al banco: te lo portiamo al tavolo.", tavLbl="Numero tavolo", tavFail="L'ordine non è partito: chiamaci un cameriere.",
   bkKicker="Prenota un tavolo", bkTitle="Prenota in tre passi", bkLead="Scegli il giorno e l’ora: ti confermiamo il tavolo.",
   bkDoneSub="La richiesta è arrivata: ti confermiamo il tavolo.", bkDoneFail="La richiesta non è partita: chiamaci al pub.",
   bkTavolo="Tavolo", emptyOrder="Ancora niente nell’ordine. Scorri il menu e tocca Aggiungi, oppure prenota un tavolo qui sotto.",
   doneAdd="Aggiungi altro", dolceNudge="Prima di chiudere, un dolce?", extraNudge="Prima di inviare, aggiungi qualcos’altro?"),
 "en": dict(cardChef1="At the pub you order from your phone with your table number; from home you book a table.", expLead="At Bounty Killer you watch the dishes and nights on video: at the table you order from your phone, from home you book a table.", demo="Demo: orders and bookings reach the pub and go into the dashboard.", add="Add", addOrder="Add to the order", addOrder_serate="Add the night", order="Your order", seeOrder="Order",
   tabOrder="Order", toOrder="To order", bkAsk="How do you want to go?", bkYes="Order at the table", bkNo="Book a table",
   orderSub="At the pub? Order. Not yet? Book.", orderSubTav="Day and time, then you book the table.",
   table="Table number", tablePh="e.g. 12", tableReq="Enter your table number", tavSend="Send the order", wizBack="Back",
   tavDoneTitle="Order sent", tavDoneSub="It reached the bar: we bring it to your table.", tavLbl="Table number", tavFail="The order didn’t go through: call a waiter.",
   bkKicker="Book a table", bkTitle="Book in three steps", bkLead="Pick the day and the time: we confirm your table.",
   bkDoneSub="Your request is in: we confirm your table.", bkDoneFail="The request didn’t go through: call the pub.",
   bkTavolo="Table", emptyOrder="Nothing in the order yet. Browse the menu and tap Add, or book a table below.",
   doneAdd="Add something else", dolceNudge="Before you close, a dessert?", extraNudge="Before sending, add something else?"),
 "fr": dict(cardChef1="Au pub, on commande depuis le téléphone avec le numéro de table ; de chez soi, on réserve la table.", expLead="Au Bounty Killer vous regardez les plats et les soirées en vidéo : à table vous commandez depuis le téléphone, de chez vous vous réservez.", demo="Démo : commandes et réservations arrivent au pub et entrent dans le logiciel de gestion.", add="Ajouter", addOrder="Ajouter à la commande", addOrder_serate="Ajouter la soirée", order="Votre commande", seeOrder="Commande",
   tabOrder="Commande", toOrder="À commander", bkAsk="Comment voulez-vous faire ?", bkYes="Commander à table", bkNo="Réserver une table",
   orderSub="Au pub ? Commandez. Pas encore ? Réservez.", orderSubTav="Le jour et l’heure : puis vous réservez la table.",
   table="Numéro de table", tablePh="ex. 12", tableReq="Écrivez le numéro de table", tavSend="Envoyer la commande", wizBack="Retour",
   tavDoneTitle="Commande envoyée", tavDoneSub="Elle est arrivée au comptoir : on vous l’apporte à table.", tavLbl="Numéro de table", tavFail="La commande n’est pas partie : appelez un serveur.",
   bkKicker="Réserver une table", bkTitle="Réservez en trois étapes", bkLead="Choisissez le jour et l’heure : nous confirmons votre table.",
   bkDoneSub="Votre demande est arrivée : nous confirmons votre table.", bkDoneFail="La demande n’est pas partie : appelez le pub.",
   bkTavolo="Table", emptyOrder="Rien dans la commande pour l’instant. Parcourez le menu et touchez Ajouter, ou réservez une table ci-dessous.",
   doneAdd="Ajouter autre chose", dolceNudge="Avant de finir, un dessert ?", extraNudge="Avant d’envoyer, autre chose ?"),
 "es": dict(cardChef1="En el pub pides desde el móvil con el número de mesa; desde casa reservas la mesa.", expLead="En el Bounty Killer ves los platos y las noches en vídeo: en la mesa pides desde el móvil, desde casa reservas mesa.", demo="Demo: pedidos y reservas llegan al pub y entran en el gestor.", add="Añadir", addOrder="Añadir al pedido", addOrder_serate="Añadir la noche", order="Tu pedido", seeOrder="Pedido",
   tabOrder="Pedido", toOrder="Por pedir", bkAsk="¿Cómo quieres hacerlo?", bkYes="Pedir en la mesa", bkNo="Reservar mesa",
   orderSub="¿En el pub? Pide. ¿Aún no? Reserva.", orderSubTav="Día y hora: luego reservas la mesa.",
   table="Número de mesa", tablePh="ej. 12", tableReq="Escribe el número de mesa", tavSend="Enviar el pedido", wizBack="Atrás",
   tavDoneTitle="Pedido enviado", tavDoneSub="Ha llegado a la barra: te lo llevamos a la mesa.", tavLbl="Número de mesa", tavFail="El pedido no salió: llama a un camarero.",
   bkKicker="Reservar mesa", bkTitle="Reserva en tres pasos", bkLead="Elige el día y la hora: te confirmamos la mesa.",
   bkDoneSub="Tu solicitud ha llegado: te confirmamos la mesa.", bkDoneFail="La solicitud no salió: llama al pub.",
   bkTavolo="Mesa", emptyOrder="Todavía nada en el pedido. Recorre la carta y toca Añadir, o reserva una mesa aquí abajo.",
   doneAdd="Añadir algo más", dolceNudge="Antes de cerrar, ¿un postre?", extraNudge="Antes de enviar, ¿añades algo más?"),
 "zh": dict(cardChef1="在店里用手机按桌号点单；在家里预订桌位。", expLead="在 Bounty Killer 看菜品和主题之夜的视频：在桌边用手机点单，在家里预订桌位。", demo="演示：订单和预订会直接到酒吧，并进入管理后台。", add="加入", addOrder="加入订单", addOrder_serate="加入活动", order="你的订单", seeOrder="订单",
   tabOrder="订单", toOrder="待点", bkAsk="你想怎么做？", bkYes="在桌边点单", bkNo="预订桌位",
   orderSub="已经在店里？点单。还没到？预订。", orderSubTav="选日期和时间，然后预订桌位。",
   table="桌号", tablePh="例如 12", tableReq="请填写桌号", tavSend="发送订单", wizBack="返回",
   tavDoneTitle="订单已发送", tavDoneSub="订单已到吧台：我们会送到你的桌上。", tavLbl="桌号", tavFail="订单未发送成功：请叫服务员。",
   bkKicker="预订桌位", bkTitle="三步完成预订", bkLead="选择日期和时间：我们会确认你的桌位。",
   bkDoneSub="请求已收到：我们会确认你的桌位。", bkDoneFail="请求未发送成功：请致电酒吧。",
   bkTavolo="桌位", emptyOrder="订单里还没有内容。滑动看看菜单点“加入”，或在下方预订桌位。",
   doneAdd="再加点别的", dolceNudge="结束前，来份甜点？", extraNudge="发送前，再加点别的？"),
}
for _l, _d in RIST.items():
    STR[_l].update(_d)
# il bottone della scheda cerca addOrder_<sezione>: per i piatti vale la frase generica
for _l, _d in STR.items():
    for _c in B.CATS:
        _d.setdefault("addOrder_" + _c[0], _d["addOrder"])

TUT = {
 "it": [("Si sfoglia così", "Scorri verso l'alto col dito: ogni video è un piatto o una serata del Bounty Killer."),
        ("Un tocco apre i dettagli", "Sul video o sul tasto «Dettagli»: si apre la scheda del piatto."),
        ("Il menu, per sezione", "Da qui entri nelle serate, nei panini, nella carne alla brace e nei dolci."),
        ("«Aggiungi» mette in lista", "Il piatto entra nel tuo ordine. Ne puoi mettere più di uno."),
        ("Ordina o prenota", "Al pub scrivi il numero del tavolo e invii. Da casa prenoti il tavolo: giorno, ora, nome e telefono.")],
 "en": [("That's how you browse", "Swipe up with your finger: every video is a Bounty Killer dish or night."),
        ("One tap opens the details", "Tap the video or the details button: the dish card opens."),
        ("The menu, by section", "From here you reach the nights, the burgers, the grill and the desserts."),
        ("“Add” puts it on your list", "The dish goes into your order. You can add more than one."),
        ("Order or book", "At the pub, enter your table number and send. From home, book a table: day, time, name and phone.")],
 "fr": [("On fait défiler comme ça", "Faites glisser vers le haut : chaque vidéo est un plat ou une soirée du Bounty Killer."),
        ("Un geste ouvre les détails", "Sur la vidéo ou sur le bouton des détails : la fiche du plat s’ouvre."),
        ("Le menu, par section", "D’ici vous allez aux soirées, aux burgers, aux grillades et aux desserts."),
        ("« Ajouter » le met dans la liste", "Le plat entre dans votre commande. Vous pouvez en ajouter plusieurs."),
        ("Commander ou réserver", "Au pub, écrivez le numéro de table et envoyez. De chez vous, réservez une table : jour, heure, nom et téléphone.")],
 "es": [("Se desliza así", "Desliza hacia arriba con el dedo: cada vídeo es un plato o una noche del Bounty Killer."),
        ("Un toque abre los detalles", "En el vídeo o en el botón de detalles: se abre la ficha del plato."),
        ("La carta, por sección", "Desde aquí entras en las noches, las hamburguesas, la brasa y los postres."),
        ("«Añadir» lo pone en la lista", "El plato entra en tu pedido. Puedes añadir más de uno."),
        ("Pide o reserva", "En el pub escribe el número de mesa y envía. Desde casa reservas mesa: día, hora, nombre y teléfono.")],
 "zh": [("这样浏览", "用手指向上滑：每个视频都是 Bounty Killer 的一道菜或一个主题之夜。"),
        ("点一下看详情", "点视频或详情按钮：打开菜品介绍。"),
        ("按分类的菜单", "从这里进入主题之夜、汉堡、炭烤和甜点。"),
        ("“加入”放进清单", "菜品会加入你的订单，可以加不止一项。"),
        ("点单或预订", "在店里填写桌号并发送；在家里预订桌位：日期、时间、姓名和电话。")],
}
TUT_G = [("up", None), ("tap", "dett"), ("tap", "menu"), ("tap", "add"), ("tap", "ord")]

def tut_lingua(l):
    out = []
    for (t, d), (g, k) in zip(TUT[l], TUT_G):
        x = {"t": t, "d": d, "g": g}
        if k: x["k"] = k
        out.append(x)
    return out

# ── i dati del catalogo ─────────────────────────────────────────────────────────────────
def img_di(v):
    return "U('%s')" % v["id"] if v.get("video") else "'assets/img/%s.jpg'" % v["id"]

def menu_js():
    righe = ["const MENU=["]
    for cid, cnome, _ in B.CATS:
        righe.append(' {id:%s,label:%s,dishes:[' % (js(cid), js(cnome)))
        for v in [x for x in B.V if x["cat"] == cid]:
            extra = ""
            if v.get("chef"): extra += "chef:1,"
            extra += "nd:1,"
            if v.get("pz2"): extra += "pz2:1,"
            dur = v.get("dur", 15)
            video = "V('%s')" % v["id"] if v.get("video") else "''"
            righe.append('   {id:%s,%sdur:%d,name:%s,desc:%s,long:%s,price:%s,all:[],video:%s,img:%s},' % (
                js(v["id"]), extra, dur, js(v["name"]), js(v["desc"]), js(v["desc"]),
                ("%g" % v["price"]) if v["price"] else "0", video, img_di(v)))
        righe.append(' ]},')
    righe.append('];\n')
    return "\n".join(righe)

def ctr_js():
    return "const CTR=" + js({cid: tr for cid, _, tr in B.CATS}) + ";"

def dtr_js():
    d = {}
    for v in B.V:
        d[v["id"]] = {l: {"name": v["tr"][l][0], "desc": v["tr"][l][1], "long": v["tr"][l][1]} for l in LANGS}
    return "const DTR=" + js(d) + ";   /* dal menu del sito bountykillerpub.it, 15/12/2026: traduzioni nostre */"

def kw_js():
    kw = {}
    for v in B.V:
        cat = v["cat"]
        kw[v["id"]] = [cat] + [w for w in re.split(r"[^a-zà-ù]+", v["name"].lower()) if len(w) > 2][:3]
    syn = {"serate": "serate", "serata": "serate", "quiz": "serate", "cervellone": "serate", "sfida": "serate", "partita": "serate",
           "partite": "serate", "calcio": "serate", "compleanno": "serate", "festa": "serate", "feste": "serate",
           "panini": "panini", "panino": "panini", "burger": "panini", "hamburger": "panini", "smash": "panini",
           "carne": "carne", "bistecca": "carne", "griglia": "carne", "brace": "carne", "costine": "carne", "angus": "carne",
           "antipasti": "antipasti", "patatine": "antipasti", "pollo": "antipasti", "alette": "antipasti", "fritti": "antipasti",
           "burrito": "burrito", "messicano": "burrito", "dolci": "dolci", "dolce": "dolci", "dessert": "dolci",
           "birra": "bere", "birre": "bere", "bere": "bere", "spina": "bere"}
    return "const KW=" + js(kw) + ";", "const CAT_SYN=" + js(syn) + ";"

def segna_meta_js():
    cn = {cid: nome for cid, nome, _ in B.CATS}
    return "var SEGNA_META=" + js({v["name"]: [cn[v["cat"]], v["price"], v.get("dur", 15)] for v in B.V}) + ";"

# ── la vetrina ──────────────────────────────────────────────────────────────────────────
def fai_index():
    s = open(os.path.join(SRC, "index.html"), encoding="utf8").read()
    s = re.sub(r"<title>.*?</title>", "<title>%s · %s</title>" % (B.NOME, B.SOTTO), s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="Il menu del %s a %s in video: panini, carne alla brace, le serate del Cervellone e di Mangia e Vinci. Scorri, salva i preferiti, prenoti il tavolo in tre passi.">' % (B.NOME, B.LUOGO), s, count=1)
    s = sostituisci(s, '<link rel="stylesheet" href="assets/fonts.css">',
                    '<script src="assets/fw-demo-server.js?v=%s"></script>\n<link rel="stylesheet" href="assets/fonts.css">' % VER)
    s = sostituisci(s, "soundcheck-pro", B.CLIENTE)
    s = sostituisci(s, "logo-soundcheck.png", "logo-bountykiller.png")
    s = sostituisci(s, "?v=ef395dfb", "?v=" + VER)
    s = re.sub(r'const CONFIG=\{wa:"[0-9]*"\};', 'const CONFIG={wa:""};', s, count=1)
    s = riga(s, "const SLOT=", "const SLOT=%d;              /* quante voci entrano in home */" % len(B.HOME))
    s = riga(s, "const HOME=", "const HOME=" + js(B.HOME) + ";")
    s = riga(s, "const ORE_DEF=", "const ORE_DEF=" + js(B.ORE) + ";   /* da verificare col pub */")
    s = riga(s, "var SEGNA_META=", segna_meta_js())
    s = riga(s, "window.FW.openHours=", "window.FW.openHours=" + js(B.ORE) + ";")
    s = sostituisci(s, '<span data-i18n="kitchen">Lun–Ven 9:30–12:00 / 14:00–24:00</span>', '<span data-i18n="kitchen">%s</span>' % B.ORARI_TESTO["it"])
    s = blocco(s, "const MENU=[", "const ALL={}", menu_js())
    s = riga(s, "const BEST=", "const BEST=" + js(B.BEST) + ";")
    s = riga(s, "const DIET=", "const DIET=" + js({v["id"]: [1 if v.get("spec") else 0, 1 if v.get("div") else 0] for v in B.V}) + ";")
    s = riga(s, "const POP=", "const POP=" + js({v["id"]: 0 for v in B.V}) + ";")
    s = riga(s, "const REV_POOL=", 'const REV_POOL=[{n:"",t:"",s:5}];   /* niente recensioni finte: le vere si mettono col pub */')
    s = riga(s, "const CTR=", ctr_js())
    s = riga(s, "const DTR=", dtr_js())
    kw, syn = kw_js()
    s = riga(s, "const KW=", kw)
    s = riga(s, "const CAT_SYN=", syn)
    s = riga(s, "const OPERATRICI=", "const OPERATRICI=[{id:'sala',name:'Bounty Killer',ini:'B',role:'Sala',roleK:'opRuolo1'}];")
    # i testi delle cinque lingue
    for l, kv in STR.items():
        pat = re.compile(r"^ %s:\{.*$" % l, re.M)
        m = pat.search(s)
        if not m:
            raise SystemExit("STR " + l)
        r = m.group(0)
        for k, v in kv.items():
            nuovo = '%s:%s' % (k, js(v))
            r2, n = re.subn(r'(?<=[{,])%s:"(?:[^"\\]|\\.)*"' % re.escape(k), lambda _m: nuovo, r, count=1)
            if n == 0:
                r2 = r.replace("{", "{" + nuovo + ",", 1)
            r = r2
        s = s[:m.start()] + r + s[m.end():]
    s = riga(s, "window.FW.tutL = ", "window.FW.tutL = " + js({l: tut_lingua(l) for l in ["it", "en", "fr", "es", "zh"]}) + ";")
    s = riga(s, "window.FW.tut = ", "window.FW.tut = " + js(tut_lingua("it")) + ";")
    # testi fissi nella pagina
    s = sostituisci(s, 'data-i18n="filterVeg">Studio<', 'data-i18n="filterVeg">Specialità<')
    s = re.sub(r'data-i18n="filterGf">[^<]*<', 'data-i18n="filterGf">Da dividere<', s)
    s = re.sub(r'(<p data-i18n="expLead">)[^<]*', r'\g<1>' + STR["it"]["expLead"], s, count=1)
    s = re.sub(r'(<div class="intro-sub">)[^<]*', r'\g<1>' + B.SOTTO, s, count=1)
    s = sostituisci(s, "Sound Check Studio", B.NOME)
    s = sostituisci(s, "'Sound Check'", "'Bounty Killer'", almeno=0)
    s = sostituisci(s, 'var _fm={"it": "Servizi", "en": "Services", "fr": "Services", "es": "Servicios", "zh": "服务"}',
                    'var _fm={"it": "Menu", "en": "Menu", "fr": "Menu", "es": "Carta", "zh": "菜单"}')
    s = sostituisci(s, 'data-i18n="fmLbl">Servizi<', 'data-i18n="fmLbl">Menu<')
    for a, b in [("quali servizi interessano", "quali piatti e serate interessano"), ("which services interest", "which dishes and nights interest"),
                 ("quels services intéressent", "quels plats et soirées intéressent"), ("qué servicios interesan", "qué platos y noches interesan"),
                 ("哪些服务更受关注", "哪些菜品和活动更受关注"), ('aria-label="Servizi"', 'aria-label="Menu"'),
                 ('aria-label="Info servizio"', 'aria-label="Info piatto"'), (">Servizio</h2>", ">Piatto</h2>"),
                 ("Scegli e salva i servizi", "Scegli e salva i piatti"), ("I servizi che hai scelto si prenotano a parte", "Le cose che hai scelto si prenotano a parte"),
                 (">I servizi</h2>", ">Il menu</h2>"), (">Tutti i servizi</h2>", ">Tutto il menu</h2>"),
                 ("Trova un servizio o filtra l’elenco", "Trova un piatto o filtra il menu"), ('placeholder="Cerca un servizio…"', 'placeholder="Cerca un piatto…"'),
                 ("Aggiungi un altro servizio", "Aggiungi altro")]:
        s = s.replace(a, b)
    # colori: il rosso del Bounty al posto di quello di Sound Check
    for a, b in [("#FF4D55", "#E8432F"), ("#FF4D5E", "#E8432F"), ("#B3202A", "#8E2318"), ("#EBD5D6", "#EFDCCB"),
                 ("#1A0507", "#1A0805"), ("rgba(255,77,85", "rgba(232,67,47"), ("rgba(179,32,42", "rgba(142,35,24")]:
        s = s.replace(a, b)
    # prezzi con i centesimi (9.9 -> 9,90): Sound Check aveva solo prezzi tondi
    s = sostituisci(s, "function fwPz(p,d){return p?CUR+p:", "function fwPz(p,d){return p?CUR+(+p).toFixed(2).replace('.',','):")
    s = sostituisci(s, "const x=total();if(x)return CUR+x;", "const x=total();if(x)return CUR+(+x).toFixed(2).replace('.',',');")
    s = sostituisci(s, "'· '+CUR+total():''", "'· '+CUR+(+total()).toFixed(2).replace('.',','):''")
    # al pub si prenota il tavolo: dura quanto la serata più lunga in lista, minimo la durata di riserva (90')
    s = sostituisci(s, """ try{Object.keys(order).forEach(function(k){const d=voceDi(k)||{};
   m+=Math.max(5,Math.min(480,(+d.dur)||(+H.durata_default)||30))*Math.max(1,+order[k]||1);});}catch(_e){}""",
                    """ try{Object.keys(order).forEach(function(k){const d=voceDi(k)||{};
   m=Math.max(m,Math.min(480,(+d.dur)||0));});}catch(_e){}
 m=Math.max(m,(+H.durata_default)||90);""")
    s = sostituisci(s, " const dur=Math.max(5,Math.min(480,righe.reduce((a,r)=>a+r.dur*r.qty,0)));", " const dur=bkDurata();")
    # al pub non si sceglie il tavolo: la prenotazione va al primo tavolo libero (risorsa vuota)
    s = sostituisci(s, "                      (bar?bar.name:''),righe,'ok');}catch(_e){}", "                      '',righe,'ok');}catch(_e){}")
    # ── ristorazione: il bivio «Ordina al tavolo» / «Prenota un tavolo» (vedi fw-ordina-ristorazione.js)
    s = blocco(s, "try{(function(){\n  var foot=document.getElementById('ofoot')", "/* ═══ fine FW-PRENOTA2 js ═══ */",
               open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fw-ordina-ristorazione.js"), encoding="utf8").read())
    s = sostituisci(s, "#ofoot .fwo-t2w{display:none}\n",
                    "#ofoot .fwo-t2w{display:none}\n#ofoot.fwo-tav .fwo-t2w{display:grid!important}\n#ofoot.fwo-tav .fwo-ask{display:none!important}\n")
    s = sostituisci(s, "</style>\n<style id=\"fw-piede2\">",
                    "/* ristorazione: le due scelte sono frasi, non Sì/No: vanno sotto la domanda, larghe metà ciascuna */\n"
                    "#ofoot .fwo-ask{flex-direction:column;align-items:stretch!important}\n"
                    "#ofoot .fwo-row{display:grid!important;grid-template-columns:1fr 1fr}\n"
                    "#ofoot .fwo-row .fwo-btn{min-height:50px;height:auto;padding:6px 10px;font-size:.9rem;line-height:1.15;white-space:normal}\n"
                    "#ofoot .fwo-t2w{order:4;padding-top:12px;border-top:1px solid var(--line)}\n"
                    "#ofoot .fwo-t2w .bk-form{display:block}\n#ofoot .fwo-t2w .bk-form input{width:100%;font-size:1.3rem;text-align:center}\n"
                    "</style>\n<style id=\"fw-piede2\">")
    # «Prenota un tavolo» anche senza piatti: in lista va la riga «Tavolo», a prezzo zero
    s = sostituisci(s, " if(!ids.length){toast(t('emptyOrder'));return;}\n if(!bookState.op)", " if(!bookState.op)")
    s = sostituisci(s, " const righe=ids.map(k=>{", " const righe=!ids.length?[{id:'tavolo',name:t('bkTavolo'),qty:1,price:0,dur:(+fwOre().durata_default)||90,scelta:'',nota:''}]:ids.map(k=>{")
    s = sostituisci(s, "const ok=ids.length&&bookState.op&&", "const ok=bookState.op&&")
    s = sostituisci(s, " $('#dfTitle').textContent=t('bkDoneTitle');", " {const c=document.getElementById('dfCal');if(c)c.style.display='';}\n $('#doneFull').classList.toggle('df-solotav',!(B.items||[]).some(r=>r.id!=='tavolo'));\n $('#dfTitle').textContent=t('bkDoneTitle');")
    s = sostituisci(s, "$('#dfRecap').innerHTML=(B.items||[]).map(", "$('#dfRecap').innerHTML=(B.items||[]).filter(r=>r.id!=='tavolo').map(")
    # «Prenota un tavolo» si raggiunge anche dal Menu, senza piatti in lista
    s = sostituisci(s, "  items.push({attr:'data-feed=\"best\"',lab:t('best'),dot:STAR});\n",
                    "  items.push({attr:'data-feed=\"best\"',lab:t('best'),dot:STAR});\n"
                    "  items.push({attr:'data-act=\"prenota\"',lab:t('bkNo'),dot:'<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3.5\" y=\"5\" width=\"17\" height=\"15\" rx=\"2.5\"/><path d=\"M3.5 10h17M8 3v4M16 3v4\"/></svg>'});\n")
    s = sostituisci(s, "classic=e.target.closest('[data-act=\"classic\"]');if(classic){",
                    "classic=e.target.closest('[data-act=\"classic\"]');if(e.target.closest('[data-act=\"prenota\"]')){closeCat();openOrd('ordine');setTimeout(()=>{const n=document.getElementById('fwoNo');if(n)n.click();},380);return;}if(classic){")
    # ristorazione: niente WhatsApp (CONFIG.wa vuoto), il tasto verde della conferma non serve
    s = sostituisci(s, "</style>\n<style id=\"fw-piede2\">", "#doneFull #dfWa{display:none!important}\n"
                    "#ofoot:not(.fwo-tav) .fwo-t2w{display:none!important}\n#ofoot.fwo-vuoto .tot{display:none!important}\n"
                    "#doneFull.df-solotav .df-recap,#doneFull.df-solotav .df-tot{display:none!important}\n</style>\n<style id=\"fw-piede2\">")
    open(os.path.join(OUT, "index.html"), "w", encoding="utf8").write(s)
    return s

# ── il gestionale ───────────────────────────────────────────────────────────────────────
def fai_gestionale():
    s = open(os.path.join(SRC, "gestionale.html"), encoding="utf8").read()
    s = sostituisci(s, "<script>window.FLOWIT_CLIENTE='soundcheck-pro'</script>",
                    "<script>window.FLOWIT_CLIENTE='%s'</script>\n<script src=\"assets/fw-demo-server.js?v=%s\"></script>" % (B.CLIENTE, VER))
    s = re.sub(r"<title>.*?</title>", "<title>[%s] Gestionale — Flowit</title>" % B.NOME, s, count=1)
    s = sostituisci(s, "soundcheck-pro", B.CLIENTE)
    s = sostituisci(s, "logo-soundcheck.png", "logo-bountykiller.png")
    s = sostituisci(s, "?v=ef395dfb", "?v=" + VER)
    s = re.sub(r'brand:\{name:"Sound Check Studio",slug:"soundcheck"',
               'brand:{name:"%s",slug:"%s"' % (B.NOME, B.SLUG), s, count=1)
    s = re.sub(r'categoria:"estetica"', 'categoria:"ristorante"', s, count=1)
    s = re.sub(r'attivo:"[0-9-]+"', 'attivo:"2026-12-15"', s, count=1)
    s = re.sub(r"lessico:\{listino:.*?cosaE:\"[^\"]*\"\}", (
        'lessico:{listino:"Il menu",voce:"piatto",voci:"piatti",Voce:"Piatto",Voci:"Piatti",\n'
        '           richiesta:"prenotazione",richieste:"prenotazioni",Richieste:"Prenotazioni",\n'
        '           prenota:"prenota",kpi:"incasso",esaurito:"Esaurito",esauriti:"esauriti",\n'
        '           evidenza:"La scelta del Bounty",\n'
        '           aggiunte:"Messi nella prenotazione",aggiunta:"messo nella prenotazione",\n'
        '           visto:"Visti nel reel",aperto:"Scheda aperta",flowit:"Flowit",\n'
        '           cosaE:"Una prenotazione è quando qualcuno, dal Flowit, sceglie il tavolo o la serata (e se vuole cosa mangiare) e manda giorno, ora, nome e telefono. La trovi in Agenda."}'), s, count=1, flags=re.S)
    cn = {cid: nome for cid, nome, _ in B.CATS}
    gm = ["const MENU=["]
    for cid, cnome, _ in B.CATS:
        items = [{"id": v["id"], "name": v["name"], "price": v["price"], "dur": v.get("dur", 15), "op": ""} for v in B.V if v["cat"] == cid]
        gm.append(' {id:%s,cat:%s,items:%s},' % (js(cid), js(cnome), js(items)))
    gm[-1] = gm[-1].rstrip(",")
    gm.append("];\n")
    s = blocco(s, "const MENU=[", "const PRESET_TAGS=", "\n".join(gm))
    s = riga(s, "const PRESET_TAGS=", 'const PRESET_TAGS=["Novità","Il più richiesto","Consigliato dal Bounty"];')
    s = riga(s, "const VIDEO_IDS=", "const VIDEO_IDS=" + js(B.HOME) + ";")
    s = riga(s, "const FOTO_AURA=", "const FOTO_AURA=" + js({i: "assets/img/%s.jpg?v=%s" % (i, VER) for i in ID_CON_VIDEO}) + ";")
    s = s.replace('"nome": "Sound Check Studio", "accent": "#FF4D55", "ink": "#1A0507", "brand": "#B3202A", "soft": "#EBD5D6"',
                  '"nome": "%s", "accent": "#E8432F", "ink": "#1A0805", "brand": "#8E2318", "soft": "#EFDCCB"' % B.NOME)
    ore_g = {k: v for k, v in B.ORE.items()}
    s = re.sub(r'var ORARI_DEF=\{.*?\}, POSTI=\["Sound Check"\], RUOLI=\{"Sound Check": "Staff"\};',
               lambda _m: 'var ORARI_DEF=%s, POSTI=%s, RUOLI=%s;' % (js(ore_g), js(TAVOLI), js({t: "Sala" for t in TAVOLI})), s, count=1)
    s = sostituisci(s, "Sound Check Studio", B.NOME, almeno=0)
    for a, b in [("#FF4D55", "#E8432F"), ("#FF4D5E", "#E8432F"), ("#B3202A", "#8E2318"), ("#EBD5D6", "#EFDCCB"),
                 ("#1A0507", "#1A0805"), ("rgba(255,77,85", "rgba(232,67,47"), ("rgba(179,32,42", "rgba(142,35,24")]:
        s = s.replace(a, b)
    open(os.path.join(OUT, "gestionale.html"), "w", encoding="utf8").write(s)
    return s

# ── i file ──────────────────────────────────────────────────────────────────────────────
TAVOLI = ["Tavolo %d" % i for i in range(1, 13)]   # colonne dell'agenda: 12 tavoli, da verificare col pub

def fai_file():
    for d in ["assets/video", "assets/img", "assets/flag"]:
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    for f in ["assets/fonts.css", "assets/anime.umd.min.js", "flowit-pixel.js", "assets/flag/it.png", "assets/flag/gb.png",
              "assets/flag/fr.png", "assets/flag/es.png", "assets/flag/cn.png"]:
        shutil.copy(os.path.join(SRC, f), os.path.join(OUT, f))
    # il server finto della demo (al posto dei .php di Hostinger): sta in _sorgenti
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fw-demo-server.js"), os.path.join(OUT, "assets/fw-demo-server.js"))
    p = open(os.path.join(SRC, "privacy.html"), encoding="utf8").read().replace("Sound Check Studio", B.NOME)
    open(os.path.join(OUT, "privacy.html"), "w", encoding="utf8").write(p)
    shutil.copy(os.path.join(MEDIA, "img", "logo-bianco.png"), os.path.join(OUT, "assets/img/logo-bountykiller.png"))
    for i, vid in ID_CON_VIDEO.items():
        shutil.copy(os.path.join(MEDIA, "v", vid + ".mp4"), os.path.join(OUT, "assets/video", i + ".mp4"))
        shutil.copy(os.path.join(MEDIA, "v", vid + ".jpg"), os.path.join(OUT, "assets/img", i + ".jpg"))
        shutil.copy(os.path.join(MEDIA, "v", vid + ".jpg"), os.path.join(OUT, "assets/img", "v-" + i + ".jpg"))

os.makedirs(OUT, exist_ok=True)
fai_file()
a = fai_index()
b = fai_gestionale()
for nome, s in [("index", a), ("gestionale", b)]:
    resti = sorted(set(re.findall(r".{0,30}(?:[Ss]ound ?[Cc]heck|soundcheck|Lazzeretto|Prato\b).{0,30}", s)))
    print(nome, "resti di Sound Check:", len(resti))
    for r in resti[:40]:
        print("   ", r)
