#!/usr/bin/env python3
"""
i18n build stage for ExploreSuriname.

Runs AFTER generate.py. Reads the built English site and emits /nl/ and /es/
trees, and finalizes per-page hreflang/canonical on every tree (incl. English).

Translation comes only from the committed cache (translations.json); this stage
never calls the network, so the 15-min rebuild loop stays deterministic. Any
segment missing from the cache falls back to English, so the site never breaks.

Incremental: the NL/ES output for a page depends only on the raw English HTML,
translations.json, this file, and exploresuriname_listings.json (PROTECTED names).
i18n_build_cache.json records the md5 of each English page as generate.py emitted
it; on the next run, pages whose md5 is unchanged keep their existing /nl/ and
/es/ files instead of being re-parsed and re-translated. Any change to the three
global inputs invalidates the whole cache. English pages are ALWAYS re-finalized
(generate.py strips hreflang + the switcher every run), so the segment inventory
stays complete even on a fully cached run.

Usage:
    python3 build_i18n.py            # use cache (production / CI)
    python3 build_i18n.py --stub     # fake [nl]/[es] prefixes, no cache needed (dev)
    python3 build_i18n.py --only "index.html,restaurants.html"   # subset (dev)
    python3 build_i18n.py --jobs 1   # serial (default: one worker per CPU)
    python3 build_i18n.py --no-cache # force a full rebuild, ignore i18n_build_cache.json
"""
import json, re, sys, shutil, os, time, hashlib
from pathlib import Path
import multiprocessing
from bs4 import BeautifulSoup, NavigableString, Comment

ROOT     = Path(__file__).parent
SITE_URL = "https://exploresuriname.com"

def serialize(soup):
    """str(soup) but restore camelCase SVG attrs that lxml lowercases (viewBox)."""
    return str(soup).replace("viewbox=", "viewBox=")

# code -> (html lang attr, og:locale)
LANGS   = {"en": ("en", "en_US"), "nl": ("nl", "nl_NL"), "es": ("es", "es_ES"),
           "zh": ("zh-Hans", "zh_CN"),      # Simplified Chinese, published under /zh/
           "fr": ("fr", "fr_FR"),           # French, published under /fr/
           "pt": ("pt-BR", "pt_BR")}        # Brazilian Portuguese, published under /pt/
TARGETS = ["nl", "es", "zh", "fr", "pt"]     # generated subtrees (en stays at root)
ALL_LANGS = ["en"] + TARGETS
# hreflang / inLanguage code per tree (the URL prefix stays the short code: /zh/, /pt/)
HREFLANG = {"en": "en", "nl": "nl", "es": "es", "zh": "zh-Hans", "fr": "fr", "pt": "pt-BR"}
# Hand-translated trees: never machine-filled. (Machine translation is no longer
# used at all; every language is written into translations.json by hand.)
HAND_LANGS = ("zh", "fr", "pt")
FP = ("fr", "pt")

CACHE_FILE = ROOT / "translations.json"

# ── flags ────────────────────────────────────────────────────────────────────
STUB     = "--stub" in sys.argv
NO_CACHE = "--no-cache" in sys.argv
ONLY = None
JOBS = 0                                     # 0 = one worker per CPU
for i, a in enumerate(sys.argv):
    if a == "--only" and i + 1 < len(sys.argv):
        ONLY = set(sys.argv[i + 1].split(","))
    if a == "--jobs" and i + 1 < len(sys.argv):
        JOBS = max(1, int(sys.argv[i + 1]))

# ── do-not-translate dictionary (proper nouns from listings data) ─────────────
def load_protected():
    prot = set()
    try:
        data = json.load(open(ROOT / "exploresuriname_listings.json", encoding="utf-8"))
    except FileNotFoundError:
        return prot
    for b in data:
        for k in ("name", "address", "phone", "website", "email"):
            v = (b.get(k) or "").strip()
            if v:
                prot.add(v)
    return prot

PROTECTED = load_protected()

# Brand names that must never be translated (news sources etc.).
BRANDS_NO_TRANSLATE = {
    "Starnieuws", "De Ware Tijd", "Waterkant", "OilNow", "Offshore Energy",
    "Rigzone", "Google News", "Staatsolie",
}
PROTECTED |= BRANDS_NO_TRANSLATE

# District names are proper nouns. MT mangles the short ones — "Para" came back
# as "Par." in the NL district dropdowns on submit-business.html and
# submit-event.html. The posted <option value> was always correct, but the label
# the user reads was not.
DISTRICTS_NO_TRANSLATE = {
    "Paramaribo", "Wanica", "Commewijne", "Saramacca", "Nickerie",
    "Coronie", "Marowijne", "Para", "Brokopondo", "Sipaliwini",
}
PROTECTED |= DISTRICTS_NO_TRANSLATE

PHONE_RE = re.compile(r'^[\+\d][\d\s\-\(\)/]{5,}$')
CODE_RE  = re.compile(r'^[A-Z]{2,5}$')                 # currency/IATA codes
NUM_RE   = re.compile(r'^[\d\s.,:%–\-+/x×]+$')         # pure numeric/symbolic
URL_RE   = re.compile(r'^(https?://|www\.|@|#)')
TELLINE_RE = re.compile(r'^(?:Tel|Phone|WhatsApp)\.?:?\s*[\+\d][\d\s\-\(\)/]{5,}$', re.I)
EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$')
SKIP_PARENTS = {"script", "style", "code", "kbd", "samp", "noscript", "svg"}
BRAND_RE = re.compile(r'items-baseline')      # the ExploreSuriname logo anchor

BRAND_WORDS = {"Explore", "Suriname", "ExploreSuriname"}
SERIF_RE = re.compile(r'serif')
def _anc_class(node, rx, name=None):
    """True if an ancestor (named `name`, if given) has a class matching rx.
    Same result as node.find_parent(name, class_=rx), without bs4's generic
    filter machinery (that cost ~25% of every page's localize, Dec 2026). rx is
    tried on each class and on the joined class string, as bs4 does."""
    for p in node.parents:
        if name is not None and p.name != name:
            continue
        c = p.attrs.get("class") if getattr(p, "attrs", None) else None
        if c is None:
            continue
        vals = c if isinstance(c, list) else [c]
        if any(rx.search(v) for v in vals) or rx.search(" ".join(vals)):
            return True
    return False


def in_brand(node):
    # nav logo anchor
    if _anc_class(node, BRAND_RE, "a"):
        return True
    # serif wordmark parts ("Explore"/"Suriname") in nav or footer — keep brand intact.
    # (the hero is a single combined "Explore Suriname" string, so it is NOT matched)
    if str(node).strip() in BRAND_WORDS and _anc_class(node, SERIF_RE):
        return True
    return False

def no_translate(node):
    """
    Honour the standard HTML translate="no" attribute on any ancestor. Used by
    the marketplace: an ad page's chrome should appear in Dutch and Spanish, but
    the seller's own words must not go through MT (most are already Dutch, and
    round-tripping them produces nonsense).
    Same result as node.find_parent(attrs={"translate": "no"}), done as a plain
    walk up the tree (translate is a single-valued attribute).
    """
    for p in node.parents:
        a = getattr(p, "attrs", None)
        if a and a.get("translate") == "no":
            return True
    return False


def translatable(s: str) -> bool:
    t = s.strip()
    if len(t) < 2:                 return False
    if not re.search(r'[A-Za-z]', t): return False
    if NUM_RE.match(t):            return False
    if PHONE_RE.match(t):          return False
    if TELLINE_RE.match(t):        return False   # "Tel: +597 123456"
    if EMAIL_RE.match(t):          return False
    if CODE_RE.match(t):           return False
    if URL_RE.match(t):            return False
    if t in PROTECTED:             return False
    return True

# ── translation cache: {source_text: {"nl": "...", "es": "..."}} ──────────────
cache = {}
if CACHE_FILE.exists():
    cache = json.load(open(CACHE_FILE, encoding="utf-8"))

# Event pages (Oct 2026): /event-<id>, /events-this-weekend and the new
# events.html title. Hand-written for every language (zh/fr/pt are never
# machine-filled). translations.json wins wherever it has the same key.
_EVENT_PAGE_I18N = {
    "Events in Suriname {#}: What's On This Week | Explore Suriname": {
        "nl": "Evenementen in Suriname {#}: agenda en wat te doen deze week",
        "es": "Eventos en Surinam {#}: qué hacer esta semana | Explore Suriname",
        "zh": "{#} 年苏里南活动：本周看点 | Explore Suriname",
        "fr": "Événements au Suriname en {#}\u00a0: que faire cette semaine | Explore Suriname",
        "pt": "Eventos no Suriname em {#}: o que fazer esta semana | Explore Suriname"},
    "What's on in Suriname this week: parties, concerts, markets and festivals in Paramaribo and beyond, plus every public holiday in {#}. Listing your event is free.": {
        "nl": "Wat te doen in Suriname deze week: feesten, concerten, markten en festivals in Paramaribo en daarbuiten, plus alle feestdagen in {#}. Je evenement aanmelden is gratis.",
        "es": "Qué hacer en Surinam esta semana: fiestas, conciertos, mercados y festivales en Paramaribo y alrededores, además de todos los feriados de {#}. Publicar tu evento es gratis.",
        "zh": "本周苏里南有什么活动：帕拉马里博及各地的派对、音乐会、集市和节庆，以及 {#} 年全部法定假日。免费发布您的活动。",
        "fr": "Que faire au Suriname cette semaine\u00a0: soirées, concerts, marchés et festivals à Paramaribo et ailleurs, ainsi que tous les jours fériés de {#}. Inscrire votre événement est gratuit.",
        "pt": "O que fazer no Suriname esta semana: festas, shows, feiras e festivais em Paramaribo e arredores, além de todos os feriados de {#}. Divulgar seu evento é grátis."},
    # 1 Dec 2026: English title names Paramaribo; other languages keep their
    # current (ranking) titles word for word.
    # 27 to 31 December: both years ("2026/2027")
    "Events in Suriname {#}/{#}: What's On in Paramaribo This Week": {
        "nl": "Evenementen in Suriname {#}/{#}: agenda en wat te doen deze week",
        "es": "Eventos en Surinam {#}/{#}: qué hacer esta semana | Explore Suriname",
        "zh": "{#}/{#} 年苏里南活动：本周看点 | Explore Suriname",
        "fr": "Événements au Suriname en {#}/{#}\u00a0: que faire cette semaine | Explore Suriname",
        "pt": "Eventos no Suriname em {#}/{#}: o que fazer esta semana | Explore Suriname",
    },
    "Events in Suriname {#}: What's On in Paramaribo This Week": {
        "nl": "Evenementen in Suriname {#}: agenda en wat te doen deze week",
        "es": "Eventos en Surinam {#}: qué hacer esta semana | Explore Suriname",
        "zh": "{#} 年苏里南活动：本周看点 | Explore Suriname",
        "fr": "Événements au Suriname en {#}\u00a0: que faire cette semaine | Explore Suriname",
        "pt": "Eventos no Suriname em {#}: o que fazer esta semana | Explore Suriname"},
    "Events in Suriname": {"nl": "Evenementen in Suriname", "es": "Eventos en Surinam", "zh": "苏里南活动",
                           "fr": "Événements au Suriname", "pt": "Eventos no Suriname"},
    "Coming up:": {"nl": "Op de agenda:", "es": "Próximamente:", "zh": "即将举行：",
                   "fr": "À venir\u00a0:", "pt": "Em breve:"},
    "Event page": {"nl": "Evenementpagina", "es": "Página del evento", "zh": "活动页面",
                   "fr": "Page de l\u2019événement", "pt": "Página do evento"},
    "Event": {"nl": "Evenement", "es": "Evento", "zh": "活动", "fr": "Événement", "pt": "Evento"},
    "What\u2019s on in Suriname this weekend": {
        "nl": "Wat te doen in Suriname dit weekend", "es": "Qué hacer en Surinam este fin de semana",
        "zh": "本周末苏里南活动", "fr": "Que faire au Suriname ce week-end",
        "pt": "O que fazer no Suriname neste fim de semana"},
    "What's on in Suriname this weekend | Explore Suriname": {
        "nl": "Wat te doen in Suriname dit weekend | Explore Suriname",
        "es": "Qué hacer en Surinam este fin de semana | Explore Suriname",
        "zh": "本周末苏里南活动 | Explore Suriname",
        "fr": "Que faire au Suriname ce week-end | Explore Suriname",
        "pt": "O que fazer no Suriname neste fim de semana | Explore Suriname"},
    "Parties, concerts, markets, runs and festivals in Suriname this weekend, updated every day. Dates, times, venues and flyers for Paramaribo and beyond.": {
        "nl": "Feesten, concerten, markten, hardloopwedstrijden en festivals in Suriname dit weekend, elke dag bijgewerkt. Data, tijden, locaties en flyers voor Paramaribo en daarbuiten.",
        "es": "Fiestas, conciertos, mercados, carreras y festivales en Surinam este fin de semana, actualizado cada día. Fechas, horarios, lugares y flyers de Paramaribo y alrededores.",
        "zh": "本周末苏里南的派对、音乐会、集市、跑步活动和节庆，每日更新。帕拉马里博及各地活动的日期、时间、地点和海报。",
        "fr": "Soirées, concerts, marchés, courses et festivals au Suriname ce week-end, mis à jour chaque jour. Dates, horaires, lieux et affiches à Paramaribo et ailleurs.",
        "pt": "Festas, shows, feiras, corridas e festivais no Suriname neste fim de semana, atualizado todos os dias. Datas, horários, locais e flyers de Paramaribo e arredores."},
    "This weekend in Suriname": {"nl": "Dit weekend in Suriname", "es": "Este fin de semana en Surinam",
                                 "zh": "苏里南本周末", "fr": "Ce week-end au Suriname",
                                 "pt": "Neste fim de semana no Suriname"},
    "Everything listed for the weekend, from club nights and concerts to markets, runs and family days. Tap an event for the time, the venue and the flyer.": {
        "nl": "Alles wat er dit weekend op de agenda staat, van clubavonden en concerten tot markten, hardloopwedstrijden en familiedagen. Tik op een evenement voor de tijd, de locatie en de flyer.",
        "es": "Todo lo programado para el fin de semana, desde noches de club y conciertos hasta mercados, carreras y días en familia. Toca un evento para ver la hora, el lugar y el flyer.",
        "zh": "本周末的全部活动，从夜店派对、音乐会到集市、跑步和亲子活动。点击活动即可查看时间、地点和海报。",
        "fr": "Tout ce qui est prévu ce week-end, des soirées en club et concerts aux marchés, courses et journées en famille. Touchez un événement pour voir l\u2019heure, le lieu et l\u2019affiche.",
        "pt": "Tudo o que está programado para o fim de semana, de noites de balada e shows a feiras, corridas e programas em família. Toque em um evento para ver o horário, o local e o flyer."},
    "Nothing is listed for this weekend yet. Here is what is coming up next.": {
        "nl": "Voor dit weekend staat nog niets op de agenda. Dit komt er hierna aan.",
        "es": "Todavía no hay nada programado para este fin de semana. Esto es lo que viene después.",
        "zh": "本周末暂无活动。以下是接下来的活动。",
        "fr": "Rien n\u2019est encore prévu pour ce week-end. Voici ce qui arrive ensuite.",
        "pt": "Ainda não há nada programado para este fim de semana. Veja o que vem a seguir."},
    "Coming up next": {"nl": "Binnenkort", "es": "Próximamente", "zh": "即将举行",
                       "fr": "Prochainement", "pt": "Em breve"},
    "More events around this date": {"nl": "Meer evenementen rond deze datum",
                                     "es": "Más eventos en torno a esta fecha",
                                     "zh": "同期其他活动", "fr": "Autres événements autour de cette date",
                                     "pt": "Mais eventos perto desta data"},
    "More events in Suriname": {"nl": "Meer evenementen in Suriname", "es": "Más eventos en Surinam",
                                "zh": "苏里南更多活动", "fr": "Plus d\u2019événements au Suriname",
                                "pt": "Mais eventos no Suriname"},
    "See the full events calendar": {"nl": "Bekijk de volledige evenementenkalender",
                                     "es": "Ver el calendario completo de eventos",
                                     "zh": "查看完整活动日历",
                                     "fr": "Voir tout le calendrier des événements",
                                     "pt": "Ver a agenda completa de eventos"},
}
for _k, _v in _EVENT_PAGE_I18N.items():
    _e = cache.setdefault(_k, {})
    for _lg, _t in _v.items():
        if not _e.get(_lg):
            _e[_lg] = _t


# ── per-page translation dependencies (19 Oct 2026) ───────────────────────────
# translations.json used to be part of the build cache key, so every upload of it
# rebuilt all ~8,000 pages in 5 languages (8.5 min in CI instead of ~1 min).
# Now, while a page is localized, every cache key it looks up is recorded (hits
# AND misses, so a key added later counts too; "\x00P<prefix>" stands for a
# prefix scan in _prefix_key). The build cache keeps a fingerprint of those
# entries per page, and a page is rebuilt only when that fingerprint moves.
class _DepCache(dict):
    __slots__ = ()

    def get(self, k, d=None):
        if _DEPS is not None:
            _DEPS.add(k)
        return dict.get(self, k, d)

    def __getitem__(self, k):
        if _DEPS is not None:
            _DEPS.add(k)
        return dict.__getitem__(self, k)

    def __contains__(self, k):
        if _DEPS is not None:
            _DEPS.add(k)
        return dict.__contains__(self, k)


_DEPS = None                 # set while a page is being localized, else None
_PREFIX_DEP = "\x00P"
cache = _DepCache(cache)
_ENTRY_MD5 = {}


def _entry_md5(k: str) -> str:
    v = _ENTRY_MD5.get(k)
    if v is None:
        if k.startswith(_PREFIX_DEP):
            import bisect
            global _SORTED_KEYS
            if _SORTED_KEYS is None:
                _SORTED_KEYS = sorted(dict.keys(cache))
            pre = k[len(_PREFIX_DEP):]
            i = bisect.bisect_left(_SORTED_KEYS, pre)
            hit = []
            while i < len(_SORTED_KEYS) and _SORTED_KEYS[i].startswith(pre):
                hit.append([_SORTED_KEYS[i], dict.get(cache, _SORTED_KEYS[i])])
                i += 1
            val = hit
        else:
            val = dict.get(cache, k)
        v = hashlib.md5(json.dumps(val, sort_keys=True, ensure_ascii=False)
                        .encode("utf-8", "surrogatepass")).hexdigest()[:16]
        _ENTRY_MD5[k] = v
    return v


_DEP_NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")      # same as _NUM_RE (defined further down)


def dep_closure(keys) -> set:
    """keys plus the variants tr() derives from them (trailing ".", {#} number
    template). Those need not be stored per page: they are recomputed here."""
    out = set(keys)
    todo = list(out)
    while todo:
        k = todo.pop()
        if k.startswith(_PREFIX_DEP):
            continue
        new = []
        if k and k[-1] not in ".!?\u2026\u3002":
            new.append(k + ".")
        if _DEP_NUM_RE.search(k):
            new.append(_DEP_NUM_RE.sub("{#}", k))
        for n in new:
            if n not in out:
                out.add(n)
                todo.append(n)
    return out


def dep_digest(keys) -> str:
    """Fingerprint of the translations.json entries behind these keys."""
    h = hashlib.md5()
    for k in sorted(keys):
        h.update(k.encode("utf-8", "surrogatepass"))
        h.update(b"\x01")
        h.update(_entry_md5(k).encode())
        h.update(b"\x02")
    return h.hexdigest()

# Event page titles: "<name> – <date> | Events in Suriname". The date part is
# localized like the date lines on events.html; the name uses the cache when it
# has a translation (festival names), otherwise it stays as it is.
_EVP_TITLE_SUFFIX = {"nl": "Evenementen in Suriname", "es": "Eventos en Surinam",
                     "zh": "苏里南活动", "fr": "Événements au Suriname", "pt": "Eventos no Suriname"}

# ── incremental build cache: {english page -> md5 of generate.py's output} ────
# Lives in data/ on purpose: update.yml already does `git add data/`, so the
# cache persists between CI runs without touching the workflow.
BUILD_CACHE_FILE = ROOT / "data" / "i18n_build_cache.json"

def _file_md5(path: Path) -> str:
    try:
        return hashlib.md5(path.read_bytes()).hexdigest()
    except OSError:
        return ""

def build_key() -> str:
    """Hash of everything that changes NL/ES output for an UNCHANGED English page.

    build_i18n.py      -> switcher markup, hreflang, JSON-LD rules, this logic
    listings json      -> PROTECTED (business names/addresses never translated)

    translations.json is NOT in the key (19 Oct 2026): each page carries a
    fingerprint of the entries it looked up (dep_digest), so an upload rebuilds
    only the pages it changes.

    If any of these moves, every page is rebuilt. That is the intended blunt
    instrument: a nav or template change also changes every English page, so the
    per-page hashes would all miss anyway.
    """
    h = hashlib.md5()
    for name in ("build_i18n.py", "exploresuriname_listings.json"):
        h.update(name.encode())
        h.update(_file_md5(ROOT / name).encode())
    h.update("|".join(sorted(TARGETS)).encode())
    return h.hexdigest()

def load_build_cache(key: str) -> dict:
    # --stub writes fake text into nl/es; never let that be recorded as current.
    if STUB or NO_CACHE:
        return {}
    try:
        data = json.loads(BUILD_CACHE_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}
    if data.get("key") != key:
        return {}
    global FF_META
    FF_META = data.get("ff") or {}
    return data.get("pages") or {}

# Flora & Fauna incremental build (see flora_fauna_pages.ff_mark): per finished
# page [source md5, segments, partial languages or None], from the last build.
# Only filled when the build cache key matches, so a change to this script
# rebuilds everything. A finished page is also rebuilt when the translations it
# looked up last time changed (dep_digest in its build cache entry).
FF_META = {}

try:
    from flora_fauna_pages import ff_marker, ff_mark
except Exception:          # section missing: nothing is ever skipped
    ff_marker = ff_mark = None


def ff_skippable(rel, mk, known):
    """A finished section page from the last build that nothing has changed since."""
    if not mk or mk[0] != "built" or known.get(rel) is None:
        return None
    info = FF_META.get(rel)
    if not info or info[0] != mk[1]:
        return None
    entry = known.get(rel)
    if not (isinstance(entry, list) and len(entry) == 3
            and entry[1] == dep_digest(dep_closure(set(info[1]) | set(entry[2])))):
        return None          # translations it looked up changed
    langs = info[2] or ALL_LANGS
    if not all((ROOT / lg / rel).exists() for lg in TARGETS if lg in langs):
        return None
    return info


def ff_restore_sources(known):
    """Finished section pages this build cannot vouch for get their fresh source
    back (generate.py left them alone because their source did not change)."""
    root = ROOT / "flora-fauna"
    if ff_marker is None or not root.is_dir():
        return 0
    stale = []
    for p in root.rglob("index.html"):
        try:
            with open(p, encoding="utf-8") as fh:
                mk = ff_marker(fh.read(8192))
        except OSError:
            continue
        rel = p.relative_to(ROOT).as_posix()
        if mk and mk[0] == "built" and ff_skippable(rel, mk, known) is None:
            stale.append((p, rel))
    if not stale:
        return 0
    from flora_fauna_pages import build_flora_fauna_pages
    fresh, _files = build_flora_fauna_pages()
    n = 0
    for p, rel in stale:
        html = fresh.get(rel)
        if html is None:
            continue           # page no longer exists; generate.py removes it
        p.write_text(ff_mark(html)[0], encoding="utf-8")
        n += 1
    return n

_NUM_RE = re.compile(r"\d+(?:[.,]\d+)*")
_IN_PLACE_RE = re.compile(r"(.{2,90}?) in (Paramaribo|Para|Suriname|Wanica|Nickerie|Commewijne|Lelydorp|"
                          r"Saramacca|Marowijne|Brokopondo|Coronie|Sipaliwini|Moengo|Albina)")
# Listing <title>/og:title: "Name, Bakery in Paramaribo | Explore Suriname". The
# type label comes from generate._SEO_TYPE_LABEL; it was left English on /nl/ and
# /es/ (the whole title was shielded as a business name). Keep in sync with that dict.
_TYPE_I18N = {
    "Asian Restaurant": ("Aziatisch restaurant", "restaurante asiático"),
    "Auto Services": ("autoservice", "servicios automotrices"),
    "Bakery": ("bakkerij", "panadería"),
    "Bank": ("bank", "banco"),
    "Bar & Lounge": ("bar & lounge", "bar y lounge"),
    "Beauty Salon": ("schoonheidssalon", "salón de belleza"),
    "Café": ("café", "cafetería"),
    "Casino Hotel": ("casinohotel", "hotel casino"),
    "Cleaning Services": ("schoonmaakbedrijf", "servicios de limpieza"),
    "Crafts & Souvenirs": ("ambacht & souvenirs", "artesanía y recuerdos"),
    "Eco Lodge": ("ecolodge", "ecolodge"),
    "Electronics Store": ("elektronicawinkel", "tienda de electrónica"),
    "Entertainment Venue": ("uitgaansgelegenheid", "lugar de ocio"),
    "Events & Party": ("evenementen & feesten", "eventos y fiestas"),
    "Fashion Store": ("kledingwinkel", "tienda de moda"),
    "Fast Food Restaurant": ("fastfoodrestaurant", "comida rápida"),
    "Furniture Store": ("meubelwinkel", "tienda de muebles"),
    "Garden Centre": ("tuincentrum", "centro de jardinería"),
    "Guesthouse": ("gastenverblijf", "casa de huéspedes"),
    "Gym & Wellness": ("sportschool & wellness", "gimnasio y bienestar"),
    "Health & Beauty Store": ("drogisterij", "tienda de salud y belleza"),
    "Hospital & Clinic": ("ziekenhuis & kliniek", "hospital y clínica"),
    "Hotel": ("hotel", "hotel"),
    "Industry & Energy": ("industrie & energie", "industria y energía"),
    "Insurance": ("verzekeraar", "seguros"),
    "Italian Restaurant": ("Italiaans restaurant", "restaurante italiano"),
    "Jewellery & Optician": ("juwelier & opticien", "joyería y óptica"),
    "Museum": ("museum", "museo"),
    "Nature Park": ("natuurpark", "parque natural"),
    "Pharmacy": ("apotheek", "farmacia"),
    "Professional Services": ("zakelijke dienstverlening", "servicios profesionales"),
    "Real Estate": ("makelaardij", "inmobiliaria"),
    "Resort": ("resort", "resort"),
    "Restaurant": ("restaurant", "restaurante"),
    "School": ("school", "escuela"),
    "Security Services": ("beveiligingsbedrijf", "servicios de seguridad"),
    "Shopping Mall": ("winkelcentrum", "centro comercial"),
    "Market": ("markt", "mercado"),
    "Specialty Store": ("speciaalzaak", "tienda especializada"),
    "Supermarket": ("supermarkt", "supermercado"),
    "Surinamese Restaurant": ("Surinaams restaurant", "restaurante surinamés"),
    "Tech & Media": ("tech & media", "tecnología y medios"),
    "Telecom Provider": ("telecomaanbieder", "operador de telecomunicaciones"),
    "Tour Operator": ("touroperator", "operador turístico"),
    "Travel Agency": ("reisbureau", "agencia de viajes"),
    "Veterinary & Livestock Supplies": ("dierenarts- & veebenodigdheden", "suministros veterinarios y ganaderos"),
    "Veterinary Clinic": ("dierenkliniek", "clínica veterinaria"),
}
# Oct 2026 grouped taxonomy (generate._SEO_TYPE_LABEL additions).
# Eat & Drink cuisine types (Oct 2026)
_TYPE_I18N.update({
    'Roti Shop': ('rotishop', 'tienda de roti'),
    'Javanese Restaurant': ('Javaans restaurant', 'restaurante javanés'),
    'Chinese Restaurant': ('Chinees restaurant', 'restaurante chino'),
    'Japanese Restaurant': ('Japans restaurant', 'restaurante japonés'),
    'Indian Restaurant': ('Indiaas restaurant', 'restaurante indio'),
    'Grill & Steakhouse': ('grill & steakhouse', 'parrilla y asador'),
    'Latin American Restaurant': ('Latijns-Amerikaans restaurant', 'restaurante latinoamericano'),
})
_TYPE_I18N.update({
    'Accountant': ('accountantskantoor', 'contable'),
    'Airline & Aviation': ('luchtvaartmaatschappij', 'aerolínea y aviación'),
    'Auto Parts Store': ('auto-onderdelenwinkel', 'tienda de repuestos'),
    'Books & Office Supplies': ('boekhandel & kantoorartikelen', 'librería y papelería'),
    'Building Materials': ('bouwmaterialen', 'materiales de construcción'),
    'Meat & Fish Shop': ('slagerij & visboer', 'carnicería y pescadería'),
    'Car Dealer': ('autodealer', 'concesionario de autos'),
    'Construction Company': ('bouwbedrijf', 'empresa constructora'),
    'Consultancy': ('adviesbureau', 'consultoría'),
    'Dance & Music School': ('dans- & muziekschool', 'escuela de danza y música'),
    'Design & Print': ('ontwerp & drukwerk', 'diseño e impresión'),
    'Drinks & Liquor Store': ('drankenhandel & slijterij', 'tienda de bebidas y licores'),
    'Garden & Pest Control': ('tuin & ongediertebestrijding', 'jardín y control de plagas'),
    'IT Company': ('IT-bedrijf', 'empresa de TI'),
    'Industrial Company': ('industriebedrijf', 'empresa industrial'),
    'Media Company': ('mediabedrijf', 'empresa de medios'),
    'Mining Company': ('mijnbouwbedrijf', 'empresa minera'),
    'Notary & Law Firm': ('notariaat & advocatenkantoor', 'notaría y bufete'),
    'Oil & Gas Company': ('olie- & gasbedrijf', 'empresa de petróleo y gas'),
    'Repairs & Trades': ('reparatie & vakmensen', 'reparaciones y oficios'),
    'Shipping & Logistics': ('verzending & logistiek', 'envíos y logística'),
    'Sports & Outdoor Store': ('sport- & outdoorwinkel', 'tienda de deportes y aire libre'),
    'Taxi & Car Rental': ('taxi & autoverhuur', 'taxi y alquiler de autos'),
    'Gas Station': ('tankstation', 'gasolinera'),
    'Toy & Gift Shop': ('speelgoed- & cadeauwinkel', 'juguetería y tienda de regalos'),
    'Training Centre': ('opleidingscentrum', 'centro de formación'),
    'Wholesaler & Importer': ('groothandel & importeur', 'mayorista e importador'),
    # Health split (26 Oct 2026)
    'Doctor': ('arts', 'médico'),
    'Dentist': ('tandarts', 'dentista'),
    'Psychologist & Therapist': ('psycholoog & therapeut', 'psicólogo y terapeuta'),
    'Physiotherapist': ('fysiotherapeut', 'fisioterapeuta'),
    'Medical Supplies & Lab': ('medische benodigdheden & lab', 'suministros médicos y laboratorio'),
})
_PLACES = ("Paramaribo|Para|Suriname|Wanica|Nickerie|Commewijne|Lelydorp|"
           "Saramacca|Marowijne|Brokopondo|Coronie|Sipaliwini|Moengo|Albina")
_TITLE_RE = re.compile(r"(.{2,90}?)(?:, (" + "|".join(re.escape(k) for k in sorted(_TYPE_I18N, key=len, reverse=True))
                       + r"))? in (" + _PLACES + r")( \| Explore ?Suriname)?")
_NOT_A_NAME = re.compile(r"\b(?:is|are|was|a|an|the|of|and|with|for|to|serves|offers|runs|near|from)\b")


def localize_listing_title(key: str, lang: str):
    """'Name, Bakery in Paramaribo | Explore Suriname' -> NL/ES, or None."""
    m = _TITLE_RE.fullmatch(key)
    if not m or lang not in ("nl", "es", "zh", "fr", "pt"):
        return None
    name, label, place, sfx = m.groups()
    # zh/fr/pt: a known business name may contain "and"/"of" ("Tucan Resort and Spa")
    if not (label or sfx) or (_NOT_A_NAME.search(name)
                              and not (lang in HAND_LANGS and name in PROTECTED)):
        return None
    if lang in FP:
        # "Bingo Pizza, Fast Food Restaurant in Paramaribo | Explore Suriname"
        #   -> fr "Bingo Pizza, restauration rapide à Paramaribo | Explore Suriname"
        #   -> pt "Bingo Pizza, lanchonete em Paramaribo | Explore Suriname"
        out = name + (", " + _TYPE_FP[label][0 if lang == "fr" else 1] if label else "")
        return out + " " + _fp_in(place, lang) + (sfx or "")
    if lang == "zh":
        # "Bingo Pizza, Fast Food Restaurant in Paramaribo | Explore Suriname"
        #   -> "Bingo Pizza - 帕拉马里博快餐店 | Explore Suriname"
        where = (_zh_place(place) + _TYPE_ZH.get(label, label)) if label else _zh_place(place).strip()
        return name + " - " + where + (sfx or "")
    i = 0 if lang == "nl" else 1
    out = name + (", " + _TYPE_I18N[label][i] if label else "")
    if lang == "es":
        out += " en " + ("Surinam" if place == "Suriname" else place)
    else:
        out += " in " + place
    return out + (sfx or "")


# Chinese type labels for listing titles (same keys as _TYPE_I18N).
_TYPE_ZH = {
    "Asian Restaurant": "亚洲餐厅", "Auto Services": "汽车服务", "Bakery": "面包店",
    "Bank": "银行", "Bar & Lounge": "酒吧与酒廊", "Beauty Salon": "美容院",
    "Café": "咖啡馆", "Casino Hotel": "赌场酒店", "Cleaning Services": "清洁服务",
    "Crafts & Souvenirs": "手工艺品与纪念品", "Eco Lodge": "生态旅舍",
    "Electronics Store": "电子产品店", "Entertainment Venue": "娱乐场所",
    "Events & Party": "活动与派对", "Fashion Store": "服装店", "Fast Food Restaurant": "快餐店",
    "Furniture Store": "家具店", "Garden Centre": "园艺中心", "Guesthouse": "民宿",
    "Gym & Wellness": "健身与养生", "Health & Beauty Store": "美妆健康店",
    "Hospital & Clinic": "医院与诊所", "Hotel": "酒店", "Industry & Energy": "工业与能源",
    "Insurance": "保险公司", "Italian Restaurant": "意大利餐厅",
    "Jewellery & Optician": "珠宝与眼镜店", "Museum": "博物馆", "Nature Park": "自然公园",
    "Pharmacy": "药店", "Professional Services": "专业服务", "Real Estate": "房地产",
    "Resort": "度假村", "Restaurant": "餐厅", "School": "学校",
    "Security Services": "安保服务", "Shopping Mall": "购物中心", "Market": "市场",
    "Specialty Store": "专卖店", "Supermarket": "超市",
    "Surinamese Restaurant": "苏里南餐厅", "Tech & Media": "科技与媒体",
    "Telecom Provider": "电信运营商", "Tour Operator": "旅游运营商",
    "Travel Agency": "旅行社", "Veterinary & Livestock Supplies": "兽医与畜牧用品",
    "Veterinary Clinic": "宠物医院",
}
# Oct 2026 grouped taxonomy (generate._SEO_TYPE_LABEL additions).
# Eat & Drink cuisine types (Oct 2026)
_TYPE_ZH.update({
    'Roti Shop': 'Roti 店',
    'Javanese Restaurant': '爪哇餐厅',
    'Chinese Restaurant': '中餐厅',
    'Japanese Restaurant': '日本餐厅',
    'Indian Restaurant': '印度餐厅',
    'Grill & Steakhouse': '烧烤牛排馆',
    'Latin American Restaurant': '拉美餐厅',
})
_TYPE_ZH.update({
    'Accountant': '会计师事务所',
    'Airline & Aviation': '航空公司',
    'Auto Parts Store': '汽车配件店',
    'Books & Office Supplies': '图书与办公用品店',
    'Building Materials': '建材',
    'Meat & Fish Shop': '肉类与鱼类店',
    'Car Dealer': '汽车经销商',
    'Construction Company': '建筑公司',
    'Consultancy': '咨询公司',
    'Dance & Music School': '舞蹈与音乐学校',
    'Design & Print': '设计与印刷',
    'Drinks & Liquor Store': '饮料与酒类商店',
    'Garden & Pest Control': '园艺与除虫',
    'IT Company': 'IT公司',
    'Industrial Company': '工业公司',
    'Media Company': '媒体公司',
    'Mining Company': '矿业公司',
    'Notary & Law Firm': '公证与律师事务所',
    'Oil & Gas Company': '石油天然气公司',
    'Repairs & Trades': '维修与技工',
    'Shipping & Logistics': '航运与物流',
    'Sports & Outdoor Store': '运动户外用品店',
    'Taxi & Car Rental': '出租车与租车',
    'Gas Station': '加油站',
    'Toy & Gift Shop': '玩具与礼品店',
    'Training Centre': '培训中心',
    'Wholesaler & Importer': '批发商与进口商',
    'Doctor': '医生',
    'Dentist': '牙医',
    'Psychologist & Therapist': '心理咨询师与治疗师',
    'Physiotherapist': '物理治疗师',
    'Medical Supplies & Lab': '医疗用品与实验室',
})
# French / Brazilian Portuguese type labels for listing titles (same keys as _TYPE_I18N).
_TYPE_FP = {
    "Asian Restaurant": ("restaurant asiatique", "restaurante asiático"),
    "Auto Services": ("services automobiles", "serviços automotivos"),
    "Bakery": ("boulangerie", "padaria"),
    "Bank": ("banque", "banco"),
    "Bar & Lounge": ("bar & lounge", "bar & lounge"),
    "Beauty Salon": ("salon de beauté", "salão de beleza"),
    "Café": ("café", "café"),
    "Casino Hotel": ("hôtel-casino", "hotel-cassino"),
    "Cleaning Services": ("services de nettoyage", "serviços de limpeza"),
    "Crafts & Souvenirs": ("artisanat & souvenirs", "artesanato & lembranças"),
    "Eco Lodge": ("écolodge", "ecolodge"),
    "Electronics Store": ("magasin d'électronique", "loja de eletrônicos"),
    "Entertainment Venue": ("lieu de divertissement", "casa de entretenimento"),
    "Events & Party": ("événements & fêtes", "eventos & festas"),
    "Fashion Store": ("boutique de mode", "loja de moda"),
    "Fast Food Restaurant": ("restauration rapide", "lanchonete"),
    "Furniture Store": ("magasin de meubles", "loja de móveis"),
    "Garden Centre": ("jardinerie", "loja de jardinagem"),
    "Guesthouse": ("maison d'hôtes", "pousada"),
    "Gym & Wellness": ("salle de sport & bien-être", "academia & bem-estar"),
    "Health & Beauty Store": ("parapharmacie", "loja de saúde e beleza"),
    "Hospital & Clinic": ("hôpital & clinique", "hospital & clínica"),
    "Hotel": ("hôtel", "hotel"),
    "Industry & Energy": ("industrie & énergie", "indústria & energia"),
    "Insurance": ("assurance", "seguradora"),
    "Italian Restaurant": ("restaurant italien", "restaurante italiano"),
    "Jewellery & Optician": ("bijouterie & opticien", "joalheria & ótica"),
    "Museum": ("musée", "museu"),
    "Nature Park": ("parc naturel", "parque natural"),
    "Pharmacy": ("pharmacie", "farmácia"),
    "Professional Services": ("services professionnels", "serviços profissionais"),
    "Real Estate": ("immobilier", "imobiliária"),
    "Resort": ("resort", "resort"),
    "Restaurant": ("restaurant", "restaurante"),
    "School": ("école", "escola"),
    "Security Services": ("services de sécurité", "serviços de segurança"),
    "Shopping Mall": ("centre commercial", "shopping center"),
    "Market": ("marché", "mercado"),
    "Specialty Store": ("boutique spécialisée", "loja especializada"),
    "Supermarket": ("supermarché", "supermercado"),
    "Surinamese Restaurant": ("restaurant surinamais", "restaurante surinamês"),
    "Tech & Media": ("tech & médias", "tecnologia & mídia"),
    "Telecom Provider": ("opérateur télécom", "operadora de telecomunicações"),
    "Tour Operator": ("voyagiste", "agência de turismo"),
    "Travel Agency": ("agence de voyages", "agência de viagens"),
    "Veterinary & Livestock Supplies": ("fournitures vétérinaires & d'élevage", "produtos veterinários & agropecuários"),
    "Veterinary Clinic": ("clinique vétérinaire", "clínica veterinária"),
}
# Oct 2026 grouped taxonomy (generate._SEO_TYPE_LABEL additions).
# Eat & Drink cuisine types (Oct 2026)
_TYPE_FP.update({
    'Roti Shop': ('boutique de roti', 'casa de roti'),
    'Javanese Restaurant': ('restaurant javanais', 'restaurante javanês'),
    'Chinese Restaurant': ('restaurant chinois', 'restaurante chinês'),
    'Japanese Restaurant': ('restaurant japonais', 'restaurante japonês'),
    'Indian Restaurant': ('restaurant indien', 'restaurante indiano'),
    'Grill & Steakhouse': ('grill et steakhouse', 'churrascaria e grill'),
    'Latin American Restaurant': ('restaurant latino-américain', 'restaurante latino-americano'),
})
_TYPE_FP.update({
    'Accountant': ('cabinet comptable', 'escritório de contabilidade'),
    'Airline & Aviation': ('compagnie aérienne', 'companhia aérea'),
    'Auto Parts Store': ('magasin de pièces auto', 'loja de autopeças'),
    'Books & Office Supplies': ('librairie et papeterie', 'livraria e papelaria'),
    'Building Materials': ('matériaux de construction', 'materiais de construção'),
    'Meat & Fish Shop': ('boucherie-poissonnerie', 'açougue e peixaria'),
    'Car Dealer': ('concessionnaire automobile', 'concessionária'),
    'Construction Company': ('entreprise de construction', 'construtora'),
    'Consultancy': ('cabinet de conseil', 'consultoria'),
    'Dance & Music School': ('école de danse et de musique', 'escola de dança e música'),
    'Design & Print': ('design et impression', 'design e impressão'),
    'Drinks & Liquor Store': ('caviste', 'loja de bebidas'),
    'Garden & Pest Control': ('jardin et lutte antiparasitaire', 'jardim e dedetização'),
    'IT Company': ('société informatique', 'empresa de TI'),
    'Industrial Company': ('entreprise industrielle', 'empresa industrial'),
    'Media Company': ('entreprise de médias', 'empresa de mídia'),
    'Mining Company': ('société minière', 'mineradora'),
    'Notary & Law Firm': ("notaire et cabinet d'avocats", 'cartório e escritório de advocacia'),
    'Oil & Gas Company': ('société pétrolière et gazière', 'empresa de petróleo e gás'),
    'Repairs & Trades': ('réparations et artisans', 'reparos e serviços técnicos'),
    'Shipping & Logistics': ('transport et logistique', 'transporte e logística'),
    'Sports & Outdoor Store': ('magasin de sport et plein air', 'loja de esportes e ar livre'),
    'Taxi & Car Rental': ('taxi et location de voitures', 'táxi e aluguel de carros'),
    'Gas Station': ('station-service', 'posto de gasolina'),
    'Toy & Gift Shop': ('magasin de jouets et cadeaux', 'loja de brinquedos e presentes'),
    'Training Centre': ('centre de formation', 'centro de treinamento'),
    'Wholesaler & Importer': ('grossiste et importateur', 'atacadista e importador'),
    'Doctor': ('médecin', 'médico'),
    'Dentist': ('dentiste', 'dentista'),
    'Psychologist & Therapist': ('psychologue & thérapeute', 'psicólogo & terapeuta'),
    'Physiotherapist': ('kinésithérapeute', 'fisioterapeuta'),
    'Medical Supplies & Lab': ('fournitures médicales & laboratoire', 'suprimentos médicos & laboratório'),
})


def _fp_in(place: str, lang: str) -> str:
    """'in Paramaribo' -> 'à Paramaribo' / 'em Paramaribo'; the country takes an article."""
    if place == "Suriname":
        return "au Suriname" if lang == "fr" else "no Suriname"
    return ("à " if lang == "fr" else "em ") + place


# Only the two names with a settled Chinese form are rendered in Chinese; all
# other districts/towns stay in Latin script (that is how local Chinese readers
# see them on signs and addresses).
_ZH_PLACE = {"Suriname": "苏里南", "Paramaribo": "帕拉马里博"}


def _zh_place(p: str) -> str:
    return _ZH_PLACE.get(p, p + " ")


def cap_meta_zh(v: str, n: int = 80) -> str:
    """Chinese snippets: Google shows roughly 80 CJK characters."""
    v = " ".join(v.split())
    if len(v) <= n + 1:
        return v
    head = v[:n + 1]
    dot = max(head.rfind("。"), head.rfind("！"), head.rfind("？"))
    if dot >= 40:
        return head[:dot + 1]
    return head[:n].rstrip("，、；：,;: ") + "…"


def cap_meta(v: str, n: int = 158) -> str:
    """Meta descriptions run 10-25% longer in NL/ES than the English source (and
    inherit its '…'), so they overflowed Google's ~160-char snippet. Re-cut on a
    sentence end when one falls late enough, otherwise on a word boundary."""
    v = " ".join(v.split())
    if len(v) <= n + 2:
        return v
    head = v[:n + 1]
    dot = max(head.rfind(". "), head.rfind("! "), head.rfind("? "))
    if dot >= 100:
        return head[:dot + 1]
    sp = head.rfind(" ")
    cut = head[:sp] if sp > 60 else head[:n]
    return cut.rstrip(" ,;:-–—·.…") + "…"

# ── Event dates and the short fact lines generate.py writes on event cards ────
# These change every day ("in 5 days", "Sat 3 Oct · 10pm"), so no cache key
# ever lasts. They are built from a small, fixed vocabulary, so they are
# localised by pattern instead. Anything not recognised falls back to English.
_EN_DAYS_S = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
_EN_DAYS_L = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
_EN_MON_S  = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
_EN_MON_L  = ["January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December"]
_LOC = {
    "nl": {"ds": ["ma", "di", "wo", "do", "vr", "za", "zo"],
           "dl": ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"],
           "ms": ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"],
           "ml": ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus",
                  "september", "oktober", "november", "december"]},
    "es": {"ds": ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"],
           "dl": ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"],
           "ms": ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
           "ml": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
                  "septiembre", "octubre", "noviembre", "diciembre"]},
}
_DS = "|".join(_EN_DAYS_S); _DL = "|".join(_EN_DAYS_L)
_MS = "|".join(_EN_MON_S);  _ML = "|".join(_EN_MON_L)
_TIME = r"\d{1,2}(?:[:.]\d{2})?\s?(?:[AaPp]\.?[Mm]\.?)?u?"


def _cap(t):
    return t[:1].upper() + t[1:]


_ZH_DS = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]
_ZH_DL = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]


def _zh_time(t):
    """'10pm' -> '22:00', '7.30 PM' -> '19:30'; 24-hour times are kept."""
    m = re.fullmatch(r"(\d{1,2})(?:[:.](\d{2}))?\s?([AaPp])\.?[Mm]\.?", t)
    if not m:
        return t
    h = int(m[1]) % 12 + (12 if m[3] in "Pp" else 0)
    return f"{h:02d}:{m[2] or '00'}"


def _loc_part_zh(p):
    """zh version of _loc_part(): '10月3日 周六', '2026年10月3日 星期六' …"""
    ds = lambda d: _ZH_DS[_EN_DAYS_S.index(d)]
    dl = lambda d: _ZH_DL[_EN_DAYS_L.index(d)]
    ms = lambda m: _EN_MON_S.index(m) + 1
    ml = lambda m: _EN_MON_L.index(m) + 1
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m: return f"{ms(m[3])}月{m[2]}日 {ds(m[1])}"
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) – ({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m: return f"{ms(m[5])}月{m[2]}日 {ds(m[1])} – {m[4]}日 {ds(m[3])}"
    m = re.fullmatch(rf"({_DL}) (\d{{1,2}}) ({_ML}) (\d{{4}})", p)
    if m: return f"{m[4]}年{ml(m[3])}月{m[2]}日 {dl(m[1])}"
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) to ({_DS}) (\d{{1,2}}) ({_ML}) (\d{{4}})", p)
    if m: return f"{m[6]}年{ml(m[5])}月{m[2]}日（{ds(m[1])}）至{m[4]}日（{ds(m[3])}）"
    m = re.fullmatch(rf"({_ML}) (\d{{4}})", p)
    if m: return f"{m[2]}年{ml(m[1])}月"
    m = re.fullmatch(rf"({_MS}) · ({_DS})", p)
    if m: return f"{ms(m[1])}月 · {ds(m[2])}"
    if re.fullmatch(_TIME, p):
        return _zh_time(p)
    m = re.fullmatch(r"[Ii]n (\d+) days", p)
    if m: return f"{m[1]} 天后"
    fixed = {"today": "今天", "tomorrow": "明天", "Today": "今天", "Tomorrow": "明天",
             "happening now": "正在进行", "happening now, last day": "正在进行，最后一天",
             "Happening now, last day": "正在进行，最后一天",
             "Featured": "精选", "Daily": "每天"}
    if p in fixed:
        return fixed[p]
    m = re.fullmatch(rf"(\d{{1,2}}) ({_MS}) – (\d{{1,2}}) ({_MS})", p)
    if m: return f"{ms(m[2])}月{m[1]}日 – {ms(m[4])}月{m[3]}日"
    m = re.fullmatch(rf"[Hh]appening now, until ({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m: return f"正在进行，至 {ms(m[3])}月{m[2]}日 {ds(m[1])}"
    m = re.fullmatch(rf"(\d{{1,2}}) ({_MS}) to (\d{{1,2}}) ({_MS}) (\d{{4}})", p)
    if m:
        a, z, y = ms(m[2]), ms(m[4]), int(m[5])
        return (f"{y - 1}年{a}月{m[1]}日至{y}年{z}月{m[3]}日" if a > z      # across New Year
                else f"{y}年{a}月{m[1]}日至{z}月{m[3]}日")
    m = re.fullmatch(rf"Every ((?:{_DS})(?:, (?:{_DS}))* & (?:{_DS}))(?:, next on (.+))?", p)
    if m:
        dd = [ds(x) for x in re.split(r", | & ", m[1])]
        head = "每" + "、".join(dd[:-1]) + "和" + dd[-1]
        if m[2]:
            nxt = _loc_part_zh(m[2])
            if nxt is None:
                return None
            head += f"，下一场：{nxt}"
        return head
    m = re.fullmatch(rf"Every ((?:{_DL})|(?:{_DS})(?:–(?:{_DS}))?)(?:, next on (.+))?", p)
    if m:
        w = m[1]
        if "–" in w:
            a, b = w.split("–"); wl = f"{ds(a)}至{ds(b)}"
        elif w in _EN_DAYS_L:
            wl = "周" + dl(w)[-1]
        else:
            wl = ds(w)
        head = f"每{wl}"
        if m[2]:
            nxt = _loc_part_zh(m[2])
            if nxt is None:
                return None
            head += f"，下一场：{nxt}"
        return head
    return None


# ── French / Brazilian Portuguese event dates (hand-written rules, no MT) ─────
_FP = {
    "fr": {"ds": ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."],
           "dl": ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"],
           "ms": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
           "ml": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
                  "septembre", "octobre", "novembre", "décembre"]},
    "pt": {"ds": ["seg.", "ter.", "qua.", "qui.", "sex.", "sáb.", "dom."],
           "dl": ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira",
                  "sábado", "domingo"],
           "ms": ["jan.", "fev.", "mar.", "abr.", "mai.", "jun.", "jul.", "ago.", "set.", "out.", "nov.", "dez."],
           "ml": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
                  "setembro", "outubro", "novembro", "dezembro"]},
}
_NB = "\u00a0"        # French: no-break space before ":" and inside "22 h"


def _fp_time(t, lang):
    """'10pm' -> '22 h' (fr) / '22h' (pt); '7.30 PM' -> '19 h 30' / '19h30'.
    24-hour times ('20:00') are kept as they are."""
    m = re.fullmatch(r"(\d{1,2})(?:[:.](\d{2}))?\s?([AaPp])\.?[Mm]\.?", t)
    if not m:
        return t
    h = int(m[1]) % 12 + (12 if m[3] in "Pp" else 0)
    mm = m[2] if m[2] and m[2] != "00" else ""
    if lang == "fr":
        return f"{h}{_NB}h" + (f"{_NB}{mm}" if mm else "")
    return f"{h}h{mm}"


def _fp_day(d, lang):
    """Day of month: French writes the 1st as '1er'."""
    return "1er" if lang == "fr" and int(d) == 1 else str(int(d))


def _fp_short(wd, d, mon, lang):
    """'Sat', '3', 'Oct' -> 'sam. 3 oct.' / 'sáb., 3 de out.'"""
    if lang == "fr":
        return f"{wd} {_fp_day(d, lang)} {mon}"
    return f"{wd}, {int(d)} de {mon}"


def _loc_part_fp(p, lang):
    """fr/pt version of _loc_part()."""
    L = _FP[lang]; fr = lang == "fr"
    ds = lambda d: L["ds"][_EN_DAYS_S.index(d)]
    dl = lambda d: L["dl"][_EN_DAYS_L.index(d)]
    ms = lambda m: L["ms"][_EN_MON_S.index(m)]
    ml = lambda m: L["ml"][_EN_MON_L.index(m)]
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m: return _fp_short(ds(m[1]), m[2], ms(m[3]), lang)
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) – ({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m: return (f"{ds(m[1])} {_fp_day(m[2], lang)} – {ds(m[3])} {m[4]} {ms(m[5])}" if fr
                  else f"{ds(m[1])}, {int(m[2])} – {ds(m[3])}, {int(m[4])} de {ms(m[5])}")
    m = re.fullmatch(rf"({_DL}) (\d{{1,2}}) ({_ML}) (\d{{4}})", p)
    if m: return (f"{dl(m[1])} {_fp_day(m[2], lang)} {ml(m[3])} {m[4]}" if fr
                  else f"{dl(m[1])}, {int(m[2])} de {ml(m[3])} de {m[4]}")
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) to ({_DS}) (\d{{1,2}}) ({_ML}) (\d{{4}})", p)
    if m: return (f"du {ds(m[1])} {_fp_day(m[2], lang)} au {ds(m[3])} {m[4]} {ml(m[5])} {m[6]}" if fr
                  else f"de {ds(m[1])}, {int(m[2])} a {ds(m[3])}, {int(m[4])} de {ml(m[5])} de {m[6]}")
    m = re.fullmatch(rf"({_ML}) (\d{{4}})", p)
    if m: return _cap(f"{ml(m[1])} {m[2]}" if fr else f"{ml(m[1])} de {m[2]}")
    m = re.fullmatch(rf"({_MS}) · ({_DS})", p)
    if m: return f"{ms(m[1])} · {ds(m[2])}"
    if re.fullmatch(_TIME, p):
        return _fp_time(p, lang)
    m = re.fullmatch(r"([Ii])n (\d+) days?", p)
    if m:
        n = int(m[2])
        t = (f"dans {n} jour{'s' if n > 1 else ''}" if fr else f"em {n} dia{'s' if n > 1 else ''}")
        return _cap(t) if m[1] == "I" else t
    fixed = {"today": ("aujourd'hui", "hoje"), "tomorrow": ("demain", "amanhã"),
             "Today": ("Aujourd'hui", "Hoje"), "Tomorrow": ("Demain", "Amanhã"),
             "happening now": ("en cours", "acontecendo agora"),
             "happening now, last day": ("en cours, dernier jour", "acontecendo agora, último dia"),
             "Happening now, last day": ("En cours, dernier jour", "Acontecendo agora, último dia"),
             "Featured": ("À la une", "Destaque"), "Daily": ("Tous les jours", "Diariamente")}
    if p in fixed:
        return fixed[p][0 if fr else 1]
    m = re.fullmatch(rf"(\d{{1,2}}) ({_MS}) – (\d{{1,2}}) ({_MS})", p)
    if m: return (f"{_fp_day(m[1], lang)} {ms(m[2])} – {_fp_day(m[3], lang)} {ms(m[4])}" if fr
                  else f"{int(m[1])} de {ms(m[2])} – {int(m[3])} de {ms(m[4])}")
    m = re.fullmatch(rf"([Hh])appening now, until ({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m:
        d = _fp_short(ds(m[2]), m[3], ms(m[4]), lang)
        t = f"en cours, jusqu'au {d}" if fr else f"acontecendo agora, até {d}"
        return _cap(t) if m[1] == "H" else t
    m = re.fullmatch(rf"(\d{{1,2}}) ({_MS}) to (\d{{1,2}}) ({_MS}) (\d{{4}})", p)
    if m: return (f"du {_fp_day(m[1], lang)} {ms(m[2])} au {_fp_day(m[3], lang)} {ms(m[4])} {m[5]}" if fr
                  else f"de {int(m[1])} de {ms(m[2])} a {int(m[3])} de {ms(m[4])} de {m[5]}")
    m = re.fullmatch(rf"Every ((?:{_DS})(?:, (?:{_DS}))* & (?:{_DS}))(?:, next on (.+))?", p)
    if m:
        dd = [ds(x) for x in re.split(r", | & ", m[1])]
        head = ("Chaque " if fr else "Toda ") + ", ".join(dd[:-1]) + (" et " if fr else " e ") + dd[-1]
        if m[2]:
            nxt = _loc_part_fp(m[2], lang)
            if nxt is None:
                return None
            head += (f", prochaine date{_NB}: {nxt}" if fr else f", próxima data: {nxt}")
        return head
    m = re.fullmatch(rf"Every ((?:{_DL})|(?:{_DS})(?:–(?:{_DS}))?)(?:, next on (.+))?", p)
    if m:
        w = m[1]
        if "–" in w:
            a, b = w.split("–")
            head = f"Du {ds(a)} au {ds(b)}" if fr else f"De {ds(a)} a {ds(b)}"
        else:
            day = L["dl"][(_EN_DAYS_L.index(w) if w in _EN_DAYS_L else _EN_DAYS_S.index(w))]
            if fr:
                head = f"Tous les {day}s"
            else:
                head = ("Todo " if day in ("sábado", "domingo") else "Toda ") + day
        if m[2]:
            nxt = _loc_part_fp(m[2], lang)
            if nxt is None:
                return None
            head += (f", prochaine date{_NB}: {nxt}" if fr else f", próxima data: {nxt}")
        return head
    return None


def _loc_part(p, lang):
    """One ' · '-separated piece of an event date line, or None if unknown."""
    if lang == "zh":
        return _loc_part_zh(p)
    if lang in FP:
        return _loc_part_fp(p, lang)
    L = _LOC[lang]; es = lang == "es"
    ds = lambda d: L["ds"][_EN_DAYS_S.index(d)]
    dl = lambda d: L["dl"][_EN_DAYS_L.index(d)]
    ms = lambda m: L["ms"][_EN_MON_S.index(m)]
    ml = lambda m: L["ml"][_EN_MON_L.index(m)]
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m: return f"{ds(m[1])} {m[2]} {ms(m[3])}"
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) – ({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m: return f"{ds(m[1])} {m[2]} – {ds(m[3])} {m[4]} {ms(m[5])}"
    m = re.fullmatch(rf"({_DL}) (\d{{1,2}}) ({_ML}) (\d{{4}})", p)
    if m: return (f"{dl(m[1])} {m[2]} de {ml(m[3])} de {m[4]}" if es
                  else f"{dl(m[1])} {m[2]} {ml(m[3])} {m[4]}")
    m = re.fullmatch(rf"({_DS}) (\d{{1,2}}) to ({_DS}) (\d{{1,2}}) ({_ML}) (\d{{4}})", p)
    if m: return (f"{ds(m[1])} {m[2]} al {ds(m[3])} {m[4]} de {ml(m[5])} de {m[6]}" if es
                  else f"{ds(m[1])} {m[2]} t/m {ds(m[3])} {m[4]} {ml(m[5])} {m[6]}")
    m = re.fullmatch(rf"({_ML}) (\d{{4}})", p)
    if m: return _cap(f"{ml(m[1])} de {m[2]}" if es else f"{ml(m[1])} {m[2]}")
    m = re.fullmatch(rf"({_MS}) · ({_DS})", p)
    if m: return f"{ms(m[1])} · {ds(m[2])}"
    if re.fullmatch(_TIME, p):
        return p
    m = re.fullmatch(r"[Ii]n (\d+) days", p)
    if m: return ((f"en {m[1]} días" if es else f"over {m[1]} dagen") if p[0] == "i"
                  else (f"En {m[1]} días" if es else f"Over {m[1]} dagen"))
    fixed = {"today": ("vandaag", "hoy"), "tomorrow": ("morgen", "mañana"),
             "Today": ("Vandaag", "Hoy"), "Tomorrow": ("Morgen", "Mañana"),
             "happening now": ("nu bezig", "en curso"),
             "happening now, last day": ("nu bezig, laatste dag", "en curso, último día"),
             "Happening now, last day": ("Nu bezig, laatste dag", "En curso, último día"),
             "Featured": ("Uitgelicht", "Destacado"), "Daily": ("Dagelijks", "Diario")}
    if p in fixed:
        return fixed[p][1 if es else 0]
    m = re.fullmatch(rf"(\d{{1,2}}) ({_MS}) – (\d{{1,2}}) ({_MS})", p)
    if m: return f"{m[1]} {ms(m[2])} – {m[3]} {ms(m[4])}"
    m = re.fullmatch(rf"([Hh])appening now, until ({_DS}) (\d{{1,2}}) ({_MS})", p)
    if m:
        t = (f"en curso, hasta el {ds(m[2])} {m[3]} {ms(m[4])}" if es
             else f"nu bezig, tot {ds(m[2])} {m[3]} {ms(m[4])}")
        return _cap(t) if m[1] == "H" else t
    m = re.fullmatch(rf"(\d{{1,2}}) ({_MS}) to (\d{{1,2}}) ({_MS}) (\d{{4}})", p)
    if m: return (f"del {m[1]} de {ms(m[2])} al {m[3]} de {ms(m[4])} de {m[5]}" if es
                  else f"{m[1]} {ms(m[2])} t/m {m[3]} {ms(m[4])} {m[5]}")
    m = re.fullmatch(rf"Every ((?:{_DS})(?:, (?:{_DS}))* & (?:{_DS}))(?:, next on (.+))?", p)
    if m:
        dd = [ds(x) for x in re.split(r", | & ", m[1])]
        head = ("Cada " if es else "Elke ") + ", ".join(dd[:-1]) + (" y " if es else " & ") + dd[-1]
        if m[2]:
            nxt = _loc_part(m[2], lang)
            if nxt is None:
                return None
            head += (f", el próximo: {nxt}" if es else f", volgende op {nxt}")
        return head
    m = re.fullmatch(rf"Every ((?:{_DL})|(?:{_DS})(?:–(?:{_DS}))?)(?:, next on (.+))?", p)
    if m:
        w = m[1]
        if "–" in w:
            a, b = w.split("–"); wl = f"{ds(a)}–{ds(b)}"
        elif w in _EN_DAYS_L:
            wl = dl(w)
        else:
            wl = ds(w)
        head = (f"Cada {wl}" if es else f"Elke {wl}")
        if m[2]:
            nxt = _loc_part(m[2], lang)
            if nxt is None:
                return None
            head += (f", el próximo: {nxt}" if es else f", volgende op {nxt}")
        return head
    return None


def localize_event_line(key, lang):
    """'Sat 3 Oct · 10pm', 'Saturday 3 October 2026 · in 5 days · De Dolfijn',
    'Every Monday, next on Mon 28 Sep · happening now, last day · Venue'.
    At least one piece must be a date; the last piece may be a venue name,
    which is kept (or translated if the cache has it)."""
    if lang not in _LOC and lang not in HAND_LANGS:
        return None
    parts = key.split(" · ")
    out, dated = [], False
    for i, p in enumerate(parts):
        l = _loc_part(p, lang)
        if l is not None:
            out.append(l)
            if l != p or re.search(r"\d", p):
                dated = dated or bool(re.search(rf"{_DS}|{_DL}|{_MS}|{_ML}|days|today|tomorrow|happening|Every|Featured", p))
            continue
        e = cache.get(p)
        if e and e.get(lang):
            out.append(e[lang]); continue
        if i == len(parts) - 1 and i > 0:      # venue / place name: keep
            out.append(p); continue
        return None
    return " · ".join(out) if dated else None


_FACT_RE = [
    (re.compile(r"Starts (.+)"),            ("Begint om {0}", "Empieza a las {0}", "{0} 开始",
                                             "Début à {0}", "Começa às {0}")),
    (re.compile(r"Starting (.+)"),          ("Vanaf {0}", "Desde las {0}", "{0} 起",
                                             "À partir de {0}", "A partir das {0}")),
    (re.compile(r"Start (.+)"),             ("Begin {0}", "Inicio {0}", "开始：{0}",
                                             "Début\u00a0: {0}", "Início: {0}")),
    (re.compile(r"Time: (.+)"),             ("Tijd: {0}", "Hora: {0}", "时间：{0}",
                                             "Heure\u00a0: {0}", "Horário: {0}")),
    (re.compile(r"Doors open at (.+)"),     ("Deuren open om {0}", "Puertas abiertas a las {0}", "{0} 入场",
                                             "Ouverture des portes à {0}", "Abertura dos portões às {0}")),
    (re.compile(r"Entry (.+)"),             ("Toegang {0}", "Entrada {0}", "门票：{0}",
                                             "Entrée\u00a0: {0}", "Entrada: {0}")),
    (re.compile(r"Organised by (.+)"),      ("Georganiseerd door {0}", "Organizado por {0}", "主办方：{0}",
                                             "Organisé par {0}", "Organizado por {0}")),
    (re.compile(r"Free to attend"),         ("Gratis toegang", "Entrada gratuita", "免费入场",
                                             "Entrée gratuite", "Entrada gratuita")),
]
_FACT_IDX = {"nl": 0, "es": 1, "zh": 2, "fr": 3, "pt": 4}


def localize_event_facts(key, lang):
    """'Starts 12:00. Entry SRD 450.00. Organised by X.' — every sentence must be
    one generate.py writes, otherwise None (English kept)."""
    if lang not in _FACT_IDX or not key.endswith("."):
        return None
    sents = [x.strip() for x in re.split(r"(?<=\.)\s+(?=[A-Z])", key) if x.strip()]
    out = []
    for snt in sents:
        body = snt[:-1] if snt.endswith(".") else snt
        for rx, tpls in _FACT_RE:
            m = rx.fullmatch(body)
            if m:
                arg = m.group(1) if m.groups() else ""
                if rx.pattern.startswith(("Starts", "Starting", "Start ", "Time", "Doors")) and not re.search(r"\d", arg):
                    m = None
                    break
                if lang == "zh":
                    if rx.pattern.startswith(("Starts", "Starting", "Start ", "Time", "Doors")):
                        arg = _zh_time(arg)
                    out.append(tpls[2].format(arg) + "。")
                elif lang in FP:
                    if rx.pattern.startswith(("Starts", "Starting", "Start ", "Time", "Doors")):
                        arg = _fp_time(arg, lang)
                    out.append(tpls[_FACT_IDX[lang]].format(arg) + ".")
                else:
                    out.append(tpls[_FACT_IDX[lang]].format(arg) + ".")
                break
        else:
            m = None
        if m is None:
            return None
    return ("" if lang == "zh" else " ").join(out)




def localize_event_title(key, lang):
    """'Divali (Festival of Lights) – Friday 6 November 2026 | Events in Suriname'."""
    suf = " | Events in Suriname"
    if lang not in _EVP_TITLE_SUFFIX or not key.endswith(suf):
        return None
    body = key[:-len(suf)]
    if " \u2013 " not in body:
        return None
    name, when = body.rsplit(" \u2013 ", 1)
    w = None
    try:
        if lang in _LOC or lang in HAND_LANGS:
            w = _loc_part(when, lang)
    except Exception:
        w = None
    if not w:
        e = cache.get(when)
        w = e.get(lang) if e else None
    if not w:
        return None
    e = cache.get(name)
    nm = e[lang] if (e and e.get(lang)) else name
    return f"{nm} \u2013 {w} | {_EVP_TITLE_SUFFIX[lang]}"


# ── Listing titles v2 (SEO audit, 19 Oct 2026) ───────────────────────────────
# generate._listing_title(): "Name, Place: Opening Hours & Contact | Explore Suriname"
# and chain hubs "Brand Suriname: 3 Locations & Opening Hours | Explore Suriname".
# Localized by pattern BEFORE the translations cache is consulted, so a later
# machine translation of the same string can never replace these hand-written
# phrases, and the business name always stays verbatim. Keep in sync with the
# _LT_* constants in generate.py.
_LT2_INTENTS = {
    "Opening Hours & Contact": {"nl": "openingstijden & contact", "es": "horario y contacto",
                                "zh": "营业时间与联系方式", "fr": "horaires et contact", "pt": "horário e contato"},
    "Address & Phone":         {"nl": "adres & telefoon", "es": "dirección y teléfono",
                                "zh": "地址与电话", "fr": "adresse et téléphone", "pt": "endereço e telefone"},
    "Address & Directions":    {"nl": "adres & route", "es": "dirección y cómo llegar",
                                "zh": "地址与路线", "fr": "adresse et itinéraire", "pt": "endereço e como chegar"},
}
_LT2_CHAIN = {
    "Locations & Opening Hours": {"nl": "vestigingen & openingstijden", "es": "sucursales y horario",
                                  "zh": "个网点及营业时间", "fr": "adresses et horaires", "pt": "unidades e horários"},
    "Locations & Contact":       {"nl": "vestigingen & contact", "es": "sucursales y contacto",
                                  "zh": "个网点及联系方式", "fr": "adresses et contact", "pt": "unidades e contato"},
}
_LT2_RE = re.compile(r"(?P<name>.+), (?P<place>[^,:|]+): (?P<intent>"
                     + "|".join(re.escape(k) for k in _LT2_INTENTS) + r")(?P<sfx> \| Explore Suriname)?")
_LT2_CHAIN_RE = re.compile(r"(?P<name>.+?): (?P<n>\d+) (?P<intent>"
                           + "|".join(re.escape(k) for k in _LT2_CHAIN) + r")(?P<sfx> \| Explore Suriname)?")


def localize_listing_title_v2(key: str, lang: str):
    """New-style listing / chain-hub title -> nl/es/zh/fr/pt, or None."""
    if lang not in ("nl", "es", "zh", "fr", "pt"):
        return None
    m = _LT2_RE.fullmatch(key)
    if m:
        name, place, sfx = m.group("name"), m.group("place"), m.group("sfx") or ""
        it = _LT2_INTENTS[m.group("intent")][lang]
        if lang == "zh":
            return name + " - " + _ZH_PLACE.get(place, place) + "：" + it + sfx
        if lang == "es" and place == "Suriname":
            place = "Surinam"
        sep = " : " if lang == "fr" else ": "
        return name + ", " + place + sep + it + sfx
    m = _LT2_CHAIN_RE.fullmatch(key)
    if m:
        name, n, sfx = m.group("name"), m.group("n"), m.group("sfx") or ""
        it = _LT2_CHAIN[m.group("intent")][lang]
        # the brand part ("KFC Suriname") stays verbatim: it may be the real name
        if lang == "zh":
            return name + "：" + n + " " + it + sfx
        sep = " : " if lang == "fr" else ": "
        return name + sep + n + " " + it + sfx
    return None


# Things to Do detail pages (SEO audit 19 Oct 2026): generate.py writes
#   activity: "<Name> in Suriname: Guide & Tips | Explore Suriname"
#   nature:   "<Name>, Suriname: Visitor Guide | Explore Suriname" (no ", Suriname" when the name has it)
# The name is taken from translations.json (the same entry the page's H1 uses), the rest is
# hand-written here, so /nl/ and /es/ no longer keep the English title.
_TTD_ACT_RE = re.compile(r"(?P<name>.+) in Suriname: Guide & Tips(?P<sfx> \| Explore Suriname)?")
_TTD_NAT_RE = re.compile(r"(?P<name>.+?)(?P<sr>, Suriname)?: Visitor Guide(?P<sfx> \| Explore Suriname)?")
_TTD_ACT = {"nl": "{n} in Suriname: gids & tips", "es": "{n} en Surinam: guía y consejos",
            "fr": "{n} au Suriname\u00a0: guide et conseils", "pt": "{n} no Suriname: guia e dicas",
            "zh": "苏里南{n}：指南与贴士"}
_TTD_NAT = {"nl": ("{n}, Suriname: bezoekersgids", "{n}: bezoekersgids"),
            "es": ("{n}, Surinam: guía para visitantes", "{n}: guía para visitantes"),
            "fr": ("{n}, Suriname\u00a0: guide de visite", "{n}\u00a0: guide de visite"),
            "pt": ("{n}, Suriname: guia do visitante", "{n}: guia do visitante"),
            "zh": ("{n}（苏里南）：游览指南", "{n}：游览指南")}


def localize_ttd_title(key: str, lang: str):
    if lang not in _TTD_ACT:
        return None
    m = _TTD_ACT_RE.fullmatch(key)
    if m:
        n = (cache.get(m.group("name")) or {}).get(lang) or m.group("name")
        if lang == "zh" and "苏里南" in n:
            base = n + "：指南与贴士"  # no "苏里南苏里南…"
        else:
            base = _TTD_ACT[lang].format(n=n)
        return _ttd_sfx(base, m.group("sfx"))
    m = _TTD_NAT_RE.fullmatch(key)
    if m:
        n = (cache.get(m.group("name")) or {}).get(lang) or m.group("name")
        sr = m.group("sr") and not (lang == "zh" and "苏里南" in n)
        return _ttd_sfx(_TTD_NAT[lang][0 if sr else 1].format(n=n), m.group("sfx"))
    return None


def _ttd_sfx(base: str, sfx):
    # same rule as generate.py: keep " | Explore Suriname" only while the title stays <= 62 chars,
    # so a longer translation does not push the page name out of the search result
    if sfx and len(base) + len(sfx) <= 62:
        return base + sfx
    return base


def is_listing_title_v2(text: str) -> bool:
    t = (text or "").strip()
    return bool(_LT2_RE.fullmatch(t) or _LT2_CHAIN_RE.fullmatch(t)
                or _TTD_ACT_RE.fullmatch(t) or _TTD_NAT_RE.fullmatch(t))


def tr(text: str, lang: str) -> str:
    """Translate a text node, preserving leading/trailing whitespace."""
    key = text.strip()
    lead = text[:len(text) - len(text.lstrip())]
    trail = text[len(text.rstrip()):]
    _lt2 = localize_listing_title_v2(key, lang) or localize_ttd_title(key, lang)
    if _lt2:
        return lead + _lt2 + trail
    entry = cache.get(key)
    if entry and entry.get(lang):
        return lead + entry[lang] + trail
    # Listing meta descriptions are the description minus its final "."
    # (generate.py _meta_trunc), while the cache key is the full sentence from
    # the page body: retry with the "." and drop it from the translation too.
    if key and key[-1] not in ".!?\u2026\u3002":
        _dot = cache.get(key + ".")
        if _dot and _dot.get(lang):
            return lead + _dot[lang].rstrip().rstrip(".\u3002") + trail
    # Strings with a count or date in them ("Browse 185 restaurants…",
    # "109 of 109 products shown") change whenever the number does, so an exact
    # key never lasts. A cache key written with {#} for each number matches any
    # numbers; they are put back in the same order.
    nums = _NUM_RE.findall(key)
    if nums:
        tmpl = cache.get(_NUM_RE.sub("{#}", key))
        if tmpl and tmpl.get(lang) and tmpl[lang].count("{#}") == len(nums):
            out = tmpl[lang]
            for n in nums:
                out = out.replace("{#}", n, 1)
            return lead + out + trail
    if lang in _LOC or lang in HAND_LANGS:
        ev = localize_event_line(key, lang) or localize_event_facts(key, lang)
        if ev:
            return lead + ev + trail
    _et = localize_event_title(key, lang)
    if _et:
        return lead + _et + trail
    _lt = localize_listing_title(key, lang)
    if _lt:
        return lead + _lt + trail
    if lang == "zh":
        _z = _tr_zh_patterns(key)
        if _z:
            return lead + _z + trail
    if lang in FP:
        _z = _tr_fp_patterns(key, lang)
        if _z:
            return lead + _z + trail
    # "<Business> in Paramaribo" (image alt text on every listing card)
    m = _IN_PLACE_RE.fullmatch(key)
    if m and lang == "es" and not re.search(
            r"\b(?:is|are|was|a|an|the|of|and|with|for|to|serves|offers|runs|near|from)\b", m.group(1)):
        place = "Surinam" if m.group(2) == "Suriname" else m.group(2)
        return lead + m.group(1) + " en " + place + trail
    # Category cards show a listing's description cut short with "…". The full
    # description is translated (the listing page uses it), so translate that
    # and cut the translation at the same relative point.
    if key.endswith("…") and len(key) > 40:
        pre = key[:-1].rstrip()
        full = _prefix_key(pre, lang)
        if full and cache[full].get(lang):
            t = cache[full][lang]
            cut = max(20, int(len(t) * len(pre) / max(1, len(full))))
            if cut < len(t):
                sp = t.rfind(" ", 0, cut)
                t = t[:sp if sp > 20 else cut].rstrip(" ,;:-–—") + "…"
            return lead + t + trail
    if STUB:
        return lead + f"[{lang}] " + key + trail
    return text   # English fallback


_ZH_AGO = {"d": "天前", "h": "小时前", "m": "分钟前"}
_ZH_MON = {m: i + 1 for i, m in enumerate(_EN_MON_S)} | {m: i + 1 for i, m in enumerate(_EN_MON_L)}
_ZH_WD = dict(zip(_EN_DAYS_L, _ZH_DL)) | dict(zip(_EN_DAYS_S, _ZH_DS))
_MON_ANY = "|".join(_EN_MON_L + _EN_MON_S)
_WD_ANY = "|".join(_EN_DAYS_L + _EN_DAYS_S)
_ZH_DATE_RE = (rf"(?:({_WD_ANY}),? )?(\d{{1,2}}) ({_MON_ANY})(?: (\d{{4}}))?"
               rf"(?:,? (\d{{1,2}}:\d{{2}}))?( SR)?")


def _zh_date(m, g=1):
    """Groups (weekday, day, month, year, time, ' SR') starting at group g."""
    wd, d, mo, y, t, sr = (m.group(g + i) for i in range(6))
    out = (f"{y}年" if y else "") + f"{_ZH_MON[mo]}月{int(d)}日"
    if wd:
        out += " " + _ZH_WD[wd]
    if t:
        out += " " + t
    if sr:
        out += "（苏里南时间）"
    return out


_ZH_STAMPS = [
    # (English pattern with one date, zh template; {d} = the converted date)
    (rf"{_ZH_DATE_RE}", "{d}"),
    (rf"· {_ZH_DATE_RE}", "· {d}"),
    (rf"([🕐●] )(?:(CME): )?{_ZH_DATE_RE}", None),
    (rf"🕐 Updated: {_ZH_DATE_RE} • Refreshes every (\d+)h", "🕐 更新于 {d} • 每 {n} 小时刷新"),
    (rf"🕐 Updated: {_ZH_DATE_RE} • Astronomical prediction", "🕐 更新于 {d} • 天文预测"),
    (rf"per barrel · updated {_ZH_DATE_RE}", "每桶 · 更新于 {d}"),
    (rf"Status snapshot generated {_ZH_DATE_RE}\.", "状态快照生成于 {d}。"),
    (rf"(\d+) stories from (\d+) Surinamese outlets covering the last (\d+) days, updated {_ZH_DATE_RE}\. "
     rf"(\d+) of the stories below were reported by more than one outlet\.", "news"),
]
_ZH_STAMPS = [(re.compile(p), t) for p, t in _ZH_STAMPS]


def _zh_stamp(key: str):
    for rx, tpl in _ZH_STAMPS:
        m = rx.fullmatch(key)
        if not m:
            continue
        if tpl == "news":
            return (f"过去 {m[3]} 天来自 {m[2]} 家苏里南媒体的 {m[1]} 篇报道，更新于 {_zh_date(m, 4)}。"
                    f"以下有 {m[10]} 篇报道被多家媒体同时报道。")
        if tpl is None:           # "🕐 11 Sep 2026 16:40 SR" / "🕐 CME: …"
            return m[1] + (m[2] + "：" if m[2] else "") + _zh_date(m, 3)
        n = m.group(7) if rx.groups >= 7 else None
        return tpl.format(d=_zh_date(m, 1), n=n)
    # fixtures: "· Matchday 3 · Venue", "· Group A · Venue", "· W World Cup qualifying · Group D · Venue"
    m = re.fullmatch(r"· (?:(W World Cup qualifying) · )?(?:Matchday (\d+)|Group ([A-Z])) · (.+)", key)
    if m and not re.search(r"[a-z]{3,} (?:the|of|and) ", m[4]):
        head = "女足世界杯预选赛 · " if m[1] else ""
        head += f"第 {m[2]} 轮" if m[2] else f"{m[3]} 组"
        return f"· {head} · {m[4]}"
    m = re.fullmatch(r"· Concacaf Nations League, League ([A-C]), Group ([A-D])", key)
    if m:
        return f"· Concacaf 国家联赛 {m[1]} 级联赛 {m[2]} 组"
    return None
_ZH_NAME_PLACE_RE = re.compile(r"(.{2,90}?)(,| in) (" + _PLACES + r")")


def _tr_zh_patterns(key: str):
    """Volatile / per-business strings that have no cache entry for zh.

    "12d ago" -> "12 天前"; "Bingo Pizza, Paramaribo" -> "Bingo Pizza，帕拉马里博";
    "Bingo Pizza in Paramaribo" (image alt) -> "帕拉马里博的 Bingo Pizza".
    Only applied when the leading part is a known business/proper name, so an
    ordinary English phrase is never half-translated.
    """
    m = re.fullmatch(r"(\d+)([dhm]) ago", key)
    if m:
        return f"{m[1]} {_ZH_AGO[m[2]]}"
    # Timestamps / dates stamped by generate.py on live pages (currency, flights,
    # tides, news, fixtures). They change every build, so no cache key lasts.
    z = _zh_stamp(key)
    if z:
        return z
    m = _ZH_NAME_PLACE_RE.fullmatch(key)
    if m and m[1] in PROTECTED:
        place = _ZH_PLACE.get(m[3], m[3])
        return f"{m[1]}，{place}" if m[2] == "," else f"{place}的 {m[1]}"
    return None


_FP_AGO = {"fr": {"d": "j", "h": "h", "m": "min"}, "pt": {"d": "d", "h": "h", "m": "min"}}


def _fp_date(m, lang, g=1):
    """Groups (weekday, day, month, year, time, ' SR') starting at group g ->
    fr 'mercredi 7 octobre 2026, 16:40 (heure du Suriname)' /
    pt 'quarta-feira, 7 de outubro de 2026, 16:40 (horário do Suriname)'."""
    wd, d, mo, y, t, sr = (m.group(g + i) for i in range(6))
    L = _FP[lang]; fr = lang == "fr"
    mi = (_EN_MON_L.index(mo) if mo in _EN_MON_L else _EN_MON_S.index(mo))
    long_m = mo in _EN_MON_L
    mon = L["ml"][mi] if (long_m or y) else L["ms"][mi]
    if fr:
        out = f"{_fp_day(d, lang)} {mon}" + (f" {y}" if y else "")
    else:
        out = f"{int(d)} de {mon}" + (f" de {y}" if y else "")
    if wd:
        wi = (_EN_DAYS_L.index(wd) if wd in _EN_DAYS_L else _EN_DAYS_S.index(wd))
        w = L["dl"][wi] if wd in _EN_DAYS_L else L["ds"][wi]
        out = (f"{w} " if fr else f"{w}, ") + out
    if t:
        out += f", {t}"
    if sr:
        out += " (heure du Suriname)" if fr else " (horário do Suriname)"
    return out


_FP_STAMPS = [
    # (English pattern with one date, fr template, pt template; {d} = date, {n} = number)
    (rf"{_ZH_DATE_RE}", "{d}", "{d}"),
    (rf"· {_ZH_DATE_RE}", "· {d}", "· {d}"),
    (rf"([🕐●] )(?:(CME): )?{_ZH_DATE_RE}", None, None),
    (rf"🕐 Updated: {_ZH_DATE_RE} • Refreshes every (\d+)h",
     "🕐 Mis à jour\u00a0: {d} • Actualisé toutes les {n}\u00a0h", "🕐 Atualizado: {d} • Atualiza a cada {n}h"),
    (rf"🕐 Updated: {_ZH_DATE_RE} • Astronomical prediction",
     "🕐 Mis à jour\u00a0: {d} • Prévision astronomique", "🕐 Atualizado: {d} • Previsão astronômica"),
    (rf"per barrel · updated {_ZH_DATE_RE}", "le baril · mis à jour le {d}", "por barril · atualizado em {d}"),
    (rf"Status snapshot generated {_ZH_DATE_RE}\.", "Situation au {d}.", "Situação em {d}."),
    (rf"(\d+) stories from (\d+) Surinamese outlets covering the last (\d+) days, updated {_ZH_DATE_RE}\. "
     rf"(\d+) of the stories below were reported by more than one outlet\.", "news", "news"),
]
_FP_STAMPS = [(re.compile(p), f, t) for p, f, t in _FP_STAMPS]


def _fp_stamp(key: str, lang: str):
    fr = lang == "fr"
    for rx, tf, tp in _FP_STAMPS:
        m = rx.fullmatch(key)
        if not m:
            continue
        tpl = tf if fr else tp
        if tpl == "news":
            d = _fp_date(m, lang, 4)
            if fr:
                return (f"{m[1]} articles de {m[2]} médias surinamais sur les {m[3]} derniers jours, "
                        f"mis à jour le {d}. {m[10]} des articles ci-dessous ont été repris par plusieurs médias.")
            return (f"{m[1]} notícias de {m[2]} veículos surinameses nos últimos {m[3]} dias, "
                    f"atualizado em {d}. {m[10]} das notícias abaixo foram publicadas por mais de um veículo.")
        if tpl is None:           # "🕐 11 Sep 2026 16:40 SR" / "🕐 CME: …"
            return m[1] + (m[2] + (_NB + ": " if fr else ": ") if m[2] else "") + _fp_date(m, lang, 3)
        n = m.group(7) if rx.groups >= 7 else None
        return tpl.format(d=_fp_date(m, lang, 1), n=n)
    # fixtures: "· Matchday 3 · Venue", "· Group A · Venue", "· W World Cup qualifying · Group D · Venue"
    m = re.fullmatch(r"· (?:(W World Cup qualifying) · )?(?:Matchday (\d+)|Group ([A-Z])) · (.+)", key)
    if m and not re.search(r"[a-z]{3,} (?:the|of|and) ", m[4]):
        head = ""
        if m[1]:
            head = ("Qualifications Coupe du monde féminine · " if fr
                    else "Eliminatórias da Copa do Mundo Feminina · ")
        head += ((f"{m[2]}e journée" if fr else f"{m[2]}ª rodada") if m[2]
                 else (f"Groupe {m[3]}" if fr else f"Grupo {m[3]}"))
        return f"· {head} · {m[4]}"
    m = re.fullmatch(r"· Concacaf Nations League, League ([A-C]), Group ([A-D])", key)
    if m:
        return (f"· Ligue des nations de la Concacaf, Ligue {m[1]}, groupe {m[2]}" if fr
                else f"· Liga das Nações da Concacaf, Liga {m[1]}, Grupo {m[2]}")
    return None


def _tr_fp_patterns(key: str, lang: str):
    """fr/pt counterpart of _tr_zh_patterns(): '12d ago', live-page timestamps,
    fixtures, and '<Business> in Paramaribo' image alt text."""
    m = re.fullmatch(r"(\d+)([dhm]) ago", key)
    if m:
        u = _FP_AGO[lang][m[2]]
        return (f"il y a {m[1]}{_NB}{u}" if lang == "fr" else f"há {m[1]} {u}")
    z = _fp_stamp(key, lang)
    if z:
        return z
    m = _IN_PLACE_RE.fullmatch(key)
    if m and (m.group(1) in PROTECTED or not _NOT_A_NAME.search(m.group(1))):
        return m.group(1) + " " + _fp_in(m.group(2), lang)
    return None


_SORTED_KEYS = None


def _prefix_key(pre: str, lang: str = None):
    """Shortest cache key that starts with *pre* (and is longer than it).

    zh/fr/pt look only at keys that have a value in that language. NL/ES ignore
    keys that only have hand-translated values, so their choice is exactly what
    it was before /zh/, /fr/ and /pt/ existed."""
    global _SORTED_KEYS
    import bisect
    if _DEPS is not None:
        _DEPS.add(_PREFIX_DEP + pre)
    if _SORTED_KEYS is None:
        _SORTED_KEYS = sorted(dict.keys(cache))
    i = bisect.bisect_left(_SORTED_KEYS, pre)
    best = None
    while i < len(_SORTED_KEYS) and _SORTED_KEYS[i].startswith(pre):
        k = _SORTED_KEYS[i]
        e = cache[k]
        usable = (bool(e.get(lang)) if lang in HAND_LANGS
                  else bool(set(e) - set(HAND_LANGS)))
        if usable and len(k) > len(pre) and (best is None or len(k) < len(best)):
            best = k
        i += 1
    return best

# ── collect every translatable source segment (i18n_segments.json, zh_pending.py) ──
def collect_segments(soup) -> set:
    segs = set()
    for node in soup.find_all(string=True):
        if type(node) is not NavigableString:         continue  # skip Doctype/Comment/CData
        if node.parent and node.parent.name in SKIP_PARENTS: continue
        if in_brand(node):                            continue
        if no_translate(node):                        continue
        if translatable(str(node)) and not is_listing_title_v2(str(node)):
            segs.add(str(node).strip())
    # translatable attributes
    for el in soup.find_all(attrs={"alt": True}):
        if el.get("translate") == "no" or el.has_attr("data-l10n-alt"): continue
        if translatable(el["alt"]): segs.add(el["alt"].strip())
    for sel, attr in [("meta[name=description]", "content"),
                      ("meta[property='og:description']", "content"),
                      ("meta[property='og:title']", "content"),
                      ("meta[name='twitter:title']", "content"),
                      ("meta[name='twitter:description']", "content"),
                      ("title", None)]:
        for el in soup.select(sel):
            if el.has_attr("data-l10n-content") or el.get("translate") == "no": continue
            val = el.get_text() if attr is None else el.get(attr, "")
            if val and translatable(val) and not is_listing_title_v2(val): segs.add(val.strip())
    return segs


# ── per-language values baked in by generate.py (flora_fauna_pages.py) ───────
# Species names, Wikipedia extracts etc. already exist in every language, so
# they must never go through translations.json / MT. generate.py writes them as:
#   data-l10n='{"nl": "..", "es": "..", "zh": ".."}'  -> element text
#   data-l10n-<attr>='{...}'                          -> attribute (content/alt/title/aria-label)
#   <div data-l10n-group><div data-l10n-lang="en">..</div><div data-l10n-lang="nl" hidden>..</div></div>
#                                                     -> keep the block for this language
#                                                        (English when there is none)
# Missing language = English stays. The markers are removed from every tree,
# English included, so they never ship.
_L10N_ATTRS = ("content", "alt", "title", "aria-label", "placeholder", "href")


def apply_l10n(soup, lang: str):
    def _m(v):
        try:
            d = json.loads(v)
            return d if isinstance(d, dict) else {}
        except Exception:
            return {}
    for el in soup.find_all(attrs={"data-l10n": True}):
        v = _m(el["data-l10n"]).get(lang) if lang != "en" else None
        if v:
            el.string = v
        del el["data-l10n"]
        el["data-l10n-x"] = ""
    for a in _L10N_ATTRS:
        k = "data-l10n-" + a
        for el in soup.find_all(attrs={k: True}):
            v = _m(el[k]).get(lang) if lang != "en" else None
            if v:
                el[a] = v
            del el[k]
            el["data-l10n-x"] = ""
    for grp in soup.find_all(attrs={"data-l10n-group": True}):
        kids = grp.find_all(attrs={"data-l10n-lang": True}, recursive=False)
        pick = (next((c for c in kids if c.get("data-l10n-lang") == lang), None)
                or next((c for c in kids if c.get("data-l10n-lang") == "en"), None))
        for c in kids:
            if c is not pick:
                c.decompose()
        if pick is not None:
            if pick.has_attr("hidden"):
                del pick["hidden"]
            if pick.get("data-l10n-lang") != lang:
                pick["lang"] = "en"   # English fallback inside a non-English page
            del pick["data-l10n-lang"]
        del grp["data-l10n-group"]
        grp["data-l10n-x"] = ""


def page_langs(soup):
    """Languages this page exists in. generate.py can limit a page with
    <meta name="l10n-langs" content="en,nl"> (Flora & Fauna species pages that
    have no official name in a language are not duplicated into that tree; the
    English page localizes itself in the browser instead). Default: all."""
    m = soup.select_one('meta[name="l10n-langs"]') if soup.head else None
    if m is None:
        return list(ALL_LANGS)
    want = {x.strip() for x in m.get("content", "").split(",")}
    return [l for l in ALL_LANGS if l == "en" or l in want]


def finish_l10n(soup):
    """After translation: the translate="no" on our own localized elements was
    only there to keep them out of translations.json. Remove it so browser
    translation still works for visitors in other languages."""
    for el in soup.find_all(attrs={"data-l10n-x": True}):
        del el["data-l10n-x"]
        if el.get("translate") == "no":
            del el["translate"]
    for m in soup.select('meta[name="l10n-langs"]'):
        m.decompose()

# ── localize a parsed page into `lang` (mutates soup) ─────────────────────────
_DATE_WORDS = {
    "nl": (["ma", "di", "wo", "do", "vr", "za", "zo"],
           ["januari", "februari", "maart", "april", "mei", "juni", "juli",
            "augustus", "september", "oktober", "november", "december"]),
    "es": (["lun", "mar", "mié", "jue", "vie", "sáb", "dom"],
           ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
            "agosto", "septiembre", "octubre", "noviembre", "diciembre"]),
}


def localize_date(iso: str, lang: str, long: bool = False) -> str:
    """"2026-09-27" -> "zo 27 september" / "dom 27 de septiembre";
    long=True -> "zondag 27 september 2026" / "domingo 27 de septiembre de 2026"."""
    import datetime as _dt
    try:
        d = _dt.date.fromisoformat(iso)
    except Exception:
        return ""
    if lang == "zh":
        if long:
            return f"{d.year}年{d.month}月{d.day}日 {_ZH_DL[d.weekday()]}"
        return f"{d.month}月{d.day}日 {_ZH_DS[d.weekday()]}"
    if lang in FP:
        L = _FP[lang]
        if long:
            wd, mo = L["dl"][d.weekday()], L["ml"][d.month - 1]
            return (f"{wd} {_fp_day(d.day, lang)} {mo} {d.year}" if lang == "fr"
                    else f"{wd}, {d.day} de {mo} de {d.year}")
        return _fp_short(L["ds"][d.weekday()], d.day, L["ms"][d.month - 1], lang)
    days, months = _DATE_WORDS.get(lang, (None, None))
    if not days:
        return ""
    wd, mo = days[d.weekday()], months[d.month - 1]
    if long:
        wd = _LONG_DAYS[lang][d.weekday()]
        return (f"{wd} {d.day} de {mo} de {d.year}" if lang == "es"
                else f"{wd} {d.day} {mo} {d.year}")
    return f"{wd} {d.day} de {mo}" if lang == "es" else f"{wd} {d.day} {mo}"


_LONG_DAYS = {"nl": ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"],
              "es": ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]}


def localize(soup, lang: str, rel_path: str, langs=None):
    html_lang, og_locale = LANGS[lang]

    # per-language values from generate.py first (never machine-translated)
    apply_l10n(soup, lang)

    # text nodes (covers <title>; brand logo skipped)
    for node in soup.find_all(string=True):
        if type(node) is not NavigableString:         continue  # skip Doctype/Comment/CData
        if node.parent and node.parent.name in SKIP_PARENTS: continue
        if in_brand(node):                            continue
        if no_translate(node):                        continue
        s = str(node)
        if translatable(s):
            node.replace_with(tr(s, lang))

    # dates stamped by generate.py as data-srdate="YYYY-MM-DD" (utility rail)
    for el in soup.find_all(attrs={"data-srdate": True}):
        _d = localize_date(el.get("data-srdate", ""), lang)
        if _d:
            el.string = _d
    for el in soup.find_all(attrs={"data-srdate-long": True}):
        _d = localize_date(el.get("data-srdate-long", ""), lang, long=True)
        if _d:
            el.string = _d

    # alt attributes
    for el in soup.find_all(attrs={"alt": True}):
        if el.get("translate") == "no": continue
        if translatable(el["alt"]): el["alt"] = tr(el["alt"], lang)

    # zh/fr/pt only: input placeholders (search boxes, submit forms). NL/ES never
    # did this, and are left exactly as they were.
    if lang in HAND_LANGS:
        for el in soup.find_all(attrs={"placeholder": True}):
            v = el.get("placeholder", "")
            if translatable(v):
                el["placeholder"] = tr(v, lang)

    # head meta + title
    for sel, attr in [("meta[name=description]", "content"),
                      ("meta[property='og:description']", "content"),
                      ("meta[property='og:title']", "content"),
                      ("meta[name='twitter:title']", "content"),
                      ("meta[name='twitter:description']", "content")]:
        for el in soup.select(sel):
            v = el.get(attr, "")
            if v and translatable(v): el[attr] = tr(v, lang)
    # NB: <title> text is handled by the text-node loop above (don't double-process)
    for sel in ("meta[name=description]", "meta[property='og:description']",
                "meta[name='twitter:description']"):
        for el in soup.select(sel):
            v = el.get("content", "")
            if lang == "zh":
                if len(v) > 81:
                    el["content"] = cap_meta_zh(v)
            elif len(v) > 160:
                el["content"] = cap_meta(v)

    # html lang + og:locale (+ alternates)
    if soup.html: soup.html["lang"] = html_lang
    for el in soup.select("meta[property='og:locale']"):
        el["content"] = og_locale
    inject_og_alternates(soup, lang, langs)

    # JSON-LD: localize internal page URLs + inLanguage (schema text stays neutral)
    localize_jsonld(soup, lang)

    # canonical + og:url -> prefix the path for non-en
    prefix = "" if lang == "en" else f"/{lang}"
    canon = f"{SITE_URL}{prefix}/{url_path(rel_path)}".replace("/index.html", "/")
    # Redirect stubs must keep pointing at their target, never self-canonicalize.
    _STUBS = {"today.html": "/daily-notices.html",
              "worldcup-2026.html": "/matches.html",
              "seogs-2026.html": "/events.html",
              "nature.html": "/activities.html",
              "real-estate.html": "/doing-business-in-suriname",
              # Marketplace retired Sep 28 2026 (generate._retired_stub)
              "marketplace/index.html": "/doing-business-in-suriname",
              "post-ad.html": "/doing-business-in-suriname",
              "my-ads.html": "/doing-business-in-suriname"}
    _stub_m = soup.select_one('meta[name="esr-stub"]') if soup.head else None
    if _stub_m is not None and rel_path not in _STUBS and _stub_m.get("content", "").startswith("/"):
        _STUBS[rel_path] = _stub_m["content"]
    if rel_path not in _STUBS:
        for el in soup.select("link[rel=canonical]"):
            el["href"] = canon
        for el in soup.select("meta[property='og:url']"):
            el["content"] = canon
    else:
        _t = _STUBS[rel_path]
        _tgt = f"{SITE_URL}{prefix}{_t}"
        for el in soup.select("link[rel=canonical]"):
            el["href"] = _tgt
        for el in soup.select("meta[property='og:url']"):
            el["content"] = _tgt
        if lang != "en":
            for m in soup.select('meta[http-equiv="refresh"]'):
                # a stub kept from an earlier build is already link-cleaned ("/events",
                # not "/events.html"), so a plain replace missed it and those copies
                # forwarded to English: set the target outright (16 Nov 2026)
                m["content"] = _REFRESH_RE.sub(lambda _rm: _rm.group(1) + f"/{lang}{_t}",
                                               m.get("content", ""), count=1)
            for a in soup.select("a[href]"):
                if a["href"] in (_t, clean_url(_t)):
                    a["href"] = f"/{lang}{_t}"
    # keep translated nav labels on a single row (they run longer than English)
    if soup.head:
        _st = soup.new_tag("style"); _st.string = "nav button,nav a{white-space:nowrap}"
        soup.head.append(_st)
    finish_l10n(soup)
    inject_hreflang(soup, rel_path, langs)
    inject_switcher(soup, lang, rel_path)
    clean_page_links(soup)
    return soup

# ── per-page hreflang/x-default (identical set on every tree) ─────────────────
# Clean URLs: pages listed here are published without ".html" (GitHub Pages
# serves x.html at /x). These 33 are the old business-tool URLs (now redirect
# stubs to surinamebusiness.com, _SB_MOVED in generate.py); the list was read
# from business_pages.BIZ_FILES until that module was removed on 2 Dec 2026.
_CLEAN_FILES = {
    "business.html", "btw-calculator.html", "salary-calculator.html", "minimum-wage-suriname.html",
    "timesheet.html", "vacation-calculator.html", "payslip-generator.html", "income-tax-calculator.html",
    "tax-deadlines.html", "working-days-calculator.html", "pricing-calculator.html",
    "import-cost-calculator.html", "invoice-generator.html", "receipt-generator.html",
    "payment-reminder.html", "btw-register.html", "amount-in-words.html", "cash-counter.html",
    "loan-calculator.html", "break-even-calculator.html", "qr-code-generator.html",
    "barcode-generator.html", "pdf-tools.html", "image-tools.html", "business-card-maker.html",
    "government-tenders.html", "max-prices-basic-goods.html", "start-business-suriname.html",
    "btw-guide-suriname.html", "hiring-staff-suriname.html", "import-export-suriname.html",
    "business-financing-suriname.html", "government-contacts-suriname.html",
}
# Non-business pages that are also published without ".html" (keep in sync with
# the hrefs/canonical in generate.py).
_CLEAN_FILES |= {"about-suriname.html", "heiligenweg-jam.html"}
# Event pages (generate.build_events_page, Oct 2026): /event-<id> and /events-this-weekend
_CLEAN_FILES |= {p.name for p in ROOT.glob("event-*.html")} | {"events-this-weekend.html"}
# Clean URLs everywhere (18 Oct 2026): every other top-level page is published
# without ".html" too. generate.py and the other builders still write
# "x.html" hrefs; clean_page_links() below rewrites them on every tree, so no
# template needs to change. Kept with ".html": the homepage, the GitHub Pages
# 404, the service worker's offline page, verification files, and any name
# that has a folder of the same name (/x would serve the folder).
_KEEP_HTML = {"index.html", "404.html", "offline.html"}
for _p in ROOT.glob("*.html"):
    _n = _p.name
    if _n in _KEEP_HTML or _n.startswith(("google", "yandex_", "pinterest-")):
        continue
    if (ROOT / _p.stem).exists():
        continue
    _CLEAN_FILES.add(_n)

_HREF_HTML_RE = re.compile(
    r'^(?P<pre>(?:https?://(?:www\.)?exploresuriname\.com)?/?(?:\.\.?/)*(?:(?:nl|es|zh|fr|pt)/)?)'
    r'(?P<name>[A-Za-z0-9_-]+)\.html(?P<rest>[?#].*)?$')
_ABS_HTML_RE = re.compile(
    r'(https://exploresuriname\.com/(?:(?:nl|es|zh|fr|pt)/)?)([A-Za-z0-9_-]+)\.html(?=["?#\s<]|$)')
_REFRESH_RE = re.compile(r'(url=)([^\s;"\']+)', re.I)


def clean_url(u: str) -> str:
    """'news.html?x#y' -> 'news?x#y' for clean top-level pages; anything else unchanged.
    Only the '.html' is dropped, so a relative link still resolves to the same page."""
    if not u or ".html" not in u:
        return u
    m = _HREF_HTML_RE.match(u.strip())
    if not m or (m.group("name") + ".html") not in _CLEAN_FILES:
        return u
    return m.group("pre") + m.group("name") + (m.group("rest") or "")


def _clean_abs(text: str) -> str:
    return _ABS_HTML_RE.sub(
        lambda m: m.group(1) + m.group(2) if (m.group(2) + ".html") in _CLEAN_FILES else m.group(0),
        text)


def clean_page_links(soup):
    """Point every internal link, canonical, og:url, redirect and JSON-LD URL at
    the clean (no '.html') address. Idempotent."""
    for tag, attr in (("a", "href"), ("link", "href"), ("area", "href"), ("form", "action")):
        for el in soup.find_all(tag, attrs={attr: True}):
            v = el.get(attr)
            if isinstance(v, str) and ".html" in v:
                nv = clean_url(v)
                if nv != v:
                    el[attr] = nv
    for el in soup.find_all("meta", attrs={"content": True}):
        v = el.get("content", "")
        if ".html" not in v:
            continue
        if el.get("property") in ("og:url",) or el.get("name") in ("twitter:url",):
            el["content"] = clean_url(v)
        elif (el.get("http-equiv") or "").lower() == "refresh":
            el["content"] = _REFRESH_RE.sub(lambda m: m.group(1) + clean_url(m.group(2)), v)
    for sc in soup.find_all("script", attrs={"type": "application/ld+json"}):
        raw = sc.string
        if raw and ".html" in raw:
            new = _clean_abs(raw)
            if new != raw:
                sc.string = new


def url_path(rel_path: str) -> str:
    """Public path for a file path (index.html -> '', clean pages lose .html)."""
    if rel_path in _CLEAN_FILES:
        return rel_path[:-5]
    return rel_path


def inject_hreflang(soup, rel_path: str, langs=None):
    head = soup.head
    if not head: return
    for el in head.select("link[rel='alternate'][hreflang]"):
        el.decompose()
    def url_for(code):
        pre = "" if code == "en" else f"/{code}"
        return f"{SITE_URL}{pre}/{url_path(rel_path)}".replace("/index.html", "/")
    for code in (langs or ALL_LANGS):
        tag = soup.new_tag("link", rel="alternate", hreflang=HREFLANG[code], href=url_for(code))
        head.append(tag)
    xd = soup.new_tag("link", rel="alternate", hreflang="x-default", href=url_for("en"))
    head.append(xd)

# ── og:locale:alternate (signal the other available locales) ──────────────────
def inject_og_alternates(soup, lang: str, langs=None):
    head = soup.head
    if not head: return
    for el in head.select("meta[property='og:locale:alternate']"):
        el.decompose()
    anchor = soup.select_one("meta[property='og:locale']")
    for code, (_h, oglc) in LANGS.items():
        if code == lang or (langs and code not in langs): continue
        tag = soup.new_tag("meta"); tag["property"] = "og:locale:alternate"; tag["content"] = oglc
        (anchor.insert_after if anchor is not None else head.append)(tag)

# ── JSON-LD localization: prefix internal page URLs, set inLanguage ────────────
_LD_ASSET_RE = re.compile(r'\.(?:jpg|jpeg|png|webp|gif|svg|ico|css|js|xml|json|mp4|pdf|woff2?|ttf)(?:$|\?)', re.I)
def localize_jsonld(soup, lang: str):
    if lang == "en": return
    base = SITE_URL + "/"
    prefix = f"{SITE_URL}/{lang}/"
    def loc_url(u):
        if not isinstance(u, str) or not u.startswith(base):
            return u
        rest = u[len(base):]                 # path (+ optional ?query/#frag)
        path = rest.split("?", 1)[0].split("#", 1)[0]
        if _LD_ASSET_RE.search(path):        # leave images/assets at root (no lang variant)
            return u
        if rest.startswith(f"{lang}/"):      # already localized
            return u
        return prefix + rest
    def walk(o):
        if isinstance(o, dict):
            return {k: (HREFLANG.get(lang, lang) if k == "inLanguage"
                        else loc_url(v) if isinstance(v, str)
                        else walk(v))
                    for k, v in o.items()}
        if isinstance(o, list):
            return [walk(i) for i in o]
        if isinstance(o, str):
            return loc_url(o)
        return o
    def _loc_text(node):
        # Localize rich-result text (breadcrumb labels, FAQ Q&A) via the existing
        # translation cache. Proper/business names are not cached, so tr() returns
        # them unchanged (English fallback). Keeps schema in sync with the already
        # translated visible content -> localized SERP rich results.
        if isinstance(node, list):
            for _n in node: _loc_text(_n)
            return
        if not isinstance(node, dict): return
        _t = node.get("@type")
        if _t == "BreadcrumbList":
            for _it in (node.get("itemListElement") or []):
                if isinstance(_it, dict) and isinstance(_it.get("name"), str):
                    _it["name"] = tr(_it["name"], lang)
        elif _t in ("WebPage", "CollectionPage"):
            for _k in ("name", "description"):
                if isinstance(node.get(_k), str) and translatable(node[_k]):
                    node[_k] = tr(node[_k], lang)
        elif _t == "FAQPage":
            for _q in (node.get("mainEntity") or []):
                if isinstance(_q, dict):
                    if isinstance(_q.get("name"), str):
                        _q["name"] = tr(_q["name"], lang)
                    _a = _q.get("acceptedAnswer")
                    if isinstance(_a, dict) and isinstance(_a.get("text"), str):
                        _a["text"] = tr(_a["text"], lang)
        if isinstance(node.get("@graph"), list):
            for _n in node["@graph"]: _loc_text(_n)
    for sc in soup.select("script[type='application/ld+json']"):
        raw = sc.string
        if not raw: continue
        try:
            data = json.loads(raw)
        except Exception:
            continue                          # malformed → leave English, never break
        data = walk(data)
        _loc_text(data)
        sc.string = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

# ── language switcher injected into nav ───────────────────────────────────────
SWITCH_LABEL = {"en": "EN", "nl": "NL", "es": "ES", "zh": "中文", "fr": "FR", "pt": "PT"}
def inject_switcher(soup, lang: str, rel_path: str):
    nav = soup.find("nav")
    if not nav: return
    if nav.find(attrs={"data-langswitch": True}): return

    def href(code):
        pre = "" if code == "en" else f"/{code}"
        return (f"{pre}/{url_path(rel_path)}".replace("/index.html", "/")) or "/"

    def globe(stroke):
        svg = soup.new_tag("svg", attrs={"width":"15","height":"15","viewBox":"0 0 24 24",
                                         "fill":"none","stroke":stroke,"stroke-width":"2",
                                         "style":"flex-shrink:0"})
        svg.append(soup.new_tag("circle", attrs={"cx":"12","cy":"12","r":"9"}))
        for d in ("M3 12h18", "M12 3c2.6 2.6 2.6 15.4 0 18", "M12 3c-2.6 2.6-2.6 15.4 0 18"):
            svg.append(soup.new_tag("path", attrs={"d": d}))
        return svg

    def links(into, active_col, idle_col):
        for code in ALL_LANGS:
            a = soup.new_tag("a", href=href(code)); a.string = SWITCH_LABEL[code]
            if code == "zh": a["lang"] = "zh-Hans"
            a["style"] = (f"color:{active_col};text-decoration:underline" if code == lang
                          else f"color:{idle_col};text-decoration:none")
            into.append(a)

    # --- desktop: globe dropdown to the right of the search box, hidden on mobile ---
    holder = soup.find(attrs={"class": re.compile(r"flex items-center gap-2 flex-shrink-0")})
    if holder is not None:
        wrap = soup.new_tag("div"); wrap["data-langswitch"] = "1"
        wrap["class"] = "hidden lg:flex"
        wrap["style"] = "position:relative;align-items:center;margin-left:8px;flex-shrink:0"

        btn = soup.new_tag("button", attrs={
            "type":"button","aria-label":"Language","aria-expanded":"false",
            "onclick":("var m=this.nextElementSibling,o=m.style.display==='block';"
                       "document.querySelectorAll('[data-langmenu]').forEach(function(x){x.style.display='none';});"
                       "m.style.display=o?'none':'block';"
                       "this.setAttribute('aria-expanded',(!o).toString());"
                       "event.stopPropagation();"),
            "style":("display:flex;align-items:center;gap:5px;background:none;border:0;cursor:pointer;"
                     "font-size:12px;font-weight:600;color:#6b7280;padding:4px 7px;border-radius:8px")})
        btn.append(globe("#6b7280"))
        cur = soup.new_tag("span"); cur.string = SWITCH_LABEL[lang]; btn.append(cur)
        chev = soup.new_tag("svg", attrs={"width":"11","height":"11","viewBox":"0 0 24 24",
                                          "fill":"none","stroke":"currentColor","stroke-width":"2.5",
                                          "style":"flex-shrink:0;opacity:.7"})
        chev.append(soup.new_tag("path", attrs={"d":"M6 9l6 6 6-6","stroke-linecap":"round","stroke-linejoin":"round"}))
        btn.append(chev)
        wrap.append(btn)

        menu = soup.new_tag("div"); menu["data-langmenu"] = "1"
        menu["style"] = ("display:none;position:absolute;right:0;top:100%;margin-top:6px;background:#fff;"
                         "border:1px solid #eee;border-radius:10px;box-shadow:0 8px 24px rgba(20,42,30,.12);"
                         "padding:5px;min-width:112px;z-index:60")
        for code in ALL_LANGS:
            a = soup.new_tag("a", href=href(code)); a.string = SWITCH_LABEL[code]
            if code == "zh": a["lang"] = "zh-Hans"
            active = (code == lang)
            a["style"] = ("display:block;padding:7px 12px;border-radius:7px;font-size:13px;font-weight:600;"
                          "text-decoration:none;" + ("color:var(--forest);background:#eef4ee"
                          if active else "color:#374151"))
            menu.append(a)
        wrap.append(menu)

        sb = holder.find("button", onclick=re.compile("openSearch")) or holder.find("button")
        (sb.insert_after if sb is not None else holder.append)(wrap)

        # one outside-click handler closes any open language menu
        body = soup.body or soup
        if not soup.find(id="langswitch-js"):
            js = soup.new_tag("script", id="langswitch-js")
            js.string = ("document.addEventListener('click',function(){"
                         "document.querySelectorAll('[data-langmenu]').forEach(function(x){"
                         "x.style.display='none';var b=x.previousElementSibling;"
                         "if(b)b.setAttribute('aria-expanded','false');});});")
            body.append(js)

    # --- mobile: row at the top of the hamburger menu (keeps the hamburger intact) ---
    mm = soup.find(id="mm")
    if mm is not None:
        m = soup.new_tag("div"); m["data-langswitch-mobile"] = "1"
        # six languages since Oct 2026: wrap (instead of overflowing a 360px phone)
        # when the "Install app" button is shown next to them
        m["style"] = ("display:flex;flex-wrap:wrap;row-gap:8px;align-items:center;gap:16px;padding:10px 2px 12px;"
                      "margin-bottom:4px;border-bottom:1px solid #eee;font-size:15px;font-weight:600")
        m.append(globe("#6b7280"))
        links(m, "var(--forest)", "#6b7280")
        _ib = soup.new_tag("button", attrs={"id":"pwa-nav","type":"button","onclick":"pwaInstall()","aria-label":"Install app","style":"display:none;margin-left:auto;align-items:center;gap:6px;background:var(--forest);color:#fff;border:0;border-radius:999px;padding:7px 14px;font-size:13px;font-weight:700;cursor:pointer;flex-shrink:0"})
        _isvg = soup.new_tag("svg", attrs={"width":"15","height":"15","viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":"2","style":"flex-shrink:0"})
        _isvg.append(soup.new_tag("path", attrs={"stroke-linecap":"round","stroke-linejoin":"round","d":"M12 4v10m0 0l-4-4m4 4l4-4M5 20h14"}))
        _ib.append(_isvg)
        _ilbl = soup.new_tag("span"); _ilbl.string = "Install"
        _ib.append(_ilbl)
        m.append(_ib)
        mm.insert(0, m)

# ── per-build volatile markup (kept OUT of the page hash, spliced back in) ────
# generate.py stamps three things on (nearly) every page that change between
# builds without changing anything translatable in the page body:
#   * the utility rail above the nav: live °C, USD rate, outage count, date
#   * JSON-LD "dateModified" (today's date)
#   * the tailwind.css?v=<hash> cache-buster
# Hashing them made every page miss the incremental cache on every 15-min run
# (e.g. "1656 pages translated, 18 reused"). They are now stripped before
# hashing; on a hit the cached NL/ES file gets the fresh values spliced in. If
# the counts don't line up for any reason, the page is fully rebuilt instead,
# so this can only ever fall back to the old behaviour, never serve stale text.
_RAIL_RE   = re.compile(r'<div class="util-rail">.*?</div></div></div>', re.S)
_LDDATE_RE = re.compile(r'("dateModified":\s?")(\d{4}-\d{2}-\d{2})(")')
_TWV_RE    = re.compile(r'(tailwind\.css\?v=)([0-9A-Za-z]+)')

def stable_hash(html: str) -> str:
    """md5 of the English page with the per-build volatile markup removed."""
    t = _RAIL_RE.sub("", html)
    t = _LDDATE_RE.sub(r"\1\3", t)
    t = _TWV_RE.sub(r"\1", t)
    return hashlib.md5(t.encode("utf-8")).hexdigest()

def _localize_rail(frag: str, lang: str) -> str:
    """The rail through the same text/date rules localize() applies to a page."""
    soup = BeautifulSoup(frag, "lxml")
    rail = soup.find("div", class_="util-rail")
    if rail is None:
        return None
    for node in rail.find_all(string=True):
        if type(node) is not NavigableString:         continue
        if node.parent and node.parent.name in SKIP_PARENTS: continue
        if in_brand(node):                            continue
        if no_translate(node):                        continue
        s = str(node)
        if translatable(s):
            node.replace_with(tr(s, lang))
    for el in rail.find_all(attrs={"data-srdate": True}):
        _d = localize_date(el.get("data-srdate", ""), lang)
        if _d:
            el.string = _d
    for el in rail.find_all(attrs={"data-srdate-long": True}):
        _d = localize_date(el.get("data-srdate-long", ""), lang, long=True)
        if _d:
            el.string = _d
    clean_page_links(rail)
    return serialize(rail)

def refresh_volatile(cached: str, en_html: str, lang: str):
    """Cached NL/ES page with this build's rail/dates/CSS version, or None."""
    en_rails = _RAIL_RE.findall(en_html)
    if len(_RAIL_RE.findall(cached)) != len(en_rails):
        return None
    loc = [_localize_rail(r, lang) for r in en_rails]
    if any(x is None for x in loc):
        return None
    it = iter(loc)
    out = _RAIL_RE.sub(lambda m: next(it), cached)

    en_dates = [m.group(2) for m in _LDDATE_RE.finditer(en_html)]
    if len(_LDDATE_RE.findall(out)) != len(en_dates):
        return None
    it = iter(en_dates)
    out = _LDDATE_RE.sub(lambda m: m.group(1) + next(it) + m.group(3), out)

    en_v = {m.group(2) for m in _TWV_RE.finditer(en_html)}
    if len(en_v) > 1:
        return None
    if en_v:
        if not _TWV_RE.search(out):
            return None
        v = en_v.pop()
        out = _TWV_RE.sub(lambda m: m.group(1) + v, out)
    elif _TWV_RE.search(out):
        return None
    return out

# ── walk the English tree ─────────────────────────────────────────────────────
# Pages whose text is mostly a live feed (headlines, fixtures, flights, rates).
LIVE_FEED_PAGES = {"news.html", "matches.html", "flights.html", "currency.html",
                   "conditions.html", "daily-notices.html", "atms.html"}


def english_pages():
    for p in ROOT.glob("*.html"):
        yield p, p.name
    for p in (ROOT / "listing").glob("*/index.html"):
        yield p, f"listing/{p.parent.name}/index.html"
    # Flora & Fauna section (flora_fauna_pages.py): hub, groups, species
    for p in sorted((ROOT / "flora-fauna").rglob("index.html")):
        yield p, p.relative_to(ROOT).as_posix()
    # Marketplace browse page + ads. The seller's own text carries
    # translate="no", so only the page furniture is localised.
    if (ROOT / "marketplace" / "index.html").exists():
        yield ROOT / "marketplace" / "index.html", "marketplace/index.html"
    for p in (ROOT / "marketplace").glob("*/index.html"):
        yield p, f"marketplace/{p.parent.name}/index.html"

_FF_SRC_LINE_RE = re.compile(r'<meta name="ff-src" content="[0-9a-f]{32}">\n?')
KNOWN = {}   # build cache of the last run (set in main before the workers fork)
# Pages moved to surinamebusiness.com (generate._moved_stub, 18 Oct 2026).
# content = "<English URL>|<Dutch URL>" on the sister site.
_MOVED_RE = re.compile(r'<meta name="esr-moved" content="([^"|]+)\|([^"]+)">')


# ── Copies hidden from Google only (28 Dec 2026, after the 18 Dec traffic drop) ─
# The es/zh/fr/pt copies of business listings and of community events (their text
# is English on purpose) get <meta name="googlebot" content="noindex,follow"> and
# stay out of the sitemap. Visitors, Bing and the language menu are unaffected.
# English, Dutch, the holiday/annual events of events.json (hand translated) and
# every other section stay in Google. To undo: make G_HIDE_LANGS an empty tuple.
G_HIDE_LANGS = ("es", "zh", "fr", "pt")
try:
    _G_OWN_EVENTS = {str(e.get("id")) for e in
                     json.load(open(ROOT / "events.json", encoding="utf-8")).get("events", []) if e.get("id")}
except Exception:
    _G_OWN_EVENTS = None        # unreadable: hide no event page
# Things to Do guides share the /listing/ address but are hand translated in every
# language: they stay in Google (activity-*, nature-* and the listings with their own
# text in things_to_do.json, such as Jodensavanne and Fort Zeelandia).
try:
    _G_GUIDES = {k for k in json.load(open(ROOT / "data" / "things_to_do.json", encoding="utf-8"))
                 if not k.startswith("_")}
except Exception:
    _G_GUIDES = set()

def google_hidden(path: str, lang: str) -> bool:
    """path = English file or URL path, e.g. listing/x/index.html, /event-y"""
    if lang not in G_HIDE_LANGS:
        return False
    p = path.lstrip("/")
    if p.startswith("listing/"):
        slug = p.split("/")[1]
        return not (slug.startswith(("activity-", "nature-")) or slug in _G_GUIDES)
    if p.startswith("event-") and _G_OWN_EVENTS:
        return re.sub(r"\.html$", "", p)[len("event-"):] not in _G_OWN_EVENTS
    return False

def inject_google_hidden(soup, rel: str, lang: str):
    head = soup.head
    if head is None or not google_hidden(rel, lang):
        return
    if head.select_one("meta[http-equiv='refresh'], meta[name='googlebot']"):
        return
    rb = head.select_one("meta[name='robots']")
    if rb is not None and "noindex" in (rb.get("content") or ""):
        return
    tag = soup.new_tag("meta")
    tag["name"] = "googlebot"
    tag["content"] = "noindex,follow"
    (rb.insert_after if rb is not None else head.append)(tag)

def process_page(job):
    """One English page: always re-finalize EN, emit nl/es only when stale.

    Runs in a worker process. Everything it touches (the translation cache,
    PROTECTED) is read-only and inherited by fork, so there is nothing to pickle
    beyond the small job tuple and the returned segment list.
    """
    global _DEPS
    src_str, rel, old_hash = job
    src = Path(src_str)
    # build cache entry: [English page hash, dep_digest, keys looked up beyond segs]
    old = old_hash if isinstance(old_hash, list) and len(old_hash) == 3 else None

    raw = src.read_bytes()
    # match Path.read_text()'s universal newlines so output is byte-for-byte
    # identical to the pre-incremental version on CRLF checkouts too
    html = raw.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    # A page kept from the previous build (e.g. business pages when their engine
    # tests fail) still has its menu in /assets/n-*.js: put it back inline so it
    # is translated like any fresh page (nav_extract.py moves it out again).
    if 'data-nf=""' in html:
        import nav_extract
        html = nav_extract.inline(html, rel)

    # Redirect stub to surinamebusiness.com: copied as-is (no hreflang, switcher
    # or translation; it only forwards). /nl/ forwards to the Dutch page there,
    # every other tree to the English page. The English file is left untouched.
    _mv = _MOVED_RE.search(html)
    if _mv:
        en_t, nl_t = _mv.group(1), _mv.group(2)
        for lang in TARGETS:
            t = nl_t if lang == "nl" else en_t
            out = ROOT / lang / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(html.replace(en_t + '"', t + '"')
                               .replace('<html lang="en">', f'<html lang="{lang}">', 1),
                           encoding="utf-8")
        return rel, stable_hash(html), [], False, None, None, False

    mk = ff_marker(html) if ff_marker else None
    if mk and mk[0] == "built":
        # finished last build and untouched since (generate.py saw the same source)
        info = ff_skippable(rel, mk, KNOWN)
        if info is not None:
            return rel, old_hash, info[1], True, info[2], info, True
        # Not vouched for and not restored (ff_restore_sources runs first, so this
        # should not happen): never rebuild the language copies from a finished
        # page (its per-language text is gone). Leave every file as it is.
        print(f"i18n: WARNING {rel}: finished page not restored, left as is")
        info = FF_META.get(rel)
        return rel, old_hash or stable_hash(html), (info[1] if info else []), True, \
            (info[2] if info else None), info, True
    new_hash = stable_hash(html)

    # finalize English in place (hreflang + switcher only, no translation).
    # never skipped: generate.py rewrites this file from scratch every run.
    en_soup = BeautifulSoup(html, "lxml")
    segs = collect_segments(en_soup)
    langs = page_langs(en_soup)
    ff_src = None
    _m = en_soup.find("meta", attrs={"name": "ff-src"}) if mk else None
    if _m is not None:
        _m["name"] = "ff-built"
        ff_src = _m.get("content")
    targets = [l for l in TARGETS if l in langs]
    apply_l10n(en_soup, "en")
    finish_l10n(en_soup)
    inject_hreflang(en_soup, rel, langs)
    inject_og_alternates(en_soup, "en", langs)
    inject_switcher(en_soup, "en", rel)
    clean_page_links(en_soup)
    src.write_text(serialize(en_soup), encoding="utf-8")

    # a language this page no longer exists in: remove the old copy
    for lang in TARGETS:
        if lang not in targets and (ROOT / lang / rel).exists():
            (ROOT / lang / rel).unlink()

    seg_set = set(segs)
    reuse = (old is not None and old[0] == new_hash
             and old[1] == dep_digest(dep_closure(seg_set | set(old[2])))
             and all((ROOT / lang / rel).exists() for lang in targets))
    entry = old

    if reuse:
        # same page body; only rail/dates/CSS version moved -> splice, don't re-render
        fresh = {}
        for lang in targets:
            out = ROOT / lang / rel
            upd = refresh_volatile(out.read_text(encoding="utf-8"), html, lang)
            if upd is None:
                reuse = False
                break
            fresh[out] = upd
        if reuse:
            for out, upd in fresh.items():
                out.write_text(upd, encoding="utf-8")

    if not reuse:
        # the ff-src marker only matters on the English source; the language
        # copies are built exactly as before it existed
        src_html = _FF_SRC_LINE_RE.sub("", html, count=1) if ff_src else html
        _DEPS = set()
        try:
            for lang in targets:
                soup = BeautifulSoup(src_html, "lxml")
                localize(soup, lang, rel, langs)
                inject_google_hidden(soup, rel, lang)
                out = ROOT / lang / rel
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_text(serialize(soup), encoding="utf-8")
            deps = _DEPS
        finally:
            _DEPS = None
        extra = sorted(deps - dep_closure(seg_set))
        entry = [new_hash, dep_digest(dep_closure(seg_set | set(extra))), extra]

    plangs = None if len(langs) == len(ALL_LANGS) else langs
    ffinfo = [ff_src, sorted(segs), plangs] if ff_src else None
    return rel, entry, sorted(segs), reuse, plangs, ffinfo, False


def main():
    t0 = time.time()
    # Shared CSS/JS (asset_extract.py): move the blocks every page repeats into
    # /assets/ BEFORE the language trees are copied from the English pages.
    # Skipped on --only runs (they see a subset of the site). If it fails, the
    # pages simply keep their inline blocks.
    global KNOWN
    key   = build_key()
    KNOWN = load_build_cache(key)
    try:
        _restored = ff_restore_sources(KNOWN)
        if _restored:
            print(f"i18n: flora & fauna: {_restored} finished pages rebuilt from source")
    except Exception as _fe:
        print(f"i18n: flora & fauna restore failed ({_fe})")
        raise
    if not ONLY:
        try:
            import asset_extract
            print(asset_extract.run(english_pages()))
        except Exception as _ae:
            print(f"assets: skipped ({_ae})")
    pages = list(english_pages())
    if ONLY:
        pages = [(p, rel) for (p, rel) in pages if p.name in ONLY or rel in ONLY]

    known = KNOWN
    jobs  = [(str(p), rel, known.get(rel)) for (p, rel) in pages]

    # Only fork is safe here: a spawned worker re-imports this module with a
    # different sys.argv, which would drop --stub/--only and reload the
    # translation cache per process. Windows/macOS therefore run serial.
    try:
        ctx = multiprocessing.get_context("fork")
    except ValueError:
        ctx = None
    workers = JOBS or min(len(jobs), os.cpu_count() or 1) or 1
    if ctx is None and workers > 1:
        workers = 1
        print("i18n: no fork() on this platform, running serial")
    print(f"i18n: {len(jobs)} source pages | stub={STUB} | cache={len(cache)} keys "
          f"| reusable={len(known)} | workers={workers}")

    all_segments = set()
    stable_segments = set()   # seen on at least one page that is not a live feed
    hashes = {}
    reused = 0
    skipped = 0
    ff_meta = {}
    partial_langs = {}   # url path -> languages, for pages not in every tree

    def absorb(result):
        nonlocal reused, skipped
        rel, h, segs, was_reused, plangs, ffinfo, was_skipped = result
        if ffinfo:
            ff_meta[rel] = ffinfo
        if was_skipped:
            skipped += 1
        if plangs:
            partial_langs["/" + url_path(rel).replace("index.html", "")] = plangs
        hashes[rel] = h
        all_segments.update(segs)
        if rel not in LIVE_FEED_PAGES:
            stable_segments.update(segs)
        if was_reused:
            reused += 1

    if workers > 1 and len(jobs) > 1:
        with ctx.Pool(workers) as pool:
            for result in pool.imap_unordered(process_page, jobs, chunksize=4):
                absorb(result)
    else:
        for job in jobs:
            absorb(process_page(job))

    print(f"i18n: {len(jobs) - reused} pages translated, {reused} reused from cache"
          f" ({skipped} unchanged flora & fauna pages skipped)")

    # per-language search index (names/areas identical; category labels translated)
    si = ROOT / "search-index.json"
    if si.exists():
        data = json.load(open(si, encoding="utf-8"))
        # clean URLs (see clean_page_links): English index rewritten in place
        _si_dirty = False
        for e in data:
            if isinstance(e.get("u"), str):
                _cu = clean_url(e["u"])
                if _cu != e["u"]:
                    e["u"] = _cu; _si_dirty = True
        if _si_dirty and not ONLY:
            si.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        for lang in TARGETS:
            out = ROOT / lang / "search-index.json"
            # entries with "ffu" (Flora & Fauna species) point at a page that only
            # exists in English; in the other trees use their fallback URL
            loc = [{**e, "c": tr(e.get("c", ""), lang), **({"u": e["ffu"]} if e.get("ffu") else {})}
                   for e in data]
            for e in loc:
                if isinstance(e.get("u"), str):
                    e["u"] = clean_url(e["u"])
            out.write_text(json.dumps(loc, ensure_ascii=False, separators=(",", ":")),
                           encoding="utf-8")

    # A --only run has seen a subset of the site, so anything derived from the
    # FULL page set would be written truncated. Skip those writes instead of
    # clobbering them (this used to require backing up 3 files by hand).
    if ONLY:
        print("i18n: --only run; sitemap, i18n_segments.json and the build cache left untouched")
    else:
        purge_orphan_listings()
        localize_sitemap(partial_langs)

        # dump the segment inventory (zh_pending.py reads it to list missing
        # hand translations). Complete even on a fully cached run: every English
        # page is still parsed. Stable text first, then headlines and fixtures
        # that are gone tomorrow.
        _ordered = sorted(stable_segments) + sorted(all_segments - stable_segments)
        (ROOT / "i18n_segments.json").write_text(
            json.dumps(_ordered, ensure_ascii=False, indent=0),
            encoding="utf-8")
        print(f"i18n: collected {len(all_segments)} unique segments -> i18n_segments.json")

        if not STUB:
            BUILD_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
            BUILD_CACHE_FILE.write_text(
                json.dumps({"key": key, "pages": hashes, "ff": ff_meta}, separators=(",", ":"),
                           sort_keys=True),
                encoding="utf-8")

    # Shared menu contents (nav_extract.py): runs after every language tree is
    # written. If it fails, pages simply keep their inline menu.
    try:
        import nav_extract
        print(nav_extract.run(cleanup=not ONLY))
    except Exception as _ne:
        print(f"nav: skipped ({_ne})")

    print(f"i18n: done in {time.time() - t0:.1f}s")
    _stage_new_dirs()


def _stage_new_dirs():
    """
    update.yml only `git add`s the folders it names, and workflow files cannot
    be edited from here. This is the last build step that writes pages before
    the commit step, so new top-level folders get staged here instead. The
    commit step's `git diff --staged` then picks them up. CI only.
    """
    if not os.environ.get("GITHUB_ACTIONS"):
        return
    import subprocess
    for d in ("marketplace", "zh", "fr", "pt", "flora-fauna", "assets", "sitemaps"):
        if (ROOT / d).is_dir():
            r = subprocess.run(["git", "add", "-A", d], cwd=ROOT, capture_output=True, text=True)
            print(f"i18n: staged {d}/ ({'ok' if r.returncode == 0 else r.stderr.strip()})")


# ── orphaned listing copies (SEO audit 19 Oct 2026) ─────────────────────────
# generate.py purges listing/<slug>/ when a listing is removed, but the copies in
# the language trees were only ever removed page by page while the English page
# still existed. Removed listings (e.g. 597-savri, the-rose-manor) kept serving
# 200 under /nl/ and /es/ while the English URL was a 404.
def purge_orphan_listings():
    en_root = ROOT / "listing"
    if not en_root.is_dir():
        return
    en = {d.name for d in en_root.iterdir() if (d / "index.html").exists()}
    if len(en) < 500:          # a broken or partial build: never mass-delete
        print(f"i18n: only {len(en)} English listings found - orphan purge skipped")
        return
    n = 0
    for lang in TARGETS:
        lr = ROOT / lang / "listing"
        if not lr.is_dir():
            continue
        for d in lr.iterdir():
            if d.is_dir() and d.name not in en:
                shutil.rmtree(d, ignore_errors=True)
                n += 1
                print(f"i18n: removed orphaned {lang}/listing/{d.name}/")
    if n:
        print(f"i18n: {n} orphaned listing copies removed")


# ── multilingual sitemap (adds nl/es URLs + xhtml:link alternates) ────────────
def localize_sitemap(partial_langs=None):
    partial_langs = partial_langs or {}
    sm = ROOT / "sitemap.xml"
    if not sm.exists() or sm.stat().st_size == 0:
        return
    import re as _re
    txt = sm.read_text(encoding="utf-8")
    if "<sitemapindex" in txt[:400]:
        # Already localized and split (build_i18n ran twice without generate.py
        # rewriting sitemap.xml in between): leave the index and its parts alone.
        print("i18n: sitemap.xml is already a sitemap index - left untouched")
        return
    # Parse each <url> block so the English lastmod/changefreq/priority survive
    # into the localized sitemap. generate.py computes a hash-based lastmod
    # (only advances when content changes); without this it was being dropped.
    # The nl/es variants inherit the same values as their English source.
    url_blocks = _re.findall(r"<url>(.*?)</url>", txt, _re.S)
    def _tag(block, name):
        m = _re.search(rf"<{name}>(.*?)</{name}>", block, _re.S)
        return m.group(1).strip() if m else None
    def path_of(u): return u[len(SITE_URL):] or "/"
    def alt_links(path):
        out = []
        for code in partial_langs.get(path, ALL_LANGS):
            pre = "" if code == "en" else f"/{code}"
            out.append(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[code]}" href="{SITE_URL}{pre}{path}"/>')
        out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{path}"/>')
        return "\n".join(out)
    # Split by section and language (SEO audit 19 Oct 2026): sitemap.xml becomes
    # a sitemap index and Search Console / Bing report indexation per part
    # (e.g. "listings-fr", "species-en"), which the Flora & Fauna pruning
    # decision needs. indexnow_ping.py follows the index.
    try:
        _sp = json.load(open(ROOT / "data" / "flora_fauna" / "species.json", encoding="utf-8"))
        _species = {x["p"] for x in _sp.get("species", []) if x.get("p")}
    except Exception:
        _species = set()
    def _bucket(path):
        if path.startswith("/listing/"):
            return "listings"
        if path.startswith("/event-") or path.startswith("/events"):
            return "events"
        if path.startswith("/flora-fauna/"):
            parts = [x for x in path.split("/") if x]
            return "species" if (len(parts) == 2 and parts[1] in _species) else "flora-fauna"
        return "pages"
    parts = {}          # "listings-nl" -> [url blocks]
    part_lastmod = {}
    blocks = []
    pages = 0
    for blk in url_blocks:
        loc = _tag(blk, "loc")
        if not loc:
            continue
        path = path_of(loc)
        if re.match(r"^/[A-Za-z0-9_-]+\.html$", path) and path[1:] in _CLEAN_FILES:
            path = path[:-5]   # clean URL (see clean_page_links)
        # Idempotency guard: if this function runs twice without generate.py
        # rewriting sitemap.xml in between, the file already contains /nl/ and
        # /es/ URLs. Re-prefixing them produced /nl/nl/… entries (a 20k-URL
        # sitemap full of 404s). Only English paths are localized.
        if re.match(r"^/(nl|es|zh|fr|pt)(/|$)", path):
            continue
        pages += 1
        meta = ""
        for _t in ("lastmod", "changefreq", "priority"):
            _v = _tag(blk, _t)
            if _v:
                meta += f"    <{_t}>{_v}</{_t}>\n"
        _lm = _tag(blk, "lastmod") or ""
        _bk = _bucket(path)
        for code in partial_langs.get(path, ALL_LANGS):
            if google_hidden(path, code):
                continue
            pre = "" if code == "en" else f"/{code}"
            _name = f"{_bk}-{code}"
            parts.setdefault(_name, []).append(
                f"  <url>\n    <loc>{SITE_URL}{pre}{path}</loc>\n"
                f"{meta}{alt_links(path)}\n  </url>"
            )
            if _lm > part_lastmod.get(_name, ""):
                part_lastmod[_name] = _lm
            blocks.append(_name)
    if not parts:
        print("i18n: sitemap had no URLs - left untouched", file=sys.stderr)
        return
    sm_dir = ROOT / "sitemaps"
    sm_dir.mkdir(exist_ok=True)
    order = ["pages", "listings", "events", "flora-fauna", "species"]
    names = sorted(parts, key=lambda n: (order.index(n.rsplit("-", 1)[0]) if n.rsplit("-", 1)[0] in order else 99,
                                         ([*ALL_LANGS].index(n.rsplit("-", 1)[1]) if n.rsplit("-", 1)[1] in ALL_LANGS else 99)))
    idx = []
    for name in names:
        (sm_dir / f"{name}.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(parts[name]) + "\n</urlset>\n", encoding="utf-8")
        idx.append(f"  <sitemap>\n    <loc>{SITE_URL}/sitemaps/{name}.xml</loc>\n"
                   + (f"    <lastmod>{part_lastmod[name]}</lastmod>\n" if part_lastmod.get(name) else "")
                   + "  </sitemap>")
    # parts that no longer have URLs (a section removed) must not linger
    for old in sm_dir.glob("*.xml"):
        if old.stem not in parts:
            try:
                old.unlink()
            except Exception:
                pass
    sm.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                  '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                  + "\n".join(idx) + "\n</sitemapindex>\n", encoding="utf-8")
    print(f"i18n: sitemap localized -> {pages} pages x {len(ALL_LANGS)} languages, "
          f"{len(blocks)} URLs in {len(parts)} parts (sitemap.xml = index; lastmod preserved)")


if __name__ == "__main__":
    main()
