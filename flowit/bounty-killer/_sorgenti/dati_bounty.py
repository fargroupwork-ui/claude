# -*- coding: utf-8 -*-
"""I dati del Bounty Killer Pub per il motore Flowit (copia Sound Check del 13/12).
Menu e prezzi dal sito bountykillerpub.it (pagina Menu, letta il 15/12/2026), refusi corretti.
Serate dalla pagina Eventi del sito. Le traduzioni sono nostre: si sistemano col cliente."""

NOME = "Bounty Killer Pub"
NOME_CORTO = "Bounty Killer"
CLIENTE = "bountykiller-pro"
SLUG = "bountykiller"
LUOGO = "Orta Nova"
ADDR = "Viale Ferrovia, Orta Nova (FG)"
SOTTO = "Orta Nova · Pub, brace e serate"

# categorie: id, nome it, traduzioni
CATS = [
    ("serate", "Le serate", {"en": "Nights at the pub", "fr": "Les soirées", "es": "Las noches", "zh": "主题之夜"}),
    ("panini", "Panini e burger", {"en": "Burgers and sandwiches", "fr": "Burgers et sandwichs", "es": "Hamburguesas y bocadillos", "zh": "汉堡与三明治"}),
    ("carne", "Carne alla brace", {"en": "Grilled meat", "fr": "Viandes grillées", "es": "Carne a la brasa", "zh": "炭烤肉类"}),
    ("antipasti", "Antipasti", {"en": "Starters", "fr": "Entrées", "es": "Entrantes", "zh": "开胃小食"}),
    ("burrito", "Burrito", {"en": "Burritos", "fr": "Burritos", "es": "Burritos", "zh": "墨西哥卷饼"}),
    ("dolci", "Dolci", {"en": "Desserts", "fr": "Desserts", "es": "Postres", "zh": "甜点"}),
    ("bere", "Da bere", {"en": "Drinks", "fr": "À boire", "es": "Bebidas", "zh": "饮品"}),
]

# voci: id, cat, nome, prezzo, descrizione it, {lingua: (nome, descrizione)}, opzioni
# opzioni: video=<file in media/v>, chef=1 (In evidenza), spec=1 (filtro Specialità), div=1 (filtro Da dividere),
#          dur=minuti, pz2=1 (prezzo da definire)
V = []
def voce(i, cat, nome, prezzo, desc, tr, **o):
    V.append(dict(id=i, cat=cat, name=nome, price=prezzo, desc=desc, tr=tr, **o))

# ── Le serate ──────────────────────────────────────────────────────────────
voce("il-cervellone", "serate", "Il Cervellone", 0,
     "Il quiz a squadre del Bounty: telecomando in mano, domande di cultura generale, musica, cinema e sport. Una cena che diventa una sfida. Si prenota il tavolo per la squadra.",
     {"en": ("Il Cervellone, the quiz", "The Bounty’s team quiz: remote in hand, questions on general knowledge, music, film and sport. Dinner becomes a challenge. Book the table for your team."),
      "fr": ("Il Cervellone, le quiz", "Le quiz par équipes du Bounty : télécommande en main, questions de culture générale, musique, cinéma et sport. Le dîner devient un défi. Réservez la table de votre équipe."),
      "es": ("Il Cervellone, el quiz", "El quiz por equipos del Bounty: mando en mano, preguntas de cultura general, música, cine y deporte. La cena se convierte en un desafío. Reserva la mesa para tu equipo."),
      "zh": ("Il Cervellone 知识竞赛", "Bounty 的团队竞答：手握遥控器，回答常识、音乐、电影和体育题目。晚餐变成一场比赛。为你的队伍预订桌位。")},
     video="cervellone", chef=1, spec=1, dur=150)
voce("mangia-e-vinci", "serate", "Mangia e Vinci", 0,
     "Hai fame di vittoria? Metti alla prova il tuo stomaco, diventa il Re degli hot dog e vinci i premi in palio. Si prenota il posto da sfidante.",
     {"en": ("Mangia e Vinci, eat and win", "Hungry for victory? Put your stomach to the test, become the Hot Dog King and win the prizes. Book your place as a challenger."),
      "fr": ("Mangia e Vinci, manger pour gagner", "Faim de victoire ? Mettez votre estomac à l’épreuve, devenez le Roi du hot-dog et gagnez les prix. Réservez votre place de challenger."),
      "es": ("Mangia e Vinci, come y gana", "¿Hambre de victoria? Pon a prueba tu estómago, conviértete en el Rey del perrito caliente y gana los premios. Reserva tu plaza de aspirante."),
      "zh": ("Mangia e Vinci 大胃王挑战", "渴望胜利？挑战你的胃口，成为热狗之王，赢取奖品。预订你的挑战名额。")},
     video="mangia-vinci", spec=1, dur=120)
voce("partite", "serate", "Le partite sul maxischermo", 0,
     "Calcio e grandi eventi sul maxischermo, con la cena che preferisci. Prenota il tavolo davanti allo schermo.",
     {"en": ("Matches on the big screen", "Football and big events on the big screen, with the dinner you like. Book the table in front of the screen."),
      "fr": ("Les matchs sur grand écran", "Foot et grands événements sur grand écran, avec le dîner de votre choix. Réservez la table face à l’écran."),
      "es": ("Los partidos en pantalla gigante", "Fútbol y grandes eventos en pantalla gigante, con la cena que prefieras. Reserva la mesa frente a la pantalla."),
      "zh": ("大屏幕看球", "在大屏幕上看足球和重大赛事，配上你喜欢的晚餐。预订屏幕前的桌位。")},
     video="calcio", dur=120)
voce("compleanni-feste", "serate", "Compleanni e feste", 0,
     "Compleanni, feste e serate con musica dal vivo o dj set, anche in giardino. Diteci quanti siete e cosa festeggiate.",
     {"en": ("Birthdays and parties", "Birthdays, parties and nights with live music or a DJ set, in the garden too. Tell us how many you are and what you are celebrating."),
      "fr": ("Anniversaires et fêtes", "Anniversaires, fêtes et soirées avec musique live ou DJ set, aussi dans le jardin. Dites-nous combien vous êtes et ce que vous fêtez."),
      "es": ("Cumpleaños y fiestas", "Cumpleaños, fiestas y noches con música en directo o DJ set, también en el jardín. Dinos cuántos sois y qué celebráis."),
      "zh": ("生日与派对", "生日、派对，以及现场音乐或 DJ 之夜，花园里也可以。告诉我们人数和庆祝的内容。")},
     video="brindisi", div=1, dur=180)

# ── Panini e burger ────────────────────────────────────────────────────────
voce("bounty-burger", "panini", "Bounty Burger", 9.9,
     "Scottona 180 g alla griglia, bacon croccante, cheddar fuso, anelli di cipolla alla birra, salsa burger, insalata e pomodoro.",
     {"en": ("Bounty Burger", "180 g grilled heifer beef, crispy bacon, melted cheddar, beer-battered onion rings, burger sauce, lettuce and tomato."),
      "fr": ("Bounty Burger", "Génisse 180 g grillée, bacon croustillant, cheddar fondu, rondelles d’oignon à la bière, sauce burger, salade et tomate."),
      "es": ("Bounty Burger", "Ternera 180 g a la parrilla, bacon crujiente, cheddar fundido, aros de cebolla a la cerveza, salsa burger, lechuga y tomate."),
      "zh": ("Bounty 招牌汉堡", "180 克烤小母牛肉饼、脆培根、融化切达奶酪、啤酒面糊洋葱圈、汉堡酱、生菜和番茄。")},
     video="burger", chef=1, spec=1)
voce("triple-triple-triple", "panini", "Triple Triple Triple", 13.9,
     "Triplo smashburger, triplo cheddar, triplo bacon e salsa Bounty.",
     {"en": ("Triple Triple Triple", "Triple smashburger, triple cheddar, triple bacon and Bounty sauce."),
      "fr": ("Triple Triple Triple", "Triple smashburger, triple cheddar, triple bacon et sauce Bounty."),
      "es": ("Triple Triple Triple", "Triple smashburger, triple cheddar, triple bacon y salsa Bounty."),
      "zh": ("三重汉堡", "三层压饼汉堡、三层切达奶酪、三层培根，配 Bounty 酱。")},
     video="burger-griglia", spec=1)
voce("smokerysmash", "panini", "Smokerysmash", 12.5,
     "Doppio smashburger, cheddar, bacon, cipolla caramellata, cetriolini, insalata, pomodoro e salsa BBQ.",
     {"en": ("Smokerysmash", "Double smashburger, cheddar, bacon, caramelised onion, pickles, lettuce, tomato and BBQ sauce."),
      "fr": ("Smokerysmash", "Double smashburger, cheddar, bacon, oignon caramélisé, cornichons, salade, tomate et sauce BBQ."),
      "es": ("Smokerysmash", "Doble smashburger, cheddar, bacon, cebolla caramelizada, pepinillos, lechuga, tomate y salsa BBQ."),
      "zh": ("烟熏双层汉堡", "双层压饼汉堡、切达奶酪、培根、焦糖洋葱、酸黄瓜、生菜、番茄和烧烤酱。")})
voce("union-jack", "panini", "Union Jack", 12,
     "Scottona alla griglia, provola impanata, rucola, mortadella e maionese.",
     {"en": ("Union Jack", "Grilled heifer beef, breaded provola cheese, rocket, mortadella and mayonnaise."),
      "fr": ("Union Jack", "Génisse grillée, provola panée, roquette, mortadelle et mayonnaise."),
      "es": ("Union Jack", "Ternera a la parrilla, provola empanada, rúcula, mortadela y mayonesa."),
      "zh": ("Union Jack 汉堡", "烤小母牛肉饼、炸普罗沃拉奶酪、芝麻菜、意式肉肠和蛋黄酱。")},
     video="smash")
voce("bufalo-cheeseburger", "panini", "Bufalo CheeseBurger", 11,
     "Hamburger di bufalo 100% italiano, bacon affumicato, rösti di patata, cheddar, cipolla fresca, insalata, pomodoro e maionese.",
     {"en": ("Buffalo Cheeseburger", "100% Italian buffalo burger, smoked bacon, potato rösti, cheddar, fresh onion, lettuce, tomato and mayonnaise."),
      "fr": ("Cheeseburger de bufflonne", "Burger de bufflonne 100 % italien, bacon fumé, rösti de pomme de terre, cheddar, oignon frais, salade, tomate et mayonnaise."),
      "es": ("Cheeseburger de búfala", "Hamburguesa de búfala 100 % italiana, bacon ahumado, rösti de patata, cheddar, cebolla fresca, lechuga, tomate y mayonesa."),
      "zh": ("水牛芝士汉堡", "100% 意大利水牛肉饼、烟熏培根、土豆饼、切达奶酪、新鲜洋葱、生菜、番茄和蛋黄酱。")})
voce("pulledpork", "panini", "Pulledpork", 10,
     "Una valanga di pulled pork fatto in casa, cotto per ore a bassa temperatura, con insalata e salsa BBQ.",
     {"en": ("Pulled pork", "A mountain of homemade pulled pork, slow-cooked for hours, with lettuce and BBQ sauce."),
      "fr": ("Pulled pork", "Une montagne de pulled pork maison, cuit des heures à basse température, avec salade et sauce BBQ."),
      "es": ("Pulled pork", "Una montaña de pulled pork casero, cocinado durante horas a baja temperatura, con lechuga y salsa BBQ."),
      "zh": ("手撕猪肉堡", "大份自制手撕猪肉，低温慢煮数小时，配生菜和烧烤酱。")})
voce("chick-bun", "panini", "Chick & Bun", 10,
     "Hamburger di pollo croccante, bacon affumicato, pomodoro, cheddar, rösti di patata, insalata e ketchup.",
     {"en": ("Chick & Bun", "Crispy chicken burger, smoked bacon, tomato, cheddar, potato rösti, lettuce and ketchup."),
      "fr": ("Chick & Bun", "Burger de poulet croustillant, bacon fumé, tomate, cheddar, rösti de pomme de terre, salade et ketchup."),
      "es": ("Chick & Bun", "Hamburguesa de pollo crujiente, bacon ahumado, tomate, cheddar, rösti de patata, lechuga y kétchup."),
      "zh": ("脆鸡堡", "脆皮鸡肉饼、烟熏培根、番茄、切达奶酪、土豆饼、生菜和番茄酱。")})

# ── Carne alla brace ───────────────────────────────────────────────────────
voce("t-bone-steak", "carne", "T-Bone Steak", 25,
     "Pezzata boema da 500/600 g con l’osso a T tra filetto e controfiletto. Al sangue, media o ben cotta.",
     {"en": ("T-Bone Steak", "500/600 g Bohemian spotted beef with the T-bone between fillet and sirloin. Rare, medium or well done."),
      "fr": ("T-Bone Steak", "Pie rouge de Bohême de 500/600 g avec l’os en T entre filet et faux-filet. Saignant, à point ou bien cuit."),
      "es": ("T-Bone Steak", "Ternera pinta bohemia de 500/600 g con el hueso en T entre solomillo y lomo. Poco hecha, al punto o muy hecha."),
      "zh": ("T 骨牛排", "500/600 克波希米亚花牛，T 形骨两侧是菲力和西冷。可选三分、五分或全熟。")},
     video="bistecca", spec=1)
voce("bountykillermix", "carne", "BountyKillerMix", 22,
     "Per due: capocollo, burger di angus, salsiccia, würstel bavarese, arrosticini, torcinelli, verdure al forno, patatine, iceberg e pannocchie grigliate.",
     {"en": ("BountyKillerMix", "For two: capocollo, Angus burger, sausage, Bavarian frankfurter, lamb skewers, torcinelli, roast vegetables, fries, iceberg lettuce and grilled corn."),
      "fr": ("BountyKillerMix", "Pour deux : capocollo, burger d’angus, saucisse, saucisse bavaroise, brochettes, torcinelli, légumes rôtis, frites, iceberg et maïs grillé."),
      "es": ("BountyKillerMix", "Para dos: capocollo, burger de angus, salchicha, salchicha bávara, brochetas, torcinelli, verduras al horno, patatas, iceberg y mazorcas a la parrilla."),
      "zh": ("Bounty 双人烤肉拼盘", "两人份：意式猪颈肉、安格斯肉饼、香肠、巴伐利亚香肠、羊肉串、羊肠卷、烤蔬菜、薯条、生菜和烤玉米。")},
     video="grigliata", spec=1, div=1)
voce("grigliata-mista", "carne", "Grigliata Mista", 9.9,
     "Grigliata di suino: capocollo, arrosticini, salsiccia, costata e bombetta.",
     {"en": ("Mixed grill", "Pork mixed grill: capocollo, skewers, sausage, chop and bombetta."),
      "fr": ("Grillade mixte", "Grillade de porc : capocollo, brochettes, saucisse, côte et bombetta."),
      "es": ("Parrillada mixta", "Parrillada de cerdo: capocollo, brochetas, salchicha, chuleta y bombetta."),
      "zh": ("混合烤肉", "猪肉烤拼：猪颈肉、肉串、香肠、猪排和普利亚肉卷。")})
voce("bbq-pork-ribs", "carne", "BBQ Pork Ribs", 13.9,
     "500 g di costine marinate con rub americano, cotte per ore a bassa temperatura, con smoky buffalo BBQ.",
     {"en": ("BBQ Pork Ribs", "500 g of ribs marinated in an American rub, slow-cooked for hours, with smoky buffalo BBQ."),
      "fr": ("BBQ Pork Ribs", "500 g de travers marinés au rub américain, cuits des heures à basse température, avec smoky buffalo BBQ."),
      "es": ("BBQ Pork Ribs", "500 g de costillas marinadas con rub americano, cocinadas durante horas a baja temperatura, con smoky buffalo BBQ."),
      "zh": ("烧烤猪肋排", "500 克美式香料腌制肋排，低温慢烤数小时，配烟熏水牛烧烤酱。")})
voce("entrecote", "carne", "Entrecôte", 16.9,
     "Un taglio da veri cowboy, tenero e succoso, cotto alla brace.",
     {"en": ("Entrecôte", "A real cowboy cut, tender and juicy, cooked over the embers."),
      "fr": ("Entrecôte", "Une pièce de vrai cow-boy, tendre et juteuse, cuite à la braise."),
      "es": ("Entrecot", "Un corte de auténtico vaquero, tierno y jugoso, a la brasa."),
      "zh": ("肋眼牛排", "真正牛仔的部位，鲜嫩多汁，炭火烤制。")})
voce("asado-de-tira", "carne", "Asado de tira", 16.9,
     "Carne tenera e succosa, dal gusto equilibrato.",
     {"en": ("Asado de tira", "Tender, juicy beef with a balanced flavour."),
      "fr": ("Asado de tira", "Viande tendre et juteuse, au goût équilibré."),
      "es": ("Asado de tira", "Carne tierna y jugosa, de sabor equilibrado."),
      "zh": ("阿根廷烤牛肋条", "肉质鲜嫩多汁，味道均衡。")})
voce("tagliata-black-angus", "carne", "Tagliata Black Angus USA", 28,
     "Famosa per la marezzatura: morbida, succosa, dal sapore deciso.",
     {"en": ("US Black Angus tagliata", "Famous for its marbling: soft, juicy, full of flavour."),
      "fr": ("Tagliata Black Angus USA", "Réputée pour son persillé : tendre, juteuse, au goût prononcé."),
      "es": ("Tagliata Black Angus USA", "Famosa por su marmoleo: tierna, jugosa, de sabor intenso."),
      "zh": ("美国黑安格斯切片牛排", "以大理石纹著称：柔软多汁，风味浓郁。")})
voce("pork-shank", "carne", "Pork Shank", 14,
     "Stinco di maiale alla bavarese con patate al forno, insalata e bretzel.",
     {"en": ("Pork Shank", "Bavarian-style pork knuckle with roast potatoes, salad and a pretzel."),
      "fr": ("Jarret de porc", "Jarret de porc à la bavaroise avec pommes de terre au four, salade et bretzel."),
      "es": ("Codillo de cerdo", "Codillo de cerdo a la bávara con patatas al horno, ensalada y bretzel."),
      "zh": ("巴伐利亚烤猪肘", "巴伐利亚式猪肘，配烤土豆、沙拉和德式碱水面包。")})

# ── Antipasti ──────────────────────────────────────────────────────────────
voce("bacon-cheese-potatoes", "antipasti", "Bacon Cheese Potatoes", 6,
     "Patatine fritte dorate e croccanti, coriandoli di bacon e cheddar fuso.",
     {"en": ("Bacon Cheese Potatoes", "Golden crispy fries, bacon bits and melted cheddar."),
      "fr": ("Bacon Cheese Potatoes", "Frites dorées et croustillantes, éclats de bacon et cheddar fondu."),
      "es": ("Bacon Cheese Potatoes", "Patatas fritas doradas y crujientes, trocitos de bacon y cheddar fundido."),
      "zh": ("培根芝士薯条", "金黄酥脆的薯条，撒上培根碎和融化的切达奶酪。")},
     video="patatine")
voce("mega-mix", "antipasti", "Mega Mix", 12,
     "Per due: onion ring, sovracosce di pollo, gouda ring, cabra queso, mini croquetas, philadelphia snack e croquetas di jamón serrano.",
     {"en": ("Mega Mix", "For two: onion rings, chicken thighs, gouda rings, cabra queso, mini croquetas, Philadelphia bites and serrano ham croquetas."),
      "fr": ("Mega Mix", "Pour deux : onion rings, hauts de cuisse de poulet, gouda rings, cabra queso, mini croquetas, bouchées Philadelphia et croquetas au jambon serrano."),
      "es": ("Mega Mix", "Para dos: aros de cebolla, contramuslos de pollo, gouda rings, cabra queso, mini croquetas, bocaditos de Philadelphia y croquetas de jamón serrano."),
      "zh": ("超级小食拼盘", "两人份：洋葱圈、鸡腿肉、高达奶酪圈、山羊奶酪、迷你可乐饼、费城奶酪小食和塞拉诺火腿可乐饼。")},
     div=1)
voce("mex-mix", "antipasti", "Mex Mix", 7,
     "Per due: nachos cheese bites, red hot jalapeño, crunchy jalapeño cheddar, philadelphia snack e una pioggia di patatine.",
     {"en": ("Mex Mix", "For two: nachos cheese bites, red hot jalapeños, crunchy jalapeño cheddar, Philadelphia bites and a shower of fries."),
      "fr": ("Mex Mix", "Pour deux : nachos cheese bites, jalapeños piquants, jalapeño cheddar croustillant, bouchées Philadelphia et une pluie de frites."),
      "es": ("Mex Mix", "Para dos: nachos cheese bites, jalapeños picantes, jalapeño cheddar crujiente, bocaditos de Philadelphia y una lluvia de patatas."),
      "zh": ("墨西哥小食拼盘", "两人份：芝士玉米片球、辣味墨西哥辣椒、脆皮辣椒切达、费城奶酪小食和满满的薯条。")},
     div=1)
voce("secchio-del-kentucky", "antipasti", "Secchio del Kentucky", 10,
     "Sovracosce, pop corn e filetti di pollo con panatura leggermente speziata, patatine e salsa Bounty.",
     {"en": ("Kentucky bucket", "Chicken thighs, popcorn chicken and fillets in a lightly spiced crumb, fries and Bounty sauce."),
      "fr": ("Seau du Kentucky", "Hauts de cuisse, pop-corn et filets de poulet en panure légèrement épicée, frites et sauce Bounty."),
      "es": ("Cubo de Kentucky", "Contramuslos, palomitas y filetes de pollo con empanado ligeramente especiado, patatas y salsa Bounty."),
      "zh": ("肯塔基炸鸡桶", "微辣裹粉的鸡腿肉、鸡米花和鸡柳，配薯条和 Bounty 酱。")},
     div=1)
voce("buffalo-chicken-wings", "antipasti", "Buffalo Chicken Wings", 4.5,
     "5 ali di pollo con la marinatura «buffalo», leggermente piccante.",
     {"en": ("Buffalo Chicken Wings", "5 chicken wings in a mildly spicy buffalo marinade."),
      "fr": ("Buffalo Chicken Wings", "5 ailes de poulet à la marinade buffalo, légèrement piquante."),
      "es": ("Buffalo Chicken Wings", "5 alitas de pollo con marinada buffalo, ligeramente picante."),
      "zh": ("水牛城辣鸡翅", "5 只鸡翅，微辣水牛城腌料。")})
voce("bbq-honey-stripes", "antipasti", "BBQ & Honey Stripes", 4.5,
     "7 striscioline di pollo con panatura croccante, salsa BBQ e miele.",
     {"en": ("BBQ & Honey Stripes", "7 crispy-coated chicken strips with BBQ sauce and honey."),
      "fr": ("BBQ & Honey Stripes", "7 aiguillettes de poulet croustillantes, sauce BBQ et miel."),
      "es": ("BBQ & Honey Stripes", "7 tiras de pollo con empanado crujiente, salsa BBQ y miel."),
      "zh": ("蜂蜜烧烤鸡柳", "7 条脆皮鸡柳，配烧烤酱和蜂蜜。")})
voce("onion-rings", "antipasti", "Beer Battered Onion Rings", 4,
     "7 anelli di cipolla in pastella alla birra, fragranti fuori e morbidi dentro.",
     {"en": ("Beer-battered onion rings", "7 onion rings in beer batter, crisp outside and soft inside."),
      "fr": ("Onion rings à la bière", "7 rondelles d’oignon en pâte à la bière, croustillantes dehors et fondantes dedans."),
      "es": ("Aros de cebolla a la cerveza", "7 aros de cebolla en tempura de cerveza, crujientes por fuera y tiernos por dentro."),
      "zh": ("啤酒面糊洋葱圈", "7 个啤酒面糊洋葱圈，外酥里嫩。")})

# ── Burrito ────────────────────────────────────────────────────────────────
voce("chicken-killer", "burrito", "Chicken Killer", 10,
     "Maxi burrito grigliato con straccetti di pollo, scamorza affumicata, insalata e salsa baconnaise.",
     {"en": ("Chicken Killer", "Grilled maxi burrito with chicken strips, smoked scamorza, lettuce and baconnaise."),
      "fr": ("Chicken Killer", "Maxi burrito grillé aux émincés de poulet, scamorza fumée, salade et sauce baconnaise."),
      "es": ("Chicken Killer", "Maxi burrito a la plancha con tiras de pollo, scamorza ahumada, lechuga y salsa baconnaise."),
      "zh": ("Chicken Killer 卷饼", "烤制大卷饼，鸡肉条、烟熏斯卡莫扎奶酪、生菜和培根蛋黄酱。")},
     video="burrito")
voce("big-texan", "burrito", "Big Texan", 12,
     "Super burrito con würstel, chili con carne, cipolla fresca, cetriolini in agrodolce e senape.",
     {"en": ("Big Texan", "Super burrito with frankfurter, chili con carne, fresh onion, sweet-and-sour pickles and mustard."),
      "fr": ("Big Texan", "Super burrito avec saucisse, chili con carne, oignon frais, cornichons aigres-doux et moutarde."),
      "es": ("Big Texan", "Súper burrito con salchicha, chili con carne, cebolla fresca, pepinillos agridulces y mostaza."),
      "zh": ("Big Texan 卷饼", "超大卷饼，香肠、辣肉酱、新鲜洋葱、酸甜黄瓜和芥末。")})
voce("mexicano", "burrito", "Mexicano", 10,
     "Maxi burrito grigliato con chili con carne, insalata, pomodori maturi e sour cream.",
     {"en": ("Mexicano", "Grilled maxi burrito with chili con carne, lettuce, ripe tomatoes and sour cream."),
      "fr": ("Mexicano", "Maxi burrito grillé au chili con carne, salade, tomates mûres et crème aigre."),
      "es": ("Mexicano", "Maxi burrito a la plancha con chili con carne, lechuga, tomates maduros y nata agria."),
      "zh": ("墨西哥风味卷饼", "烤制大卷饼，辣肉酱、生菜、熟番茄和酸奶油。")})

# ── Dolci ──────────────────────────────────────────────────────────────────
voce("churros", "dolci", "Churros", 5,
     "Churros caldi da intingere.",
     {"en": ("Churros", "Warm churros for dipping."), "fr": ("Churros", "Churros chauds à tremper."),
      "es": ("Churros", "Churros calientes para mojar."), "zh": ("吉事果", "热乎乎的吉事果，蘸着吃。")},
     video="churros")
voce("brownie", "dolci", "Brownie", 6, "Il brownie al cioccolato del Bounty.",
     {"en": ("Brownie", "The Bounty’s chocolate brownie."), "fr": ("Brownie", "Le brownie au chocolat du Bounty."),
      "es": ("Brownie", "El brownie de chocolate del Bounty."), "zh": ("布朗尼", "Bounty 的巧克力布朗尼。")})
voce("burro-di-arachidi", "dolci", "Burro di Arachidi", 6, "Il dolce al burro di arachidi.",
     {"en": ("Peanut butter", "The peanut butter dessert."), "fr": ("Beurre de cacahuète", "Le dessert au beurre de cacahuète."),
      "es": ("Mantequilla de cacahuete", "El postre de mantequilla de cacahuete."), "zh": ("花生酱甜点", "花生酱口味的甜点。")})
voce("molten-chocolate", "dolci", "Molten Chocolate", 6, "Tortino al cioccolato dal cuore fuso.",
     {"en": ("Molten Chocolate", "Chocolate cake with a molten centre."), "fr": ("Molten Chocolate", "Moelleux au chocolat au cœur coulant."),
      "es": ("Molten Chocolate", "Coulant de chocolate con corazón fundido."), "zh": ("熔岩巧克力蛋糕", "流心巧克力小蛋糕。")})
voce("tiramisu", "dolci", "Tiramisù", 5, "Il classico al cucchiaio.",
     {"en": ("Tiramisù", "The classic spoon dessert."), "fr": ("Tiramisù", "Le grand classique à la cuillère."),
      "es": ("Tiramisú", "El clásico de cuchara."), "zh": ("提拉米苏", "经典意式甜点。")})
voce("waffle", "dolci", "Waffle", 6, "Waffle caldo.",
     {"en": ("Waffle", "Warm waffle."), "fr": ("Gaufre", "Gaufre chaude."), "es": ("Gofre", "Gofre caliente."), "zh": ("华夫饼", "热华夫饼。")})

# ── Da bere ────────────────────────────────────────────────────────────────
voce("birre-alla-spina", "bere", "Birre alla spina", 0,
     "Le birre del bancone, sempre fresche. La lista di stasera la chiedi in sala.",
     {"en": ("Draught beers", "The beers on tap, always fresh. Ask in the pub for tonight’s list."),
      "fr": ("Bières pression", "Les bières du comptoir, toujours fraîches. Demandez la liste du soir en salle."),
      "es": ("Cervezas de barril", "Las cervezas de barra, siempre frescas. Pide la lista de esta noche en sala."),
      "zh": ("生啤", "吧台现打啤酒，始终新鲜。今晚的酒单请在店内询问。")},
     video="birra", pz2=1)

# in home, nell'ordine del feed: solo le voci con il video
HOME = ["bounty-burger", "il-cervellone", "t-bone-steak", "triple-triple-triple", "mangia-e-vinci",
        "bountykillermix", "partite", "chicken-killer", "bacon-cheese-potatoes",
        "union-jack", "compleanni-feste", "churros", "birre-alla-spina"]
BEST = ["bounty-burger", "il-cervellone", "t-bone-steak", "mangia-e-vinci"]

# orari: da verificare col pub (il sito dice «dalla prima colazione alla cena»).
# Si prenota la sera, tutti i giorni, 30 tavoli.
ORE = {"anticipo_min": 60, "dow": {str(d): [["19:00", "24:00"]] for d in range(1, 8)},
       "durata_default": 90, "orizzonte_giorni": 60, "passo": 30, "postazioni": 12}
ORARI_TESTO = {"it": "Tutti i giorni 19:00–24:00", "en": "Every day 19:00–24:00", "fr": "Tous les jours 19:00–24:00",
               "es": "Todos los días 19:00–24:00", "zh": "每天 19:00–24:00"}
