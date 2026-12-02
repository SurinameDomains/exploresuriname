"""Suriname Radio (Live > Radio), added 1 Dec 2026.

One page, radio.html (clean URL /radio): every Surinamese FM station with a public online stream that
plays in a browser, in one player. Nothing is hosted or proxied by us: the <audio> element plays each
station's own stream URL (HTTPS only, the site is HTTPS).

Stream list: checked 1 Dec 2026 against fm.sr (the SuriLive directory), onlineradiobox, radio-browser and
the stations' own sites (Apintie, Rapar/dbsuriname, Garuda, Trishul, Pipel, Shalom). Every URL loaded in
Chrome on exploresuriname.com. kbps = the stream's icy-br header (used for the "MB per hour" line).
Re-check the list every 3 months: `python radio_pages.py --check` prints HTTP status per stream.
Left out on 1 Dec 2026: Ek Sitara 90.1 (stream 502), Radio Radika 98.3 and Sky Radio (no working stream
found), online-only stations, Rotterdam/Amsterdam stations.

All words are baked in per language with data-l10n / data-l10n-group (resolved by build_i18n.apply_l10n);
nothing goes through translations.json. JS words live in I18N below (6 languages, hand-written).
Everything this module needs from generate.py comes in through `ctx`: PAGE_HEAD, nav_html, footer_html, SITE_URL.
"""
import html as _html
import json as _json

LANGS = ("en", "nl", "es", "zh", "fr", "pt")
IN_LANG = {"en": "en", "nl": "nl", "es": "es", "zh": "zh-Hans", "fr": "fr", "pt": "pt-BR"}


def esc(s):
    return _html.escape(str(s), quote=True)


def _nb(s):
    """French: no-break space before : ; ? !"""
    for ch in ":;?!":
        s = s.replace(" " + ch, " " + ch)
    return s


def _fr(d):
    if isinstance(d, dict) and isinstance(d.get("fr"), str):
        d = dict(d)
        d["fr"] = _nb(d["fr"])
    return d


def _lj(d):
    return esc(_json.dumps({k: v for k, v in d.items() if k != "en" and v}, ensure_ascii=False))


def tx(d, tag="span", cls="", extra=""):
    d = _fr(d)
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} translate="no" data-l10n="{_lj(d)}">{esc(d["en"])}</{tag}>'


def group_block(per_lang, tag="div", cls=""):
    c = f' class="{cls}"' if cls else ""
    kids = "".join(
        f'<div data-l10n-lang="{lg}"{"" if lg == "en" else " hidden"}>{per_lang[lg]}</div>'
        for lg in LANGS if per_lang.get(lg))
    return f'<{tag}{c} translate="no" data-l10n-group>{kids}</{tag}>'


def L(en, nl, es, zh, fr, pt):
    return {"en": en, "nl": nl, "es": es, "zh": zh, "fr": fr, "pt": pt}


# ── Stations (ordered by frequency) ─────────────────────────────────────────
# id, name, fm, also (other FM frequencies), slogan (station's own words, never translated),
# about (translated key in ABOUT), tags (filter groups), kbps, stream, site
STATIONS = [
    dict(id="radio10", name="Radio 10 Magic FM", fm="88.1", also="88.7, 103.7", kbps=96,
         stream="https://s5.radio.co/s85a633f73/listen", site="https://www.radio10.sr/"),
    dict(id="amorfm", name="AmorFM", fm="88.5", about="amor", kbps=192,
         stream="https://amorfm_192.streampartner.nl/stream"),
    dict(id="trendingfm", name="Trending FM", fm="89.3", slogan="Radio Top 40", kbps=160,
         stream="https://skurebce.beheerstream.nl/8144/stream", site="https://www.trendingfm893.sr/"),
    dict(id="rp", name="Radio Paramaribo (RP)", fm="89.7", slogan="The Hot One", about="rapar", kbps=128,
         stream="https://streams.radiomast.io/2ce0ffa5-dd88-491e-9f9f-925a7ce36b13",
         site="https://www.dbsuriname.com/radio/"),
    dict(id="trishul", name="Radio Trishul", fm="90.5", tags=("hindi",), kbps=320,
         stream="https://rs.suricloud.com/radio/8050/radio.mp3", site="https://radiotrishul.com/"),
    dict(id="rapar", name="Radio Rapar (ACME)", fm="91.3", about="rapar", tags=("hindi",), kbps=128,
         stream="https://streams.radiomast.io/d7e8093b-6a7e-4442-a096-37f259cb7092",
         site="https://www.dbsuriname.com/radio/"),
    dict(id="lim", name="LIM FM", fm="91.7", slogan="Let's Improve Media", kbps=192,
         stream="https://marte.trusdev.com:8002/radio"),
    dict(id="boskopu", name="Radio Boskopu", fm="93.5", about="boskopu", kbps=128,
         stream="https://stream.zeno.fm/wwgta3fqsfhvv", site="https://boskopu.wixsite.com/radio"),
    dict(id="pipel", name="Pipel FM", fm="94.1", also="102.7", slogan="De stem van het volk", kbps=128,
         stream="https://rs.suricloud.com/radio/8010/radio.mp3", site="https://pipel.sr/"),
    dict(id="shalom", name="Radio Shalom", fm="94.5", tags=("faith",), kbps=128,
         stream="https://worldstreaminglive.com/proxy/radioshalom/stream", site="https://shalomsuriname.com/"),
    dict(id="pertjajah", name="Radio Pertjajah", fm="95.3", slogan="De Sociale Kracht", tags=("java",), kbps=128,
         stream="https://pl2024.radioca.st/;"),
    dict(id="immanuel", name="Radio Immanuel", fm="95.9", slogan="The Station That Touches Your Heart",
         tags=("faith",), kbps=96, stream="https://surilive.com/8030/stream", site="https://immanuel.sr/"),
    dict(id="srs", name="Radio SRS", fm="96.3", slogan="Stichting Radio-omroep Suriname", about="srs", kbps=96,
         stream="https://surilive.com/8060/stream", site="https://radiosrs.sr/"),
    dict(id="apintie", name="Radio Apintie", fm="97.1", slogan="The Happy Station", about="apintie", kbps=64,
         stream="https://surilive.com/8000/stream", site="https://www.apintie.sr/"),
    dict(id="lpm", name="Rádio LPM", fm="97.5", about="lpm", kbps=96,
         stream="https://surilive.com/8050/stream", site="https://radiolpm.com/"),
    dict(id="radio9", name="Radio 9", fm="98.9", slogan="The Soundwave of Suriname", kbps=320,
         stream="https://rs.suricloud.com/radio/8060/radio.mp3"),
    dict(id="sangeetmala", name="Radio Sangeetmala", fm="99.3", tags=("hindi",), kbps=128,
         stream="https://rs.suricloud.com/radio/8030/radio.mp3", site="https://sgmsuriname.com/"),
    dict(id="asosye", name="Radio Asosye", fm="99.7", slogan="A Fiiman Radio", kbps=96,
         stream="https://beta.surilive.com/asosye/stream"),
    dict(id="sunrise", name="Sunrise FM", fm="100.1", slogan="Dagelijkse zonnestralen", tags=("hindi",), kbps=96,
         stream="https://www.sunrisefmsuriname.cloud/listen/sunrisefm/stream",
         site="https://www.sunrisefmsuriname.com/"),
    dict(id="ishara", name="Radio Ishara", fm="100.7", tags=("hindi", "nickerie"), kbps=192,
         stream="https://a8.asurahosting.com:7030/radio.mp3"),
    dict(id="abc", name="Radio ABC", fm="101.7", slogan="The Love Station", about="abc", kbps=64,
         stream="https://surilive.com/8020/stream", site="https://abcsuriname.com/"),
    dict(id="color", name="Color Radio", fm="102.5", slogan="Music 1st", kbps=64,
         stream="https://surilive.com/8070/stream"),
    dict(id="b104", name="B104 Smooth FM", fm="104.1", about="sccn", kbps=128,
         stream="https://video1.getstreamhosting.com:8340/stream", site="https://www.sccn.tv/"),
    dict(id="koyeba", name="Radio Koyeba", fm="104.9", kbps=64,
         stream="https://beta.surilive.com/8260/stream"),
    dict(id="rasonic", name="Rasonic Radio", fm="105.3", tags=("hindi", "nickerie"), kbps=128,
         stream="https://stream.zeno.fm/6etys88fup8uv"),
    dict(id="garuda", name="Radio Garuda", fm="105.7", about="garuda", tags=("java",), kbps=96,
         stream="https://a3.asurahosting.com/listen/radio_garuda_suriname/radio.mp3",
         site="https://rtv-garudasuriname.com/"),
    dict(id="nio", name="NIO FM", fm="107.5", slogan="Nieuwe Interactieve Omroep", kbps=128,
         stream="https://niofm.beheerstream.nl:8060/;", site="https://nio.sr/"),
]

ABOUT = {
    "amor": L("On air in Suriname and The Hague", "Te horen in Suriname en Den Haag",
              "Se emite en Surinam y La Haya", "在苏里南和海牙播出", "Diffusée au Suriname et à La Haye",
              "No ar no Suriname e em Haia"),
    "rapar": L("Part of the Rapar Broadcasting Network", "Onderdeel van Rapar Broadcasting Network",
               "Parte de Rapar Broadcasting Network", "隶属 Rapar Broadcasting Network",
               "Fait partie de Rapar Broadcasting Network", "Parte da Rapar Broadcasting Network"),
    "boskopu": L("Public radio since 1989", "Publieke radio sinds 1989", "Radio pública desde 1989",
                 "自 1989 年起的公共电台", "Radio publique depuis 1989", "Rádio pública desde 1989"),
    "srs": L("On air since 1965", "In de lucht sinds 1965", "Al aire desde 1965", "1965 年开播",
             "À l’antenne depuis 1965", "No ar desde 1965"),
    "apintie": L("On air for over 60 years", "Al meer dan 60 jaar in de lucht", "Al aire desde hace más de 60 años",
                 "播出已逾 60 年", "À l’antenne depuis plus de 60 ans", "No ar há mais de 60 anos"),
    "lpm": L("For the Brazilian community, in Portuguese", "Voor de Braziliaanse gemeenschap, in het Portugees",
             "Para la comunidad brasileña, en portugués", "面向巴西社区，葡萄牙语播出",
             "Pour la communauté brésilienne, en portugais", "Para a comunidade brasileira, em português"),
    "abc": L("Ampie's Broadcasting Corporation", "Ampie's Broadcasting Corporation", "Ampie's Broadcasting Corporation",
             "Ampie's Broadcasting Corporation", "Ampie's Broadcasting Corporation", "Ampie's Broadcasting Corporation"),
    "sccn": L("Suriname Cable & Communications Network", "Suriname Cable & Communications Network",
              "Suriname Cable & Communications Network", "Suriname Cable & Communications Network",
              "Suriname Cable & Communications Network", "Suriname Cable & Communications Network"),
    "garuda": L("The first Javanese medium in Suriname", "Het eerste Javaanse medium in Suriname",
                "El primer medio javanés de Surinam", "苏里南第一家爪哇语媒体",
                "Le premier média javanais du Suriname", "O primeiro veículo javanês do Suriname"),
}

TAGS = {
    "hindi": L("Hindostani", "Hindostaans", "Hindustaní", "印度斯坦裔", "Hindoustani", "Hindustani"),
    "java": L("Javanese", "Javaans", "Javanés", "爪哇", "Javanais", "Javanês"),
    "faith": L("Christian", "Christelijk", "Cristiana", "基督教", "Chrétienne", "Cristã"),
    "nickerie": L("Nickerie", "Nickerie", "Nickerie", "尼克里", "Nickerie", "Nickerie"),
}
TAG_ORDER = ("hindi", "java", "faith", "nickerie")

U = {
    "title": L("Suriname Radio Live: Listen to {n} FM Stations Online",
               "Surinaamse radio live: luister online naar {n} FM-zenders",
               "Radio de Surinam en vivo: {n} emisoras FM en línea",
               "苏里南电台直播：在线收听 {n} 个调频电台",
               "Radio du Suriname en direct : {n} stations FM en ligne",
               "Rádio do Suriname ao vivo: {n} estações FM online"),
    "desc": L("Listen live to {n} Surinamese radio stations in one player: Radio 10, Apintie, ABC, SRS, Boskopu, "
              "Rapar, Garuda, Trishul and more. Free, no app needed.",
              "Luister live naar {n} Surinaamse radiozenders in één speler: Radio 10, Apintie, ABC, SRS, Boskopu, "
              "Rapar, Garuda, Trishul en meer. Gratis, zonder app.",
              "Escuche en vivo {n} emisoras de Surinam en un solo reproductor: Radio 10, Apintie, ABC, SRS, "
              "Boskopu, Rapar, Garuda, Trishul y más. Gratis, sin app.",
              "在一个播放器里直播收听 {n} 个苏里南电台：Radio 10、Apintie、ABC、SRS、Boskopu、Rapar、Garuda、"
              "Trishul 等。免费，无需安装应用。",
              "Écoutez en direct {n} radios du Suriname dans un seul lecteur : Radio 10, Apintie, ABC, SRS, "
              "Boskopu, Rapar, Garuda, Trishul et d’autres. Gratuit, sans appli.",
              "Ouça ao vivo {n} rádios do Suriname em um só player: Radio 10, Apintie, ABC, SRS, Boskopu, "
              "Rapar, Garuda, Trishul e mais. Grátis, sem aplicativo."),
    "home": L("Home", "Home", "Inicio", "首页", "Accueil", "Início"),
    "back": L("← Back to Home", "← Terug naar home", "← Volver al inicio", "← 返回首页", "← Retour à l’accueil",
              "← Voltar para o início"),
    "kicker": L("Live radio", "Live radio", "Radio en vivo", "电台直播", "Radio en direct", "Rádio ao vivo"),
    "h1": L("Suriname Radio", "Surinaamse radio", "Radio de Surinam", "苏里南电台", "Radio du Suriname",
            "Rádio do Suriname"),
    "sub": L("Every Surinamese FM station that streams online, in one player. Tap a station to listen.",
             "Alle Surinaamse FM-zenders die online uitzenden, in één speler. Tik op een zender om te luisteren.",
             "Todas las emisoras FM de Surinam que transmiten en línea, en un solo reproductor. Toque una emisora "
             "para escuchar.",
             "所有在线直播的苏里南调频电台，集中在一个播放器里。点按电台即可收听。",
             "Toutes les stations FM du Suriname qui diffusent en ligne, dans un seul lecteur. Touchez une station "
             "pour l’écouter.",
             "Todas as estações FM do Suriname que transmitem online, em um só player. Toque em uma estação para "
             "ouvir."),
    "all": L("All", "Alle", "Todas", "全部", "Toutes", "Todas"),
    "fav": L("Favourites", "Favorieten", "Favoritas", "收藏", "Favorites", "Favoritas"),
    "filter": L("Filter stations", "Zenders filteren", "Filtrar emisoras", "筛选电台", "Filtrer les stations",
                "Filtrar estações"),
    "also": L("Also on", "Ook op", "También en", "另有", "Aussi sur", "Também em"),
    "site": L("Website", "Website", "Sitio web", "网站", "Site web", "Site"),
    "idle": L("Pick a station to start listening", "Kies een zender om te luisteren", "Elija una emisora para escuchar",
              "选择一个电台开始收听", "Choisissez une station pour écouter", "Escolha uma estação para ouvir"),
    "noFav": L("No favourites yet. Tap the star on a station to keep it here.",
               "Nog geen favorieten. Tik op de ster bij een zender om hem hier te bewaren.",
               "Aún no hay favoritas. Toque la estrella de una emisora para guardarla aquí.",
               "还没有收藏。点按电台上的星标即可收藏到这里。",
               "Pas encore de favorites. Touchez l’étoile d’une station pour la garder ici.",
               "Ainda não há favoritas. Toque na estrela de uma estação para guardá-la aqui."),
    "player": L("Radio player", "Radiospeler", "Reproductor de radio", "电台播放器", "Lecteur radio", "Player de rádio"),
    "prev": L("Previous station", "Vorige zender", "Emisora anterior", "上一个电台", "Station précédente",
              "Estação anterior"),
    "next": L("Next station", "Volgende zender", "Emisora siguiente", "下一个电台", "Station suivante",
              "Próxima estação"),
    "vol": L("Volume", "Volume", "Volumen", "音量", "Volume", "Volume"),
    "noscript": L("Turn on JavaScript to play the stations.", "Zet JavaScript aan om de zenders af te spelen.",
                  "Active JavaScript para reproducir las emisoras.", "请启用 JavaScript 以播放电台。",
                  "Activez JavaScript pour écouter les stations.", "Ative o JavaScript para tocar as estações."),
    "h_info": L("Good to know", "Goed om te weten", "Conviene saber", "须知", "Bon à savoir", "Bom saber"),
    "h_faq": L("Frequently asked questions", "Veelgestelde vragen", "Preguntas frecuentes", "常见问题",
               "Questions fréquentes", "Perguntas frequentes"),
    "more": L("More live tools", "Meer live", "Más en vivo", "更多实时工具", "Plus en direct", "Mais ao vivo"),
}

INFO = {
    "en": [("Straight from the stations",
            "The audio comes directly from each station's own stream. Explore Suriname does not host or record anything."),
           ("Listen with the screen off",
            "On most phones the radio keeps playing when you lock the screen, as long as this page stays open. "
            "You can stop it from the lock screen."),
           ("Station missing?",
            "This page lists every Surinamese FM station we found with a stream that plays in a browser. "
            "Know one we missed? {contact}")],
    "nl": [("Rechtstreeks van de zenders",
            "Het geluid komt rechtstreeks uit de eigen stream van elke zender. Explore Suriname host of neemt niets op."),
           ("Luisteren met het scherm uit",
            "Op de meeste telefoons blijft de radio spelen als je het scherm vergrendelt, zolang deze pagina open blijft. "
            "Je kunt hem stoppen vanaf het vergrendelscherm."),
           ("Zender gemist?",
            "Op deze pagina staan alle Surinaamse FM-zenders die we vonden met een stream die in een browser speelt. "
            "Ken je er een die ontbreekt? {contact}")],
    "es": [("Directo de las emisoras",
            "El audio llega directamente de la transmisión de cada emisora. Explore Suriname no aloja ni graba nada."),
           ("Escuchar con la pantalla apagada",
            "En la mayoría de los teléfonos la radio sigue sonando al bloquear la pantalla, mientras esta página "
            "siga abierta. Puede detenerla desde la pantalla de bloqueo."),
           ("¿Falta una emisora?",
            "Esta página reúne todas las emisoras FM de Surinam que encontramos con una transmisión que funciona en "
            "un navegador. ¿Conoce alguna que falte? {contact}")],
    "zh": [("直接来自电台",
            "音频直接来自各电台自己的直播流。Explore Suriname 不托管也不录制任何内容。"),
           ("锁屏也能收听",
            "在大多数手机上，只要本页保持打开，锁屏后电台会继续播放。您可以在锁屏界面停止播放。"),
           ("缺少某个电台？",
            "本页列出了我们找到的、直播流可在浏览器中播放的所有苏里南调频电台。知道我们漏掉的电台？{contact}")],
    "fr": [("Directement des stations",
            "Le son vient directement du flux de chaque station. Explore Suriname n’héberge ni n’enregistre rien."),
           ("Écouter écran éteint",
            "Sur la plupart des téléphones, la radio continue quand vous verrouillez l’écran, tant que cette page "
            "reste ouverte. Vous pouvez l’arrêter depuis l’écran de verrouillage."),
           ("Une station manque ?",
            "Cette page réunit toutes les stations FM du Suriname que nous avons trouvées avec un flux qui fonctionne "
            "dans un navigateur. Vous en connaissez une autre ? {contact}")],
    "pt": [("Direto das estações",
            "O áudio vem direto da transmissão de cada estação. O Explore Suriname não hospeda nem grava nada."),
           ("Ouça com a tela desligada",
            "Na maioria dos celulares, o rádio continua tocando quando você bloqueia a tela, desde que esta página "
            "fique aberta. Você pode parar pela tela de bloqueio."),
           ("Falta uma estação?",
            "Esta página reúne todas as estações FM do Suriname que encontramos com uma transmissão que toca no "
            "navegador. Conhece alguma que ficou de fora? {contact}")],
}
CONTACT = L("Let us know.", "Laat het ons weten.", "Avísenos.", "请告诉我们。", "Dites-le-nous.", "Avise-nos.")

FAQ = {
    "en": [("How can I listen to Surinamese radio online?",
            "Tap a station on this page and it starts playing in your browser. You need no app and no account. "
            "The player remembers your favourite stations and the last station you listened to."),
           ("Can I listen from outside Suriname?",
            "Yes. The streams are not limited to Suriname, so you can follow Surinamese radio from the Netherlands, "
            "the United States or anywhere else."),
           ("How much mobile data does live radio use?",
            "Between about 30 and 145 MB per hour, depending on the quality of the station's stream. The player "
            "shows the figure for the station you are listening to."),
           ("Why is a station missing or not playing?",
            "This page lists the Surinamese FM stations with a public online stream that works in a browser. When "
            "a station's stream is down, it cannot play here either. Is a station missing? Let us know through "
            "the contact page.")],
    "nl": [("Hoe luister ik online naar Surinaamse radio?",
            "Tik op een zender op deze pagina en hij begint te spelen in je browser. Je hebt geen app en geen "
            "account nodig. De speler onthoudt je favoriete zenders en de zender waar je het laatst naar luisterde."),
           ("Kan ik ook buiten Suriname luisteren?",
            "Ja. De streams zijn niet beperkt tot Suriname, dus je kunt Surinaamse radio volgen vanuit Nederland, "
            "de Verenigde Staten of waar dan ook."),
           ("Hoeveel mobiele data gebruikt live radio?",
            "Tussen ongeveer 30 en 145 MB per uur, afhankelijk van de kwaliteit van de stream van de zender. De "
            "speler toont het getal voor de zender waar je naar luistert."),
           ("Waarom ontbreekt een zender of speelt hij niet?",
            "Op deze pagina staan de Surinaamse FM-zenders met een openbare online stream die in een browser werkt. "
            "Als de stream van een zender uitvalt, speelt hij hier ook niet. Mis je een zender? Laat het ons weten "
            "via de contactpagina.")],
    "es": [("¿Cómo escuchar radio de Surinam en línea?",
            "Toque una emisora en esta página y empezará a sonar en su navegador. No necesita ninguna aplicación ni "
            "cuenta. El reproductor guarda sus emisoras favoritas y la última que escuchó."),
           ("¿Puedo escuchar desde fuera de Surinam?",
            "Sí. Las transmisiones no están limitadas a Surinam, así que puede seguir la radio surinamesa desde los "
            "Países Bajos, Estados Unidos o cualquier otro lugar."),
           ("¿Cuántos datos móviles consume la radio en vivo?",
            "Entre unos 30 y 145 MB por hora, según la calidad de la transmisión de la emisora. El reproductor "
            "muestra la cifra de la emisora que está escuchando."),
           ("¿Por qué falta una emisora o no suena?",
            "Esta página reúne las emisoras FM de Surinam con una transmisión pública en línea que funciona en un "
            "navegador. Si la transmisión de una emisora no está disponible, tampoco sonará aquí. ¿Falta alguna "
            "emisora? Avísenos desde la página de contacto.")],
    "zh": [("如何在线收听苏里南电台？",
            "在本页点按一个电台，即可在浏览器中开始播放。无需安装应用，也无需注册账号。播放器会记住您收藏的电台和上次收听的电台。"),
           ("在苏里南以外也能收听吗？",
            "可以。这些直播流不限于苏里南，您在荷兰、美国或其他任何地方都能收听苏里南电台。"),
           ("收听直播电台会用掉多少流量？",
            "每小时约 30 到 145 MB，取决于电台直播流的音质。播放器会显示您正在收听的电台的用量。"),
           ("为什么某个电台不在列表中或无法播放？",
            "本页列出的是有公开在线直播流、并能在浏览器中播放的苏里南调频电台。如果某个电台的直播流中断，这里也无法播放。"
            "发现缺少某个电台？请通过联系页面告诉我们。")],
    "fr": [("Comment écouter la radio du Suriname en ligne ?",
            "Touchez une station sur cette page et elle démarre dans votre navigateur. Aucune application ni aucun "
            "compte n’est nécessaire. Le lecteur garde vos stations favorites et la dernière station écoutée."),
           ("Puis-je écouter depuis l’étranger ?",
            "Oui. Les flux ne sont pas limités au Suriname : vous pouvez suivre la radio surinamaise depuis les "
            "Pays-Bas, les États-Unis ou ailleurs."),
           ("Combien de données mobiles la radio en direct consomme-t-elle ?",
            "Entre 30 et 145 Mo par heure environ, selon la qualité du flux de la station. Le lecteur indique le "
            "chiffre pour la station que vous écoutez."),
           ("Pourquoi une station manque-t-elle ou ne joue-t-elle pas ?",
            "Cette page réunit les stations FM du Suriname qui ont un flux public en ligne fonctionnant dans un "
            "navigateur. Quand le flux d’une station est coupé, elle ne peut pas jouer ici non plus. Une station "
            "manque ? Dites-le-nous via la page de contact.")],
    "pt": [("Como ouvir rádio do Suriname online?",
            "Toque em uma estação nesta página e ela começa a tocar no navegador. Você não precisa de aplicativo "
            "nem de conta. O player guarda suas estações favoritas e a última estação que você ouviu."),
           ("Posso ouvir fora do Suriname?",
            "Sim. As transmissões não são limitadas ao Suriname, então você pode acompanhar a rádio surinamesa dos "
            "Países Baixos, dos Estados Unidos ou de qualquer outro lugar."),
           ("Quantos dados móveis o rádio ao vivo consome?",
            "Entre cerca de 30 e 145 MB por hora, dependendo da qualidade da transmissão da estação. O player "
            "mostra o número da estação que você está ouvindo."),
           ("Por que uma estação não aparece ou não toca?",
            "Esta página reúne as estações FM do Suriname com uma transmissão pública online que funciona no "
            "navegador. Quando a transmissão de uma estação cai, ela também não toca aqui. Falta alguma estação? "
            "Avise-nos pela página de contato.")],
}

# Words the player writes at run time ({n} = number, {f} = frequency)
I18N = {
    "en": {"conn": "Connecting…", "live": "Live", "stop": "Stopped", "err": "This station can’t be reached right now",
           "retry": "Try again", "mb": "about {n} MB per hour", "play": "Play", "stopB": "Stop",
           "playSt": "Play {s}", "favAdd": "Add to favourites", "favRm": "Remove from favourites",
           "artist": "{f} FM · Suriname", "n": "{n} stations"},
    "nl": {"conn": "Verbinden…", "live": "Live", "stop": "Gestopt", "err": "Deze zender is nu niet bereikbaar",
           "retry": "Opnieuw proberen", "mb": "ongeveer {n} MB per uur", "play": "Afspelen", "stopB": "Stoppen",
           "playSt": "{s} afspelen", "favAdd": "Toevoegen aan favorieten", "favRm": "Verwijderen uit favorieten",
           "artist": "{f} FM · Suriname", "n": "{n} zenders"},
    "es": {"conn": "Conectando…", "live": "En vivo", "stop": "Detenida", "err": "Esta emisora no está disponible ahora",
           "retry": "Reintentar", "mb": "unos {n} MB por hora", "play": "Reproducir", "stopB": "Detener",
           "playSt": "Reproducir {s}", "favAdd": "Añadir a favoritas", "favRm": "Quitar de favoritas",
           "artist": "{f} FM · Surinam", "n": "{n} emisoras"},
    "zh": {"conn": "正在连接…", "live": "直播中", "stop": "已停止", "err": "暂时无法连接此电台",
           "retry": "重试", "mb": "每小时约 {n} MB", "play": "播放", "stopB": "停止",
           "playSt": "播放 {s}", "favAdd": "加入收藏", "favRm": "取消收藏",
           "artist": "{f} FM · 苏里南", "n": "{n} 个电台"},
    "fr": {"conn": "Connexion…", "live": "En direct", "stop": "Arrêtée", "err": "Cette station est injoignable pour le moment",
           "retry": "Réessayer", "mb": "environ {n} Mo par heure", "play": "Écouter", "stopB": "Arrêter",
           "playSt": "Écouter {s}", "favAdd": "Ajouter aux favorites", "favRm": "Retirer des favorites",
           "artist": "{f} FM · Suriname", "n": "{n} stations"},
    "pt": {"conn": "Conectando…", "live": "Ao vivo", "stop": "Parada", "err": "Esta estação não está disponível agora",
           "retry": "Tentar de novo", "mb": "cerca de {n} MB por hora", "play": "Tocar", "stopB": "Parar",
           "playSt": "Tocar {s}", "favAdd": "Adicionar às favoritas", "favRm": "Remover das favoritas",
           "artist": "{f} FM · Suriname", "n": "{n} estações"},
}

LIVE_LINKS = (("currency.html", "Market Rates", L("Market Rates", "Koersen", "Tipos de cambio", "市场行情",
                                                    "Taux du marché", "Cotações")),
              ("daily-notices.html", "Daily Notices", L("Daily Notices", "Dagelijkse berichten", "Avisos del día",
                                                         "每日公告", "Avis du jour", "Avisos do dia")),
              ("matches.html", "Live Scores", L("Live Scores", "Live uitslagen", "Resultados en vivo", "实时比分",
                                                "Scores en direct", "Placar ao vivo")),
              ("news.html", "News", L("News", "Nieuws", "Noticias", "新闻", "Actualités", "Notícias")))

PAGE_CSS = r"""
.rd-main{max-width:1120px;margin:0 auto;padding:28px 16px 56px}
.rd-bar{display:flex;gap:8px;overflow-x:auto;padding:2px 2px 10px;margin:0 -2px;scrollbar-width:none}
.rd-bar::-webkit-scrollbar{display:none}
.rd-chip{flex:0 0 auto;border:1px solid var(--bd-card);background:var(--card);color:var(--ink);border-radius:999px;
  padding:7px 14px;font-size:14px;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:6px;
  transition:background .15s,border-color .15s}
.rd-chip:hover{border-color:rgba(27,67,50,.35)}
.rd-chip[aria-pressed="true"]{background:var(--forest);border-color:var(--forest);color:#fff}
.rd-chip .c{font-weight:500;opacity:.6;font-size:12.5px}
.rd-chip svg{width:14px;height:14px}
.rd-grid{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}
@media(max-width:520px){.rd-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}}
.rd-st{position:relative;background:var(--card);border:1px solid var(--bd-card);border-radius:var(--r-card);
  box-shadow:var(--sh-card);display:flex;flex-direction:column;min-width:0;transition:box-shadow .2s,transform .2s,border-color .2s}
@media(hover:hover) and (prefers-reduced-motion:no-preference){.rd-st:hover{transform:translateY(-2px);box-shadow:var(--sh-lift)}}
.rd-st[hidden]{display:none}
.rd-st.on{border-color:var(--forest2);box-shadow:0 0 0 2px var(--forest2),var(--sh-card)}
.rd-hit{all:unset;box-sizing:border-box;display:flex;flex-direction:column;gap:3px;padding:14px 14px 8px;cursor:pointer;
  flex:1 1 auto;min-width:0;border-radius:var(--r-card) var(--r-card) 0 0}
.rd-hit:focus-visible{outline:2px solid var(--forest2);outline-offset:2px}
.rd-fq{display:flex;align-items:baseline;gap:5px;color:var(--forest);line-height:1}
.rd-fq b{font-family:Newsreader,Georgia,serif;font-size:30px;font-weight:600;letter-spacing:-.01em}
.rd-fq i{font-style:normal;font-size:11px;font-weight:700;letter-spacing:.08em;color:var(--forest2);opacity:.8}
.rd-nm{font-size:15px;font-weight:700;color:var(--ink);margin-top:6px;line-height:1.25;overflow-wrap:anywhere}
.rd-sl{font-size:13px;font-style:italic;color:#56645b;line-height:1.3}
.rd-ab,.rd-al{font-size:12.5px;color:#5c6a61;line-height:1.35}
.rd-ft{display:flex;align-items:center;justify-content:flex-end;gap:6px;padding:0 8px 8px 14px;min-height:36px}
.rd-tags{display:flex;flex-wrap:wrap;gap:4px;margin-top:6px}
.rd-tag{font-size:11px;font-weight:600;color:var(--forest2);background:var(--mint);border-radius:4px;padding:2px 6px}
.rd-site{font-size:12px;color:#56645b;text-decoration:underline;text-underline-offset:2px;white-space:nowrap}
.rd-site:hover{color:var(--forest)}
.rd-fav{all:unset;cursor:pointer;width:32px;height:32px;display:inline-flex;align-items:center;justify-content:center;
  border-radius:50%;color:#8a968e;flex:0 0 auto}
.rd-fav:hover{background:rgba(27,67,50,.06);color:var(--forest)}
.rd-fav:focus-visible{outline:2px solid var(--forest2)}
.rd-fav svg{width:19px;height:19px}
.rd-fav[aria-pressed="true"]{color:var(--gold)}
.rd-fav[aria-pressed="true"] svg path{fill:currentColor}
.rd-eq{position:absolute;top:14px;right:14px;display:none;align-items:flex-end;gap:2px;height:16px}
.rd-eq i{display:block;width:3px;background:var(--coral);border-radius:1px;height:40%}
.rd-st.on .rd-eq{display:flex}
.rd-st.on.live .rd-eq i{animation:rdq 1s ease-in-out infinite}
.rd-st.on.live .rd-eq i:nth-child(2){animation-delay:-.35s}
.rd-st.on.live .rd-eq i:nth-child(3){animation-delay:-.7s}
@keyframes rdq{0%,100%{height:30%}50%{height:100%}}
@media(prefers-reduced-motion:reduce){.rd-st.on.live .rd-eq i{animation:none;height:70%}}
.rd-empty{margin:18px 0 0;color:#5c6a61;font-size:14.5px}
.rd-pl{position:sticky;bottom:calc(10px + env(safe-area-inset-bottom,0px));z-index:40;margin-top:18px;
  background:var(--forest);color:#fff;border-radius:12px;box-shadow:0 18px 40px -16px rgba(16,40,29,.65);
  display:flex;align-items:center;gap:12px;padding:10px 12px 10px 10px}
.rd-pp{all:unset;cursor:pointer;flex:0 0 auto;width:48px;height:48px;border-radius:50%;background:var(--coral);
  display:flex;align-items:center;justify-content:center;color:#fff}
.rd-pp:focus-visible{outline:2px solid #fff;outline-offset:2px}
.rd-pp svg{width:22px;height:22px}
.rd-pp .i-stop,.rd-pp .i-spin{display:none}
.rd-pl[data-s="live"] .rd-pp .i-play,.rd-pl[data-s="conn"] .rd-pp .i-play{display:none}
.rd-pl[data-s="live"] .rd-pp .i-stop{display:block}
.rd-pl[data-s="conn"] .rd-pp .i-spin{display:block;animation:rdspin 1s linear infinite}
@keyframes rdspin{to{transform:rotate(360deg)}}
.rd-pl[data-s="idle"] .rd-pp{background:rgba(255,255,255,.14);cursor:default}
.rd-pi{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;gap:1px}
.rd-pt{display:flex;align-items:baseline;gap:8px;min-width:0}
.rd-pfq{font-family:Newsreader,Georgia,serif;font-size:20px;font-weight:600;color:var(--gold);flex:0 0 auto}
.rd-pnm{font-weight:700;font-size:15px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.rd-ps{font-size:12.5px;color:rgba(255,255,255,.72);line-height:1.3;display:block;overflow:hidden;
  display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.rd-ps .rd-dot{display:inline-block;margin-right:6px;vertical-align:1px}
.rd-dot{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.35);flex:0 0 auto}
.rd-pl[data-s="live"] .rd-dot{background:#ff5a4e;box-shadow:0 0 0 0 rgba(255,90,78,.6);animation:rdpulse 1.6s infinite}
.rd-pl[data-s="err"] .rd-dot{background:var(--gold)}
@keyframes rdpulse{70%{box-shadow:0 0 0 7px rgba(255,90,78,0)}100%{box-shadow:0 0 0 0 rgba(255,90,78,0)}}
@media(prefers-reduced-motion:reduce){.rd-pl[data-s="live"] .rd-dot{animation:none}.rd-pl[data-s="conn"] .rd-pp .i-spin{animation:none}}
.rd-retry{all:unset;cursor:pointer;text-decoration:underline;color:#fff;font-weight:600}
.rd-sk{all:unset;cursor:pointer;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;
  justify-content:center;color:rgba(255,255,255,.8);flex:0 0 auto}
.rd-sk:hover{background:rgba(255,255,255,.1);color:#fff}
.rd-sk:focus-visible{outline:2px solid #fff}
.rd-sk svg{width:18px;height:18px}
.rd-pl[data-s="idle"] .rd-sk{visibility:hidden}
.rd-vol{width:96px;accent-color:var(--gold);flex:0 0 auto}
@media(pointer:coarse),(max-width:640px){.rd-vol{display:none}}
@media(max-width:360px){.rd-sk{width:30px}.rd-pp{width:44px;height:44px}}
.rd-sec{margin-top:40px}
.rd-sec h2{font-family:Newsreader,Georgia,serif;font-size:26px;font-weight:600;color:var(--ink);margin:0 0 14px}
.rd-info{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.rd-info div{background:var(--card);border:1px solid var(--bd-card);border-radius:var(--r-card);padding:16px}
.rd-info b{display:block;color:var(--ink);font-size:15px;margin-bottom:4px}
.rd-info p{margin:0;color:#4f5d54;font-size:14.5px;line-height:1.55}
.rd-info a{color:var(--forest2);text-decoration:underline;font-weight:600}
.rd-faq details{background:var(--card);border:1px solid var(--bd-card);border-radius:var(--r-card);margin-bottom:8px}
.rd-faq summary{cursor:pointer;padding:14px 16px;font-weight:600;color:var(--ink);font-size:15.5px}
.rd-faq details p{margin:0;padding:0 16px 14px;color:#4f5d54;line-height:1.6;font-size:15px}
.rd-more{margin-top:18px;font-size:14.5px;color:#4f5d54}
.rd-more a{color:var(--forest2);text-decoration:underline;margin-left:10px;white-space:nowrap}
"""

JS = r"""
(function(){
  var D=window.RD_DATA, root=document.getElementById('rd'); if(!D||!root) return;
  var lang=(document.documentElement.lang||'en').slice(0,2), T=D.i18n[lang]||D.i18n.en;
  var S=D.st, byId={}; S.forEach(function(s,i){s.i=i; byId[s.id]=s;});
  var A=new Audio(); A.preload='none';
  var pl=document.getElementById('rd-pl'), pp=document.getElementById('rd-pp'),
      fqEl=document.getElementById('rd-pfq'), nmEl=document.getElementById('rd-pnm'), stEl=document.getElementById('rd-pst'),
      vol=document.getElementById('rd-vol'), emptyEl=document.getElementById('rd-empty');
  var cards=Array.prototype.slice.call(root.querySelectorAll('.rd-st'));
  var cur=null, state='idle', tries=0, wd=null, pend=null, playedSec=0, sent={}, filt='all';
  function ls(k,v){try{if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v);}catch(e){return null;}}
  var favs={}; try{(JSON.parse(ls('rd-fav')||'[]')||[]).forEach(function(id){if(byId[id]) favs[id]=1;});}catch(e){}
  function ga(n,p){try{if(typeof window.gtag==='function') window.gtag('event',n,p||{});}catch(e){}}
  function fmt(s,o){return s.replace(/\{(\w)\}/g,function(m,k){return o[k]!=null?o[k]:m;});}
  function card(id){for(var i=0;i<cards.length;i++){if(cards[i].getAttribute('data-id')===id) return cards[i];} return null;}
  function setState(s){
    state=s; pl.setAttribute('data-s',s);
    var c=cur&&card(cur.id); cards.forEach(function(x){x.classList.toggle('on',x===c); x.classList.toggle('live',x===c&&s==='live');});
    pp.setAttribute('aria-label', s==='live'||s==='conn' ? T.stopB : T.play);
    if(!cur) return;
    stEl.textContent='';
    if(s==='conn') stEl.textContent=T.conn;
    else if(s==='live') stEl.textContent=T.live+' · '+fmt(T.mb,{n:Math.round(cur.k*0.45)});
    else if(s==='stop') stEl.textContent=T.stop+' · '+fmt(T.mb,{n:Math.round(cur.k*0.45)});
    else if(s==='err'){
      stEl.appendChild(document.createTextNode(T.err+' · '));
      var b=document.createElement('button'); b.type='button'; b.className='rd-retry'; b.textContent=T.retry;
      b.addEventListener('click',function(){tries=0; play();}); stEl.appendChild(b);
    }
    var dot=document.createElement('span'); dot.className='rd-dot'; stEl.insertBefore(dot,stEl.firstChild);
    if('mediaSession' in navigator){try{navigator.mediaSession.playbackState=(s==='live'||s==='conn')?'playing':'paused';}catch(e){}}
  }
  function meta(){
    if(!('mediaSession' in navigator)||!cur) return;
    try{navigator.mediaSession.metadata=new MediaMetadata({title:cur.n, artist:fmt(T.artist,{f:cur.f}), album:'Explore Suriname',
      artwork:[{src:'/icons/icon-192.png',sizes:'192x192',type:'image/png'},{src:'/icons/icon-512.png',sizes:'512x512',type:'image/png'}]});}catch(e){}
  }
  function select(id){
    var s=byId[id]; if(!s) return;
    cur=s; tries=0; ls('rd-last',id);
    fqEl.textContent=s.f; nmEl.textContent=s.n; meta();
  }
  function unload(){A.pause(); A.removeAttribute('src'); try{A.load();}catch(e){}}
  function arm(){clearTimeout(wd); wd=setTimeout(function(){if(state==='conn') fail();},20000);}
  function play(){
    if(!cur) return;
    clearTimeout(pend); pend=null;
    unload(); setState('conn'); arm();
    A.src=cur.u;
    var p=A.play();
    if(p&&p.catch) p.catch(function(e){ if(e&&e.name==='NotAllowedError'){clearTimeout(wd); setState('stop');} else if(e&&e.name!=='AbortError') fail(); });
  }
  function stop(){clearTimeout(wd); clearTimeout(pend); pend=null; unload(); setState('stop');}
  function fail(){
    clearTimeout(wd);
    if(!cur||pend||state==='err') return;     // one failure per attempt (error event + play() rejection)
    if(tries<1){tries++; setState('conn'); pend=setTimeout(function(){pend=null; if(state==='conn') play();},2500); return;}
    unload(); setState('err'); ga('radio_error',{radio_station:cur.id});
  }
  function go(id){
    if(cur&&cur.id===id&&(state==='live'||state==='conn')){stop(); return;}
    select(id); play();
  }
  function step(d){
    if(!cur) return;
    var vis=S.filter(function(s){var c=card(s.id); return c&&!c.hidden;}); if(!vis.length) vis=S;
    var i=vis.indexOf(cur); if(i<0) i=0; else i=(i+d+vis.length)%vis.length;
    select(vis[i].id); play();
  }
  A.addEventListener('playing',function(){
    clearTimeout(wd); tries=0; if(state!=='live'){setState('live');}
    if(cur&&!sent[cur.id+'p']){sent[cur.id+'p']=1; ga('radio_play',{radio_station:cur.id});}
  });
  A.addEventListener('waiting',function(){ if(state==='live'){setState('conn'); arm();} });
  A.addEventListener('error',function(){ if(A.getAttribute('src')&&(state==='conn'||state==='live')) fail(); });
  A.addEventListener('ended',function(){ if(state==='live'||state==='conn') fail(); });
  A.addEventListener('pause',function(){
    if(A.ended) return;                       // the stream dropped: 'ended' reconnects
    if(state==='live'&&A.getAttribute('src')){clearTimeout(wd); unload(); setState('stop');}
  });
  setInterval(function(){
    if(state!=='live'||!cur) return; playedSec+=10;
    [5,30].forEach(function(m){var k=cur.id+'m'+m; if(playedSec>=m*60&&!sent[k]){sent[k]=1; ga('radio_listen',{radio_station:cur.id, radio_min:m});}});
  },10000);
  cards.forEach(function(c){
    var id=c.getAttribute('data-id');
    c.querySelector('.rd-hit').addEventListener('click',function(){go(id);});
    var f=c.querySelector('.rd-fav');
    function paintFav(){var on=!!favs[id]; f.setAttribute('aria-pressed',on?'true':'false'); f.setAttribute('aria-label',on?T.favRm:T.favAdd); f.title=on?T.favRm:T.favAdd;}
    paintFav();
    f.addEventListener('click',function(){
      if(favs[id]) delete favs[id]; else favs[id]=1;
      ls('rd-fav',JSON.stringify(Object.keys(favs))); paintFav(); ga('radio_fav',{radio_station:id, on:favs[id]?1:0});
      if(filt==='fav') apply();
    });
    var s=byId[id]; c.querySelector('.rd-hit').setAttribute('aria-label',fmt(T.playSt,{s:s.n+', '+s.f+' FM'}));
  });
  pp.addEventListener('click',function(){ if(!cur) return; if(state==='live'||state==='conn') stop(); else {tries=0; play();} });
  document.getElementById('rd-prev').addEventListener('click',function(){step(-1);});
  document.getElementById('rd-next').addEventListener('click',function(){step(1);});
  if(vol){var v=parseFloat(ls('rd-vol')); if(v>=0&&v<=1){A.volume=v; vol.value=v;}
    vol.addEventListener('input',function(){A.volume=parseFloat(vol.value); ls('rd-vol',vol.value);});}
  var chips=Array.prototype.slice.call(root.querySelectorAll('.rd-chip'));
  function apply(){
    var n=0;
    cards.forEach(function(c){var id=c.getAttribute('data-id'), t=' '+(c.getAttribute('data-t')||'')+' ';
      var ok=filt==='all'||(filt==='fav'?!!favs[id]:t.indexOf(' '+filt+' ')>=0); c.hidden=!ok; if(ok) n++;});
    if(emptyEl) emptyEl.hidden=!(filt==='fav'&&n===0);
    chips.forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-f')===filt?'true':'false');});
  }
  chips.forEach(function(b){b.addEventListener('click',function(){filt=b.getAttribute('data-f'); apply(); ga('radio_filter',{radio_filter:filt});});});
  if('mediaSession' in navigator){
    var ms=navigator.mediaSession;
    [['play',function(){tries=0; play();}],['pause',stop],['stop',stop],['nexttrack',function(){step(1);}],['previoustrack',function(){step(-1);}]]
      .forEach(function(h){try{ms.setActionHandler(h[0],h[1]);}catch(e){}});
  }
  var hash=(location.hash||'').replace('#','');
  var last=byId[hash]?hash:ls('rd-last');
  if(last&&byId[last]){select(last); setState('stop'); if(byId[hash]){var c=card(hash); if(c) c.scrollIntoView({block:'center'});}}
  else setState('idle');
})();
"""

ICON_PLAY = '<svg class="i-play" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.86l11-6.5a1 1 0 0 0 0-1.72l-11-6.5A1 1 0 0 0 8 5.5z"/></svg>'
ICON_STOP = '<svg class="i-stop" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6.5" y="6.5" width="11" height="11" rx="1.5"/></svg>'
ICON_SPIN = ('<svg class="i-spin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
             'stroke-linecap="round" aria-hidden="true"><path d="M12 3a9 9 0 1 0 9 9"/></svg>')
ICON_PREV = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6 5h2v14H6zM20 6.2v11.6a.8.8 0 0 1-1.2.7L10 12.7a.8.8 0 0 1 0-1.4l8.8-5.8a.8.8 0 0 1 1.2.7z"/></svg>')
ICON_NEXT = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16 5h2v14h-2zM4 6.2v11.6a.8.8 0 0 0 1.2.7l8.8-5.8a.8.8 0 0 0 0-1.4L5.2 5.5A.8.8 0 0 0 4 6.2z"/></svg>')
ICON_STAR = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" '
             'aria-hidden="true"><path d="M12 3.6l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.6 9.7l5.8-.8z"/></svg>')


def _card(s):
    tags = s.get("tags", ())
    parts = [f'<span class="rd-fq"><b translate="no">{esc(s["fm"])}</b><i>FM</i></span>',
             f'<span class="rd-nm" translate="no">{esc(s["name"])}</span>']
    if s.get("slogan"):
        parts.append(f'<span class="rd-sl" translate="no">{esc(s["slogan"])}</span>')
    if s.get("about"):
        parts.append(tx(ABOUT[s["about"]], "span", "rd-ab"))
    if s.get("also"):
        parts.append(f'<span class="rd-al">{tx(U["also"])} <span translate="no">{esc(s["also"])} FM</span></span>')
    tg = "".join(tx(TAGS[t], "span", "rd-tag") for t in TAG_ORDER if t in tags)
    if tg:
        parts.append(f'<span class="rd-tags">{tg}</span>')
    hit = ('<button type="button" class="rd-hit">' + "".join(parts)
           + '<span class="rd-eq" aria-hidden="true"><i></i><i></i><i></i></span></button>')
    site = (f'<a class="rd-site" href="{esc(s["site"])}" target="_blank" rel="noopener">{tx(U["site"])}</a>'
            if s.get("site") else "")
    ft = (f'<div class="rd-ft">{site}'
          f'<button type="button" class="rd-fav" aria-pressed="false" aria-label="Add to favourites">{ICON_STAR}</button></div>')
    return (f'<li class="rd-st" data-id="{s["id"]}" data-t="{" ".join(tags)}">' + hit + ft + "</li>")


def _ld(site, lg, n):
    url = f"{site}/radio"
    title = _fr(U["title"])[lg].format(n=n)
    desc = _fr(U["desc"])[lg].format(n=n)
    f = _nb if lg == "fr" else (lambda x: x)
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": IN_LANG[lg], "isPartOf": {"@type": "WebSite", "name": "Explore Suriname", "url": site + "/"},
         "about": {"@type": "Country", "name": "Suriname"}, "breadcrumb": {"@id": url + "#breadcrumb"},
         "datePublished": "2026-12-01"},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": U["home"][lg], "item": site + "/"},
            {"@type": "ListItem", "position": 2, "name": U["h1"][lg], "item": url}]},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": f(q), "acceptedAnswer": {"@type": "Answer", "text": f(a)}} for q, a in FAQ[lg]]},
    ]
    return ('<script type="application/ld+json">'
            + _json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False,
                          separators=(",", ":")).replace("</", "<\\/") + "</script>")


def _info(lg):
    f = _nb if lg == "fr" else (lambda x: x)
    out = []
    for h, p in INFO[lg]:
        p = esc(f(p)).replace("{contact}", f'<a href="contact.html">{esc(CONTACT[lg])}</a>')
        out.append(f"<div><b>{esc(f(h))}</b><p>{p}</p></div>")
    return f'<div class="rd-info">{"".join(out)}</div>'


def _faq(lg):
    f = _nb if lg == "fr" else (lambda x: x)
    return "".join(f"<details><summary>{esc(f(q))}</summary><p>{esc(f(a))}</p></details>" for q, a in FAQ[lg])


def build_radio_pages(ctx):
    site = ctx["SITE_URL"]
    url = f"{site}/radio"
    n = len(STATIONS)
    title = {k: v.format(n=n) for k, v in _fr(U["title"]).items()}
    desc = {k: v.format(n=n) for k, v in _fr(U["desc"]).items()}
    og = f"{site}/og-image.jpg"          # swapped for images/og-pages/radio.jpg by _og_swap
    head = (ctx["PAGE_HEAD"]
            + f'\n  <title translate="no" data-l10n="{_lj(title)}">{esc(title["en"])}</title>'
            + f'\n  <meta name="description" content="{esc(desc["en"])}" data-l10n-content="{_lj(desc)}">'
            + f'\n  <link rel="canonical" href="{url}">'
            + '\n  <meta property="og:type" content="website">'
            + '\n  <meta property="og:site_name" content="Explore Suriname">'
            + f'\n  <meta property="og:url" content="{url}">'
            + f'\n  <meta property="og:title" content="{esc(title["en"])}" data-l10n-content="{_lj(title)}">'
            + f'\n  <meta property="og:description" content="{esc(desc["en"])}" data-l10n-content="{_lj(desc)}">'
            + f'\n  <meta property="og:image" content="{og}">'
            + '\n  <meta name="twitter:card" content="summary_large_image">'
            + f'\n  <meta name="twitter:title" content="{esc(title["en"])}" data-l10n-content="{_lj(title)}">'
            + f'\n  <meta name="twitter:description" content="{esc(desc["en"])}" data-l10n-content="{_lj(desc)}">'
            + f'\n  <meta name="twitter:image" content="{og}">'
            + "\n  <style>" + PAGE_CSS + "</style>"
            + "\n</head>")
    hero = ('<div class="pg-hero text-white py-14 text-center" style="background:var(--forest)">'
            '<a href="./" class="inline-flex items-center gap-1 text-white/60 text-sm hover:text-white mb-8 transition">'
            + tx(U["back"]) + '</a>'
            + tx(U["kicker"], "p", "text-xs font-semibold uppercase tracking-widest mb-3", ' style="color:var(--coral)"')
            + tx(U["h1"], "h1", "serif text-4xl sm:text-5xl font-bold mb-3")
            + tx(U["sub"], "p", "text-white/65 text-lg max-w-2xl mx-auto px-5")
            + "</div>")
    cnt = {t: sum(1 for s in STATIONS if t in s.get("tags", ())) for t in TAG_ORDER}
    chips = (f'<button type="button" class="rd-chip" data-f="all" aria-pressed="true">{tx(U["all"])}'
             f' <span class="c" translate="no">{n}</span></button>'
             f'<button type="button" class="rd-chip" data-f="fav" aria-pressed="false">'
             f'{ICON_STAR.replace("<svg ", "<svg width=14 height=14 ")}{tx(U["fav"])}</button>'
             + "".join(f'<button type="button" class="rd-chip" data-f="{t}" aria-pressed="false">{tx(TAGS[t])}'
                       f' <span class="c" translate="no">{cnt[t]}</span></button>' for t in TAG_ORDER if cnt[t]))
    grid = '<ul class="rd-grid">' + "".join(_card(s) for s in STATIONS) + "</ul>"
    player = ('<div class="rd-pl" id="rd-pl" data-s="idle" role="region"'
              f' aria-label="{esc(U["player"]["en"])}" data-l10n-aria-label="{_lj(U["player"])}">'
              f'<button type="button" class="rd-sk" id="rd-prev" aria-label="{esc(U["prev"]["en"])}"'
              f' data-l10n-aria-label="{_lj(U["prev"])}">{ICON_PREV}</button>'
              f'<button type="button" class="rd-pp" id="rd-pp" aria-label="Play">{ICON_PLAY}{ICON_STOP}{ICON_SPIN}</button>'
              f'<button type="button" class="rd-sk" id="rd-next" aria-label="{esc(U["next"]["en"])}"'
              f' data-l10n-aria-label="{_lj(U["next"])}">{ICON_NEXT}</button>'
              '<div class="rd-pi"><div class="rd-pt"><span class="rd-pfq" id="rd-pfq" translate="no"></span>'
              '<span class="rd-pnm" id="rd-pnm" translate="no"></span></div>'
              f'<div class="rd-ps" id="rd-pst" aria-live="polite"><span class="rd-dot"></span>{tx(U["idle"])}</div></div>'
              f'<input type="range" class="rd-vol" id="rd-vol" min="0" max="1" step="0.05" value="1"'
              f' aria-label="{esc(U["vol"]["en"])}" data-l10n-aria-label="{_lj(U["vol"])}">'
              '</div>')
    data = {"st": [{"id": s["id"], "n": s["name"], "f": s["fm"], "u": s["stream"], "k": s["kbps"]} for s in STATIONS],
            "i18n": I18N}
    more = ('<p class="rd-more">' + tx(U["more"], "b") + ":"
            + "".join(f'<a href="{h}" translate="no" data-l10n="{_lj(d)}">{esc(d["en"])}</a>' for h, _n, d in LIVE_LINKS)
            + "</p>")
    body = ('<main class="rd-main" id="rd">'
            f'<div class="rd-bar" role="group" aria-label="{esc(U["filter"]["en"])}"'
            f' data-l10n-aria-label="{_lj(U["filter"])}">{chips}</div>'
            + grid
            + tx(U["noFav"], "p", "rd-empty", ' id="rd-empty" hidden')
            + f'<noscript>{tx(U["noscript"], "p", "rd-empty")}</noscript>'
            + player
            + f'<section class="rd-sec">{tx(U["h_info"], "h2")}' + group_block({lg: _info(lg) for lg in LANGS}) + "</section>"
            + f'<section class="rd-sec rd-faq">{tx(U["h_faq"], "h2")}'
            + group_block({lg: _faq(lg) + _ld(site, lg, n) for lg in LANGS}) + more + "</section>"
            + "</main>")
    js = ("<script>window.RD_DATA=" + _json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
          + ";</script>\n<script>" + JS + "</script>")
    page = (head + '\n<body class="bg-gray-50 overflow-x-hidden">\n' + ctx["nav_html"]("radio") + hero + body + "\n"
            + ctx["footer_html"]() + "\n" + js + "\n</body>\n</html>")
    return {"radio.html": page}


def radio_index():
    """For generate.py: search entry, llms.txt line."""
    return len(STATIONS)


if __name__ == "__main__":
    import sys
    if "--check" in sys.argv:
        import urllib.request
        for s in STATIONS:
            try:
                r = urllib.request.urlopen(urllib.request.Request(
                    s["stream"], headers={"User-Agent": "Mozilla/5.0 Chrome/131"}), timeout=10)
                r.read(2048)
                print(f'{s["fm"]:>6} {s["name"]:<26} {r.status} {r.headers.get("content-type")}')
            except Exception as e:
                print(f'{s["fm"]:>6} {s["name"]:<26} FAIL {e}')
