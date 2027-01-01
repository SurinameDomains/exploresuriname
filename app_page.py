"""The app page, /app (added 1 Jan 2027): one address for the iPhone and Android app.

Used as the link in every post about the app. Store badges are the official artwork of Apple and Google in the
page language (images/app/app-store-<lg>.svg, google-play-<lg>.png): never redraw, recolour or animate them, keep
both the same height. Phone pictures: images/app/app-<name>-<nl|en>.webp (transparent, real app screens).

All words are baked in per language with data-l10n / data-l10n-group (resolved by build_i18n.apply_l10n); nothing
goes through translations.json. Everything from generate.py comes in through `ctx`.
"""
import html as _html
import json as _json

LANGS = ("en", "nl", "es", "zh", "fr", "pt")
IN_LANG = {"en": "en", "nl": "nl", "es": "es", "zh": "zh-Hans", "fr": "fr", "pt": "pt-BR"}
IOS = "https://apps.apple.com/app/id6846880337"
ANDROID = "https://play.google.com/store/apps/details?id=com.exploresuriname.app"
ANDROID_REF = ANDROID + "&referrer=utm_source%3Dexploresuriname.com%26utm_medium%3Dapp_page"


def esc(s):
    return _html.escape(str(s), quote=True)


def _nb(s):
    """French: no-break space before : ; ? !"""
    for ch in ":;?!":
        s = s.replace(" " + ch, "\u00a0" + ch)
    return s


def L(en, nl, es, zh, fr, pt):
    return {"en": en, "nl": nl, "es": es, "zh": zh, "fr": _nb(fr), "pt": pt}


def _lj(d):
    return esc(_json.dumps({k: v for k, v in d.items() if k != "en" and v}, ensure_ascii=False))


def tx(d, tag="span", cls="", extra=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} translate="no" data-l10n="{_lj(d)}">{esc(d["en"])}</{tag}>'


def group(per_lang, tag="div", cls=""):
    c = f' class="{cls}"' if cls else ""
    kids = "".join(f'<div data-l10n-lang="{lg}"{"" if lg == "en" else " hidden"}>{per_lang[lg]}</div>'
                   for lg in LANGS if per_lang.get(lg))
    return f'<{tag}{c} translate="no" data-l10n-group>{kids}</{tag}>'


U = {
    "title": L("Explore Suriname App for iPhone and Android (Free)",
               "Explore Suriname-app voor iPhone en Android (gratis)",
               "App Explore Suriname para iPhone y Android (gratis)",
               "Explore Suriname App：iPhone 和 Android 免费下载",
               "App Explore Suriname pour iPhone et Android (gratuite)",
               "App Explore Suriname para iPhone e Android (grátis)"),
    "desc": L("The free app for Suriname: exchange rates, power cuts, flights, events, what is open now, radio and live scores. No account, no ads.",
              "De gratis app voor Suriname: koersen, stroom, vluchten, events, wat nu open is, radio en uitslagen. Zonder account, zonder reclame.",
              "La app gratuita para Surinam: tipos de cambio, cortes de luz, vuelos, eventos, qué está abierto, radio y resultados. Sin cuenta ni anuncios.",
              "苏里南免费 App：汇率、停电通知、航班、活动、正在营业的店铺、电台和实时比分。无需账号，没有广告。",
              "L’app gratuite pour le Suriname : taux de change, coupures, vols, événements, lieux ouverts, radio et scores. Sans compte, sans publicité.",
              "O app grátis para o Suriname: câmbio, falta de luz, voos, eventos, o que está aberto, rádio e placares. Sem conta e sem anúncios."),
    "h1": L("The app for Suriname.", "De app voor Suriname.", "La app para Surinam.", "属于苏里南的 App。",
            "L’app pour le Suriname.", "O app para o Suriname."),
    "sub": L("Rates, power, flights, events, what is open now, radio, scores, ATMs and cooking gas. One app.",
             "Koers, stroom, vluchten, events, wat nu open is, radio, uitslagen, pinautomaten en gas. Eén app.",
             "Cambio, luz, vuelos, eventos, qué está abierto, radio, resultados, cajeros y gas. Una sola app.",
             "汇率、停电、航班、活动、营业中的店铺、电台、比分、取款机和煤气，一个 App 全搞定。",
             "Taux, électricité, vols, événements, lieux ouverts, radio, scores, distributeurs et gaz. Une seule app.",
             "Câmbio, luz, voos, eventos, o que está aberto, rádio, placares, caixas eletrônicos e gás. Um só app."),
    "trust": L("Free. No account. No ads.", "Gratis. Zonder account. Zonder reclame.", "Gratis. Sin cuenta. Sin anuncios.",
               "免费。无需账号。没有广告。", "Gratuite. Sans compte. Sans publicité.", "Grátis. Sem conta. Sem anúncios."),
    "scan": L("On a computer? Scan this with your phone.", "Op een computer? Scan dit met je telefoon.",
              "¿En un ordenador? Escanee esto con su teléfono.", "在电脑上？用手机扫一扫。",
              "Sur un ordinateur ? Scannez ceci avec votre téléphone.", "No computador? Escaneie com o celular."),
    "hero_alt": L("Two phones with the Explore Suriname app", "Twee telefoons met de Explore Suriname-app",
                  "Dos teléfonos con la app Explore Suriname", "两部手机显示 Explore Suriname App",
                  "Deux téléphones avec l’app Explore Suriname", "Dois celulares com o app Explore Suriname"),
    "ios": L("Download on the App Store", "Download in de App Store", "Descargar en el App Store", "在 App Store 下载",
             "Télécharger dans l’App Store", "Baixar na App Store"),
    "and": L("Get it on Google Play", "Ontdek het op Google Play", "Disponible en Google Play", "在 Google Play 下载",
             "Disponible sur Google Play", "Disponível no Google Play"),
    "more": L("Also in the app", "Ook in de app", "También en la app", "App 里还有", "Aussi dans l’app", "Também no app"),
    "faq": L("Good to know", "Goed om te weten", "Conviene saber", "常见问题", "Bon à savoir", "Bom saber"),
    "end": L("Put Suriname in your pocket.", "Steek Suriname in je zak.", "Lleve Surinam en el bolsillo.", "把苏里南装进口袋。",
             "Le Suriname dans votre poche.", "Leve o Suriname no bolso."),
    "legal": L("Apple and App Store are trademarks of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC.",
               "Apple en App Store zijn handelsmerken van Apple Inc. Google Play en het Google Play-logo zijn handelsmerken van Google LLC.",
               "Apple y App Store son marcas de Apple Inc. Google Play y el logotipo de Google Play son marcas de Google LLC.",
               "Apple 和 App Store 是 Apple Inc. 的商标。Google Play 和 Google Play 徽标是 Google LLC 的商标。",
               "Apple et App Store sont des marques d’Apple Inc. Google Play et le logo Google Play sont des marques de Google LLC.",
               "Apple e App Store são marcas da Apple Inc. Google Play e o logotipo do Google Play são marcas da Google LLC."),
    "home": L("Home", "Home", "Inicio", "首页", "Accueil", "Início"),
}

# picture key, tile colour class, question, answer
TILES = [
    ("rates", "g", L("What is the rate?", "Wat doet de koers?", "¿A cuánto está el cambio?", "今天汇率多少？", "Quel est le taux ?", "Quanto está o câmbio?"),
     L("CME, the Central Bank and the commercial banks side by side, dollar and euro.",
       "CME, de Centrale Bank en de banken naast elkaar, dollar en euro.",
       "CME, el Banco Central y los bancos comerciales, uno al lado del otro, en dólares y euros.",
       "CME、中央银行和各商业银行的美元、欧元汇率一目了然。",
       "CME, la Banque centrale et les banques commerciales côte à côte, en dollars et en euros.",
       "CME, Banco Central e bancos comerciais lado a lado, dólar e euro.")),
    ("live", "w", L("Do I have power?", "Heb ik stroom?", "¿Tendré luz?", "今天会停电吗？", "Aurai-je du courant ?", "Vai ter luz?"),
     L("Planned power and water cuts. Search for your own street.",
       "Geplande onderbrekingen van stroom en water. Zoek op je eigen straat.",
       "Cortes programados de luz y agua. Busque su propia calle.",
       "计划停电和停水通知，可按街道搜索。",
       "Coupures d’électricité et d’eau prévues. Cherchez votre rue.",
       "Interrupções programadas de luz e água. Busque a sua rua.")),
    ("flights", "r", L("When does KLM land?", "Wanneer landt KLM?", "¿Cuándo aterriza KLM?", "KLM 几点降落？", "Quand atterrit KLM ?", "Quando pousa a KLM?"),
     L("Arrivals and departures at Zanderij, and how often each airline is on time.",
       "Aankomst en vertrek op Zanderij, en hoe vaak elke maatschappij op tijd is.",
       "Llegadas y salidas en Zanderij, y la puntualidad de cada aerolínea.",
       "Zanderij 机场的到达和出发航班，以及各航空公司的准点率。",
       "Arrivées et départs à Zanderij, et la ponctualité de chaque compagnie.",
       "Chegadas e partidas em Zanderij, e a pontualidade de cada companhia.")),
    ("events", "y", L("What is on?", "Wat is er te doen?", "¿Qué hay para hacer?", "有什么活动？", "Que faire ?", "O que tem para fazer?"),
     L("Parties, concerts, markets and family days, with flyer, time and place.",
       "Feesten, concerten, markten en familiedagen, met flyer, tijd en plek.",
       "Fiestas, conciertos, mercados y días en familia, con cartel, hora y lugar.",
       "派对、音乐会、集市和亲子活动，附海报、时间和地点。",
       "Fêtes, concerts, marchés et sorties en famille, avec affiche, heure et lieu.",
       "Festas, shows, feiras e programas em família, com cartaz, hora e local.")),
    ("explore", "g", L("What is open now?", "Wat is nu open?", "¿Qué está abierto ahora?", "现在哪里营业？", "Qu’est-ce qui est ouvert ?", "O que está aberto agora?"),
     L("More than 1,400 places with opening hours, WhatsApp and directions. Sort by distance with Near me.",
       "Meer dan 1.400 plekken met openingstijden, WhatsApp en route. Sorteer op afstand met Dichtbij.",
       "Más de 1.400 lugares con horarios, WhatsApp e indicaciones. Ordene por distancia.",
       "1,400 多家店铺的营业时间、WhatsApp 和路线，可按距离排序。",
       "Plus de 1 400 adresses avec horaires, WhatsApp et itinéraire. Triez par distance.",
       "Mais de 1.400 lugares com horários, WhatsApp e rota. Ordene por distância.")),
    ("radio", "w", L("Radio on?", "Radio aan?", "¿Ponemos la radio?", "听电台吗？", "On met la radio ?", "Bora ouvir rádio?"),
     L("27 Surinamese FM stations, also in the background.",
       "27 Surinaamse FM-zenders, ook op de achtergrond.",
       "27 emisoras FM surinamesas, también en segundo plano.",
       "27 个苏里南 FM 电台，支持后台播放。",
       "27 stations FM surinamaises, aussi en arrière-plan.",
       "27 rádios FM do Suriname, também em segundo plano.")),
]

MORE = {
    "en": ["Live scores: Natio, the SML and football worldwide", "ATMs near you", "Cooking gas points and refill prices", "Weather and tides per district",
           "News from local media", "Surinamese recipes", "Troefcall and other games", "Widgets for your home screen"],
    "nl": ["Live uitslagen: Natio, de SML en voetbal wereldwijd", "Pinautomaten bij jou in de buurt", "Kookgaspunten en hervulprijzen", "Weer en getijden per district",
           "Nieuws van lokale media", "Surinaamse recepten", "Troefcall en andere spellen", "Widgets voor je startscherm"],
    "es": ["Resultados en vivo: Natio, la SML y fútbol mundial", "Cajeros cerca de usted", "Puntos de gas y precios de recarga", "Clima y mareas por distrito",
           "Noticias de medios locales", "Recetas surinamesas", "Troefcall y otros juegos", "Widgets para la pantalla de inicio"],
    "zh": ["实时比分：Natio、SML 和世界各地足球", "附近的取款机", "煤气销售点和换气价格", "各区天气和潮汐", "本地媒体新闻", "苏里南食谱", "Troefcall 等游戏", "主屏幕小组件"],
    "fr": ["Scores en direct : Natio, la SML et le football mondial", "Distributeurs près de vous", "Points de gaz et prix de recharge", "Météo et marées par district",
           "Actualités des médias locaux", "Recettes surinamaises", "Troefcall et d’autres jeux", "Widgets pour l’écran d’accueil"],
    "pt": ["Placares ao vivo: Natio, SML e futebol mundial", "Caixas eletrônicos perto de você", "Pontos de gás e preços de recarga", "Clima e marés por distrito",
           "Notícias da mídia local", "Receitas do Suriname", "Troefcall e outros jogos", "Widgets para a tela de início"],
}
FAQ = {
    "en": [("Is the app really free?", "Yes. You pay nothing, there are no ads and you do not need an account."),
           ("Which phones does it work on?", "iPhones with iOS 16.4 or newer and Android phones with Android 7 or newer."),
           ("Which languages does it have?", "The app itself is in Dutch and English. Pages from the website open in the language you choose."),
           ("What if I have no internet?", "You still see what was last saved on your phone. Live information refreshes once you are back online."),
           ("What does the app know about me?", "There is no account and no tracking in the app. Your location is only used on your phone when you ask for places near you. {privacy}")],
    "nl": [("Is de app echt gratis?", "Ja. Je betaalt niets, er is geen reclame en je hebt geen account nodig."),
           ("Op welke telefoons werkt hij?", "Op iPhones met iOS 16.4 of nieuwer en op Android-telefoons met Android 7 of nieuwer."),
           ("Welke talen heeft de app?", "De app zelf is in het Nederlands en Engels. Pagina’s van de website openen in de taal die je kiest."),
           ("En als ik geen internet heb?", "Dan zie je nog wat het laatst op je telefoon is opgeslagen. Live informatie ververst zodra je weer online bent."),
           ("Wat weet de app van mij?", "De app heeft geen account en geen tracking. Je locatie wordt alleen op je telefoon gebruikt als je plekken in de buurt zoekt. {privacy}")],
    "es": [("¿La app es realmente gratis?", "Sí. No paga nada, no hay anuncios y no necesita una cuenta."),
           ("¿En qué teléfonos funciona?", "En iPhone con iOS 16.4 o posterior y en teléfonos con Android 7 o posterior."),
           ("¿En qué idiomas está?", "La app está en neerlandés e inglés. Las páginas del sitio web se abren en el idioma que elija."),
           ("¿Y si no tengo internet?", "Verá lo último que se guardó en su teléfono. La información en vivo se actualiza al volver a conectarse."),
           ("¿Qué sabe la app de mí?", "La app no tiene cuenta ni rastreo. Su ubicación solo se usa en su teléfono cuando busca lugares cercanos. {privacy}")],
    "zh": [("App 真的免费吗？", "是的。不收费，没有广告，也不需要注册账号。"),
           ("支持哪些手机？", "iOS 16.4 或更高版本的 iPhone，以及 Android 7 或更高版本的手机。"),
           ("有哪些语言？", "App 本身提供荷兰语和英语。网站页面会以您选择的语言打开。"),
           ("没有网络怎么办？", "您仍能看到手机上最后保存的内容。恢复联网后，实时信息会自动更新。"),
           ("App 会知道我的哪些信息？", "App 没有账号，也不做跟踪。只有在您查找附近地点时，位置才会在手机上使用。{privacy}")],
    "fr": [("L’app est-elle vraiment gratuite ?", "Oui. Vous ne payez rien, il n’y a pas de publicité et aucun compte n’est nécessaire."),
           ("Sur quels téléphones fonctionne-t-elle ?", "Sur les iPhone avec iOS 16.4 ou plus récent et les téléphones avec Android 7 ou plus récent."),
           ("Dans quelles langues ?", "L’app est en néerlandais et en anglais. Les pages du site s’ouvrent dans la langue de votre choix."),
           ("Et sans internet ?", "Vous voyez ce qui a été enregistré en dernier sur votre téléphone. Les informations en direct s’actualisent dès que vous êtes en ligne."),
           ("Que sait l’app de moi ?", "L’app n’a ni compte ni suivi. Votre position sert uniquement sur votre téléphone, quand vous cherchez des lieux proches. {privacy}")],
    "pt": [("O app é mesmo grátis?", "Sim. Você não paga nada, não há anúncios e não precisa de conta."),
           ("Em quais celulares funciona?", "Em iPhones com iOS 16.4 ou mais recente e em celulares com Android 7 ou mais recente."),
           ("Em quais idiomas está?", "O app está em holandês e inglês. As páginas do site abrem no idioma que você escolher."),
           ("E sem internet?", "Você ainda vê o que foi salvo por último no celular. As informações ao vivo atualizam quando você volta a ficar online."),
           ("O que o app sabe sobre mim?", "O app não tem conta nem rastreamento. Sua localização só é usada no celular quando você procura lugares por perto. {privacy}")],
}
PRIV = {"en": "Read the privacy policy.", "nl": "Lees het privacybeleid.", "es": "Lea la política de privacidad.", "zh": "查看隐私政策。",
        "fr": "Lire la politique de confidentialité.", "pt": "Leia a política de privacidade."}

CSS = """
.ap-w{max-width:1140px;margin:0 auto;padding:0 clamp(20px,5vw,48px)}
.ap-h{background:#FFD400;color:#101110;overflow:hidden}
.ap-h .ap-w{display:grid;grid-template-columns:minmax(0,1fr);gap:8px;padding-top:44px}
.ap-h h1{font-size:clamp(50px,14.5vw,104px);line-height:.94;letter-spacing:-.045em;font-weight:600;margin:0;text-wrap:balance}
.ap-sub{font-size:clamp(18px,4.7vw,22px);line-height:1.42;margin:20px 0 0;max-width:30em}
.ap-b{display:flex;flex-wrap:wrap;gap:14px;margin:26px 0 0;align-items:center}
.ap-b a{display:block;border-radius:9px;line-height:0}
.ap-b a:focus-visible{outline:3px solid #101110;outline-offset:3px}
.ap-b .as img{height:54px;width:auto}
.ap-b .gp{height:54px;overflow:hidden;position:relative}
.ap-b .gp img{position:absolute;height:auto;max-width:none}
.ap-and .ap-b .gp{order:-1}
.ap-t{font-size:15px;font-weight:600;margin:18px 0 0}
.ap-ph{margin:22px auto 0;width:min(100%,480px)}
.ap-ph img,.ap-ti img{display:block;width:100%;height:auto}
.ap-ph{margin-bottom:-54px}
.ap-qr{display:none}
.ap-g{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;padding-top:40px;padding-bottom:12px}
.ap-ti{border-radius:20px;overflow:hidden;display:flex;flex-direction:column}
.ap-tx{padding:28px 26px 0}
.ap-ti h2{font-size:clamp(34px,9vw,42px);line-height:.98;letter-spacing:-.04em;font-weight:600;margin:0;text-wrap:balance}
.ap-ti p{font-size:17px;line-height:1.45;margin:12px 0 0;max-width:24em}
.ap-im{margin-top:auto;padding-top:14px}
.ap-g .g{background:#377E3F;color:#fff}.ap-g .r{background:#B40A2D;color:#fff}.ap-g .y{background:#FFD400;color:#101110}
.ap-g .w{background:#fff;color:#101110;box-shadow:inset 0 0 0 1px var(--line)}
.ap-s{padding-top:44px}
.ap-s h2{font-size:clamp(30px,7vw,40px);letter-spacing:-.035em;line-height:1.05;font-weight:600;margin:0 0 18px;color:var(--ink)}
.ap-m{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:minmax(0,1fr);gap:0 40px}
.ap-m li{padding:13px 0;border-top:1px solid var(--line);font-size:17px;color:var(--ink)}
.ap-f details{border-top:1px solid var(--line)}
.ap-f summary{cursor:pointer;padding:15px 30px 15px 0;font-size:18px;font-weight:600;color:var(--ink);list-style:none;position:relative}
.ap-f summary::-webkit-details-marker{display:none}
.ap-f summary::after{content:"+";position:absolute;right:4px;top:11px;font-size:24px;font-weight:400}
.ap-f details[open] summary::after{content:"\\2212"}
.ap-f p{margin:0 0 18px;font-size:16.5px;line-height:1.55;max-width:44em;color:var(--ink-soft)}
.ap-f a{color:var(--forest);text-decoration:underline}
.ap-e{background:#FFD400;color:#101110;margin-top:56px;padding:52px 0 30px}
.ap-e h2{font-size:clamp(38px,10vw,68px);line-height:.96;letter-spacing:-.045em;font-weight:600;margin:0;text-wrap:balance}
.ap-l{font-size:12px;line-height:1.5;margin:40px 0 0;opacity:.72}
#pwa-bar{display:none!important}
@media(min-width:640px){.ap-g{grid-template-columns:repeat(2,minmax(0,1fr))}.ap-m{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:960px){
.ap-h .ap-w{grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:40px;padding-top:0;align-items:center}
.ap-h h1{font-size:clamp(72px,7.6vw,104px)}
.ap-ph{width:100%;max-width:500px;margin:44px 0 -90px auto}
.ap-c{padding:48px 0}
.ap-qr{display:flex;align-items:center;gap:16px;margin-top:30px;font-size:15px;line-height:1.35}
.ap-qr svg{width:92px;height:92px;flex:none;display:block}
.ap-qr span{max-width:11em}
.ap-g{grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;padding-top:56px}
.ap-ti h2{font-size:38px}
.ap-2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:64px}.ap-2 .ap-m{grid-template-columns:minmax(0,1fr)}
}
"""

JS = """(function(){
  var U=navigator.userAgent||"";
  if(/Android/i.test(U))document.documentElement.classList.add("ap-and");
  var q=new URLSearchParams(location.search), src=q.get("utm_source")||"";
  document.addEventListener("click",function(e){
    var a=e.target.closest&&e.target.closest("a[data-store]"); if(!a)return;
    try{window.gtag&&window.gtag("event","app_store_click",{app_store:a.getAttribute("data-store"),app_place:a.getAttribute("data-place"),app_source:src||"direct"});}catch(x){}
  });
})();"""

# QR code for https://exploresuriname.com/app (segno, error level M, no border)
QR = '<svg aria-hidden="true" viewBox="0 0 29 29"><path stroke="#101110" d="M0 0.5h7m1 0h3m1 0h3m2 0h2m1 0h1m1 0h7m-29 1h1m5 0h1m1 0h2m1 0h2m1 0h1m3 0h1m1 0h1m1 0h1m5 0h1m-29 1h1m1 0h3m1 0h1m2 0h1m4 0h1m3 0h1m1 0h1m1 0h1m1 0h3m1 0h1m-29 1h1m1 0h3m1 0h1m2 0h2m1 0h4m1 0h1m1 0h1m2 0h1m1 0h3m1 0h1m-29 1h1m1 0h3m1 0h1m2 0h1m7 0h4m1 0h1m1 0h3m1 0h1m-29 1h1m5 0h1m2 0h4m2 0h1m1 0h1m4 0h1m5 0h1m-29 1h7m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h1m1 0h7m-19 1h1m2 0h1m1 0h1m-15 1h1m4 0h3m2 0h1m1 0h2m1 0h2m1 0h1m1 0h1m5 0h2m-28 1h1m1 0h1m1 0h1m6 0h1m3 0h4m3 0h2m1 0h2m-27 1h1m1 0h1m1 0h2m1 0h3m5 0h1m3 0h5m1 0h1m-26 1h2m4 0h3m1 0h2m3 0h1m1 0h3m1 0h2m1 0h1m-26 1h2m2 0h3m1 0h3m4 0h1m5 0h2m2 0h1m1 0h1m-27 1h3m1 0h1m4 0h1m3 0h1m3 0h3m1 0h1m1 0h2m1 0h2m-29 1h2m2 0h3m2 0h1m3 0h1m1 0h2m1 0h1m1 0h1m2 0h1m-24 1h2m2 0h1m4 0h1m2 0h1m8 0h2m1 0h5m-25 1h1m1 0h1m1 0h3m1 0h2m1 0h1m1 0h1m3 0h1m3 0h2m-27 1h1m2 0h2m3 0h3m3 0h1m2 0h1m1 0h2m1 0h3m1 0h1m1 0h1m-29 1h2m1 0h1m2 0h4m2 0h2m1 0h2m2 0h1m4 0h1m1 0h1m1 0h1m-29 1h1m1 0h1m2 0h1m2 0h2m3 0h2m4 0h1m1 0h2m1 0h2m1 0h2m-29 1h1m5 0h1m1 0h1m1 0h1m3 0h4m2 0h5m1 0h1m1 0h1m-21 1h2m1 0h2m1 0h2m4 0h1m3 0h4m-28 1h7m1 0h1m1 0h1m1 0h5m1 0h3m1 0h1m1 0h1m-25 1h1m5 0h1m3 0h2m2 0h1m1 0h1m1 0h3m3 0h2m1 0h2m-29 1h1m1 0h3m1 0h1m2 0h2m4 0h2m2 0h6m2 0h2m-29 1h1m1 0h3m1 0h1m3 0h1m1 0h2m5 0h2m2 0h1m1 0h3m-28 1h1m1 0h3m1 0h1m3 0h1m1 0h1m2 0h1m1 0h8m1 0h2m-28 1h1m5 0h1m1 0h7m1 0h1m1 0h1m2 0h1m2 0h3m1 0h1m-29 1h7m3 0h3m2 0h1m1 0h1m1 0h1m1 0h2m1 0h1m1 0h1"/></svg>'


# The Google files carry their own empty margin; (left, top, right, bottom) of the visible badge in the 646 x 250 file.
GBOX = {"en": (41, 41, 605, 209)}


def _badges(place):
    out = {}
    for lg in LANGS:
        x0, y0, x1, y1 = GBOX.get(lg, (0, 29, 646, 221))
        k = 54 / (y1 - y0)
        out[lg] = (f'<div class="ap-b"><a class="as" href="{IOS}" data-store="ios" data-place="{place}">'
                   f'<img src="/images/app/app-store-{lg}.svg" alt="{esc(U["ios"][lg])}" height="54"></a>'
                   f'<a class="gp" style="width:{(x1 - x0) * k:.1f}px" href="{esc(ANDROID_REF)}" data-store="android" data-place="{place}">'
                   f'<img src="/images/app/google-play-{lg}.png" alt="{esc(U["and"][lg])}" width="646" height="250" '
                   f'style="width:{646 * k:.1f}px;left:{-x0 * k:.1f}px;top:{-y0 * k:.1f}px"></a></div>')
    return group(out)


def _pic(key, alt, w, h, eager=False):
    att = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    return group({lg: f'<img src="/images/app/app-{key}-{"nl" if lg == "nl" else "en"}.webp" alt="{esc(alt[lg])}" width="{w}" height="{h}"{att}>'
                  for lg in LANGS})


def _ld(site, lg):
    url = f"{site}/app"
    app = lambda os_, u, req: {"@type": "MobileApplication", "name": "Explore Suriname", "operatingSystem": os_,
                               "applicationCategory": "TravelApplication", "installUrl": u, "downloadUrl": u, "softwareRequirements": req,
                               "image": site + "/icons/icon-512.png", "inLanguage": ["nl", "en"],
                               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                               "publisher": {"@type": "Organization", "name": "Explore Suriname", "url": site + "/"}}
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": U["title"][lg], "description": U["desc"][lg],
         "inLanguage": IN_LANG[lg], "isPartOf": {"@type": "WebSite", "name": "Explore Suriname", "url": site + "/"},
         "breadcrumb": {"@id": url + "#breadcrumb"}, "datePublished": "2027-01-01"},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": U["home"][lg], "item": site + "/"},
            {"@type": "ListItem", "position": 2, "name": "App", "item": url}]},
        app("iOS", IOS, "iOS 16.4"), app("Android", ANDROID, "Android 7.0"),
    ]
    return ('<script type="application/ld+json">' + _json.dumps({"@context": "https://schema.org", "@graph": graph},
            ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>")


def _faq(lg):
    f = _nb if lg == "fr" else (lambda x: x)
    link = f'<a href="privacy.html">{esc(PRIV[lg])}</a>'
    return "".join(f'<details><summary>{esc(f(q))}</summary><p>{esc(f(a)).replace("{privacy}", link)}</p></details>' for q, a in FAQ[lg])


def build_app_page(ctx):
    site = ctx["SITE_URL"]
    url = f"{site}/app"
    og = f"{site}/images/og-pages/app.jpg"
    t, d = U["title"], U["desc"]
    head = (ctx["PAGE_HEAD"]
            + f'\n  <title translate="no" data-l10n="{_lj(t)}">{esc(t["en"])}</title>'
            + f'\n  <meta name="description" content="{esc(d["en"])}" data-l10n-content="{_lj(d)}">'
            + f'\n  <link rel="canonical" href="{url}">'
            + '\n  <meta property="og:type" content="website">\n  <meta property="og:site_name" content="Explore Suriname">'
            + f'\n  <meta property="og:url" content="{url}">'
            + f'\n  <meta property="og:title" content="{esc(t["en"])}" data-l10n-content="{_lj(t)}">'
            + f'\n  <meta property="og:description" content="{esc(d["en"])}" data-l10n-content="{_lj(d)}">'
            + f'\n  <meta property="og:image" content="{og}">\n  <meta name="twitter:card" content="summary_large_image">'
            + f'\n  <meta name="twitter:title" content="{esc(t["en"])}" data-l10n-content="{_lj(t)}">'
            + f'\n  <meta name="twitter:description" content="{esc(d["en"])}" data-l10n-content="{_lj(d)}">'
            + f'\n  <meta name="twitter:image" content="{og}">'
            + "\n  <style>" + CSS + "</style>\n</head>")
    hero = ('<section class="ap-h"><div class="ap-w"><div class="ap-c">' + tx(U["h1"], "h1") + tx(U["sub"], "p", "ap-sub")
            + _badges("hero") + tx(U["trust"], "p", "ap-t")
            + f'<div class="ap-qr">{QR}{tx(U["scan"])}</div></div>'
            + f'<div class="ap-ph">{_pic("hero", U["hero_alt"], 960, 1218, True)}</div></div></section>')
    tiles = "".join(f'<section class="ap-ti {c}"><div class="ap-tx">{tx(q, "h2")}{tx(a, "p")}</div><div class="ap-im">{_pic(k, q, 840, 747)}</div></section>'
                    for k, c, q, a in TILES)
    more = group({lg: '<ul class="ap-m">' + "".join(f"<li>{esc(_nb(x) if lg == 'fr' else x)}</li>" for x in MORE[lg]) + "</ul>" for lg in LANGS})
    body = (hero + f'<main><div class="ap-w ap-g">{tiles}</div>'
            + f'<div class="ap-w ap-2"><section class="ap-s">{tx(U["more"], "h2")}{more}</section>'
            + f'<section class="ap-s ap-f">{tx(U["faq"], "h2")}' + group({lg: _faq(lg) + _ld(site, lg) for lg in LANGS}) + "</section></div>"
            + f'<section class="ap-e"><div class="ap-w">{tx(U["end"], "h2")}{_badges("end")}{tx(U["legal"], "p", "ap-l")}</div></section></main>')
    return {"app.html": head + '\n<body class="overflow-x-hidden">\n' + ctx["nav_html"]("app") + body + "\n"
            + ctx["footer_html"]() + "\n<script>" + JS + "</script>\n</body>\n</html>"}
