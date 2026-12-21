"""SEOGS 2027 Delegate Guide (/seogs-2027), added 20 Dec 2026.

Deliverable of the Supporting Partnership Agreement with Global Event Partners (signed 14 Dec 2026): the Delegate
Guide at exploresuriname.com/seogs-2027 in six languages, reviewed by SEOGS before publication, with links to
delegate registration, the exhibition, sponsorship, the programme and SEOGS news throughout.

DRAFT = True while SEOGS reviews it: the page is built at its real URL but carries noindex, stays out of the
sitemap and search, and the events calendar keeps the normal /event-seogs-2027 page. After approval set
DRAFT = False: generate.py then indexes it, adds it to the sitemap/search/llms.txt and points the event at it.

Text and facts live in seogs_content.py (6 languages, hand-written). All words via data-l10n / data-l10n-group
(build_i18n.apply_l10n); nothing in translations.json. Programme, venue and company names are translate="no".
No Tailwind classes (own CSS, sg-*). Images: the banner and partner announcement SEOGS sent us to share
(images/seogs/). Every link to suriname-energy.com carries utm_campaign=seogs-2027-guide for the usage report.
ctx: PAGE_HEAD, nav_html, footer_html, SITE_URL, today (date, SR).
"""
import datetime as _dt
import html as _html
import json as _json
import urllib.parse as _up

import seogs_content as C

DRAFT = False   # 21 Dec 2026: approved by SEOGS (Catalina Velasquez), guide public

LANGS = ("en", "nl", "es", "zh", "fr", "pt")
IN_LANG = {"en": "en", "nl": "nl", "es": "es", "zh": "zh-Hans", "fr": "fr", "pt": "pt-BR"}
FILE = "seogs-2027.html"
PATH = "seogs-2027"
NAV_KEY = "events"
IMG = "/images/seogs/"
T = C.T


def esc(s):
    return _html.escape(str(s), quote=True)


def _nb(s):
    """French: no-break space before : ; ? ! (only after a normal space, so URLs are untouched)."""
    for ch in ":;?!":
        s = s.replace(" " + ch, "\u202f" + ch if ch != ":" else "\u00a0" + ch)
    return s


def _f(lg):
    return _nb if lg == "fr" else (lambda x: x)


def _fr(d):
    if isinstance(d, dict) and isinstance(d.get("fr"), str):
        d = dict(d)
        d["fr"] = _nb(d["fr"])
    return d


def _lj(d):
    return esc(_json.dumps({k: v for k, v in d.items() if k != "en" and v}, ensure_ascii=False))


def tx(d, tag="span", cls="", extra=""):
    """Plain text in 6 languages (data-l10n)."""
    d = _fr(d)
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} translate="no" data-l10n="{_lj(d)}">{esc(d["en"])}</{tag}>'


def grp(per_lang, tag="div", cls="", extra=""):
    """HTML in 6 languages (data-l10n-group): per_lang = {lg: html}."""
    c = f' class="{cls}"' if cls else ""
    kids = "".join(f'<div data-l10n-lang="{lg}"{"" if lg == "en" else " hidden"}>{per_lang[lg]}</div>'
                   for lg in LANGS if per_lang.get(lg))
    return f'<{tag}{c}{extra} translate="no" data-l10n-group>{kids}</{tag}>'


def gp(d, tag="p", cls=""):
    """One translated HTML string (may hold links) as a group."""
    c = f' class="{cls}"' if cls else ""
    return grp({lg: f"<{tag}{c}>" + _f(lg)(d[lg]) + f"</{tag}>" for lg in LANGS})


def attr(name, d):
    d = _fr(d)
    return f' {name}="{esc(d["en"])}" data-l10n-{name}="{_lj(d)}"'


def se(key):
    """Official SEOGS link with our referral tag (usage report)."""
    u = C.URL[key]
    return u + ("&" if "?" in u else "?") + C.UTM


def ext(key, label, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{esc(se(key))}" target="_blank" rel="noopener">{label}</a>'


def _gm(q):
    return "https://www.google.com/maps/search/?api=1&query=" + _up.quote(q)


def _gcal(site):
    ev = C.EVENT
    end = (_dt.date.fromisoformat(ev["end"]) + _dt.timedelta(days=1)).strftime("%Y%m%d")
    q = {"action": "TEMPLATE", "text": "SEOGS 2027: Suriname Energy, Oil & Gas Summit & Exhibition",
         "dates": ev["start"].replace("-", "") + "/" + end,
         "location": f'{ev["venue"]}, {ev["street"]}, {ev["city"]}, Suriname',
         "details": f"Delegate Guide: {site}/{PATH}\nRegistration: {C.URL['reg']}"}
    return "https://calendar.google.com/calendar/render?" + _up.urlencode(q)


# ── icons (line, currentColor) ─────────────────────────────────────────────
_SV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true">')
IC = {
    "cal": _SV + '<rect x="3" y="4.5" width="18" height="16" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/></svg>',
    "pin": _SV + '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>',
    "flame": _SV + '<path d="M12 21c-3.9 0-6.5-2.6-6.5-6 0-3.7 3.1-5.6 4-9.5 2 1.2 3.4 3.3 3.5 5.3 1-.6 1.7-1.6 2-2.8 1.8 1.6 3.5 4.2 3.5 7 0 3.4-2.6 6-6.5 6z"/></svg>',
    "arrow": _SV + '<path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "ext": _SV + '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
    "cash": _SV + '<rect x="2.5" y="6" width="19" height="12" rx="1.6"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/></svg>',
    "sun": _SV + '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6 6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></svg>',
    "plane": _SV + '<path d="M2.5 13.5 21 7.5c.8-.3 1.2.8.5 1.3L7 18.5l-1.5-3.8L2.5 13.5z"/><path d="M9.5 14.2 13 21l2-1-1.5-7"/></svg>',
    "tag": _SV + '<path d="M3 12.6V4a1 1 0 0 1 1-1h8.6l8.4 8.4-9.4 9.4z"/><circle cx="8" cy="8" r="1.5"/></svg>',
}

PAGE_CSS = r"""
.sg{--forest:#1B4332;--forest2:#2D6A4F;--deep:#11291f;--coral:#E76F51;--gold:#F2C14E;--ink:#233028;--mu:#5F6B64;
  --paper:#FBF6EC;--card:#fff;--line:#E6DFD1;--sand:#F3EBDD;--sh:0 1px 2px rgba(20,40,30,.06),0 4px 14px rgba(20,40,30,.06);
  --serif:Newsreader,Georgia,serif;color:var(--ink);background:var(--paper)}
.sg a{color:var(--forest2);text-underline-offset:3px}
.sg a:focus-visible{outline:3px solid var(--coral);outline-offset:2px}
.sg-in{max-width:1120px;margin:0 auto;padding:0 20px}
/* hero */
.sg-hero{position:relative;overflow:hidden;color:#fff;background:linear-gradient(115deg,var(--deep) 0%,var(--forest) 62%,#24593f 100%);isolation:isolate}
.sg-hero svg.sg-sea{position:absolute;right:-40px;bottom:0;width:min(760px,90%);height:auto;opacity:.22;z-index:-1}
.sg-crumb{font-size:13px;color:#BFD0C6;padding-top:18px}
.sg-crumb a{color:#E3ECE6;text-decoration:none}
.sg-hgrid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:36px;padding:26px 0 46px;align-items:end}
.sg-kick{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#F4B8A6}
.sg-h1{font-family:var(--serif);font-weight:600;font-size:clamp(40px,7vw,64px);line-height:1;margin:12px 0 4px;letter-spacing:-.015em;color:#fff}
.sg-h1 small{display:block;font-size:.5em;font-weight:500;color:#E3ECE6;margin-top:8px;letter-spacing:0}
.sg-lead{font-size:17.5px;color:#E3ECE6;max-width:600px;margin:16px 0 18px;line-height:1.55}
.sg-facts{display:flex;flex-wrap:wrap;gap:8px 20px;font-size:14.5px;margin:0 0 22px;padding:0;list-style:none}
.sg-facts li{display:flex;align-items:center;gap:7px}
.sg-facts svg{width:18px;height:18px;color:var(--gold);flex:none}
.sg-btns{display:flex;flex-wrap:wrap;gap:10px}
.sg-btn{display:inline-flex;align-items:center;gap:8px;text-decoration:none!important;font-weight:600;font-size:14.5px;border-radius:7px;padding:12px 17px;line-height:1.2}
.sg-btn svg{width:17px;height:17px}
.sg-b1{background:var(--coral);color:#fff!important}.sg-b1:hover{background:#d95f41}
.sg-b2{background:#fff;color:var(--forest)!important}.sg-b2:hover{background:#f0ece2}
.sg-b3{border:1px solid rgba(255,255,255,.55);color:#fff!important}.sg-b3:hover{background:rgba(255,255,255,.1)}
.sg-side{display:flex;flex-direction:column;gap:14px}
.sg-cd{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.2);border-radius:10px;padding:16px 18px}
.sg-cd b{display:block;font-family:var(--serif);font-size:46px;line-height:1;color:var(--gold);font-weight:600}
.sg-cd span{font-size:13px;letter-spacing:.06em;text-transform:uppercase;color:#C9D6CE}
.sg-venue{background:var(--paper);color:var(--ink);border-radius:10px;padding:18px 20px;box-shadow:0 6px 24px rgba(0,0,0,.18)}
.sg-venue h2{margin:0 0 4px;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#9C5822;font-weight:700}
.sg-venue .v{font-family:var(--serif);font-size:22px;font-weight:600;color:var(--forest);line-height:1.2}
.sg-venue p{margin:4px 0 10px;font-size:14px;color:var(--mu)}
.sg-venue a{font-weight:600;font-size:14px}
/* on this page: wraps, never scrolls sideways */
.sg-toc{background:#fff;border-bottom:1px solid var(--line)}
.sg-toc ul{display:flex;flex-wrap:wrap;gap:4px 6px;list-style:none;margin:0 auto;padding:10px 20px;max-width:1120px}
.sg-toc li a{display:block;text-decoration:none;font-size:13.5px;font-weight:600;color:var(--mu);padding:6px 10px;border-radius:6px}
.sg-toc li a:hover{background:var(--sand);color:var(--forest)}
.sg-toc .t{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#9C5822;font-weight:700;padding:6px 6px 6px 0;align-self:center}
/* sections */
.sg-sec{padding:44px 0 4px;scroll-margin-top:80px}
.sg-ey{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--coral);margin:0}
.sg-h2{font-family:var(--serif);font-weight:600;font-size:clamp(26px,4vw,34px);color:var(--forest);margin:4px 0 10px;line-height:1.12;letter-spacing:-.01em}
.sg-sub{color:var(--mu);max-width:680px;margin:0 0 20px}
.sg-p{max-width:760px;margin:0 0 12px;line-height:1.65}
.sg-g4,.sg-g3,.sg-g2{display:grid;gap:16px}
.sg-g4{grid-template-columns:repeat(4,minmax(0,1fr))}.sg-g3{grid-template-columns:repeat(3,minmax(0,1fr))}.sg-g2{grid-template-columns:repeat(2,minmax(0,1fr))}
.sg-card{background:var(--card);border:1px solid var(--line);border-radius:8px;box-shadow:var(--sh);padding:18px 18px 16px;display:flex;flex-direction:column}
.sg-card h3{font-size:17px;margin:0 0 6px;color:var(--forest);font-weight:700;line-height:1.3}
.sg-card p{margin:0 0 12px;font-size:14.5px;color:#3f4a44;line-height:1.55}
.sg-card .lk{margin-top:auto;font-weight:600;font-size:14px;display:inline-flex;align-items:center;gap:5px}
.sg-card .lk svg{width:14px;height:14px}
.sg-figs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:22px 0 6px}
.sg-fig{background:var(--forest);color:#E2ECE6;border-radius:8px;padding:16px 16px 14px}
.sg-fig b{display:block;font-family:var(--serif);font-size:34px;line-height:1;color:var(--gold);font-weight:600}
.sg-fig span{font-size:13.5px}
.sg-note{font-size:12.5px;color:var(--mu);margin:6px 0 0}
.sg-progs{list-style:none;margin:0;padding:0;display:grid;gap:12px;grid-template-columns:repeat(2,minmax(0,1fr))}
.sg-progs li{background:#fff;border:1px solid var(--line);border-left:4px solid var(--coral);border-radius:8px;padding:14px 16px}
.sg-progs b{display:block;color:var(--forest);font-size:16px;margin-bottom:4px}
.sg-progs p{margin:0 0 6px;font-size:14.5px;color:#3f4a44}
.sg-progs a{font-size:13.5px;font-weight:600}
.sg-pass{margin:20px 0 0;border-collapse:collapse;width:100%;max-width:640px;font-size:14.5px}
.sg-pass caption{text-align:left;font-weight:700;color:var(--forest);padding-bottom:8px}
.sg-pass th,.sg-pass td{text-align:left;padding:9px 10px;border-top:1px solid var(--line)}
.sg-pass th{font-weight:600}
.sg-part{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:22px;align-items:start}
.sg-banner{display:block;border-radius:8px;overflow:hidden;box-shadow:var(--sh);border:1px solid var(--line)}
.sg-banner img{display:block;width:100%;height:auto}
.sg-disc{background:#FFF4EC;border:1px solid #F4C9B6;border-radius:8px;padding:16px 18px;margin-top:16px}
.sg-disc h3{margin:0 0 6px;font-size:16.5px;color:#9a3f26;display:flex;gap:8px;align-items:center}
.sg-disc h3 svg{width:18px;height:18px}
.sg-disc p{margin:0;font-size:14.5px}
.sg-code{display:inline-block;margin-top:10px;font:700 18px/1 ui-monospace,Menlo,monospace;background:#fff;border:1px dashed #d9886d;border-radius:6px;padding:8px 12px;letter-spacing:.06em}
.sg-stack{display:grid;gap:14px}
.sg-tile{min-height:150px}
.sg-tile .ey2{font-size:13px;font-weight:600;color:var(--mu);display:flex;gap:7px;align-items:center}
.sg-tile .ey2 svg{width:17px;height:17px;color:var(--coral)}
.sg-tile .big{font-family:var(--serif);font-weight:600;font-size:40px;line-height:1;margin:12px 0 6px;color:var(--forest)}
.sg-tile .s2{font-size:13.5px;color:var(--mu)}
.sg-tile.dk{background:var(--forest);border-color:var(--forest)}
.sg-tile.dk .big{color:var(--gold)}.sg-tile.dk .ey2,.sg-tile.dk .s2{color:#BFD0C6}.sg-tile.dk .ey2 svg{color:var(--gold)}
.sg-tile.dk .lk{color:#fff}
.sg-tip{background:var(--sand);border-radius:8px;padding:14px 16px;margin:14px 0 0;max-width:760px;font-size:14.5px}
.sg-hotels{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.sg-hotel{background:#fff;border:1px solid var(--line);border-radius:8px;padding:14px 15px;display:flex;flex-direction:column;gap:4px}
.sg-hotel b{color:var(--forest);font-size:15.5px}
.sg-hotel span{font-size:13.5px;color:var(--mu)}
.sg-hotel .row{margin-top:8px;display:flex;gap:14px;font-size:13.5px;font-weight:600}
.sg-more{display:inline-flex;align-items:center;gap:6px;margin-top:16px;font-weight:600}
.sg-more svg{width:15px;height:15px}
.sg-dur{font-size:12px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;color:#9C5822;margin-bottom:4px}
.sg-par{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.sg-par a{color:inherit;text-decoration:none;border-bottom:1px solid var(--line)}
.sg-par a:hover{border-bottom-color:currentColor}
.sg-par div{background:#fff;border:1px solid var(--line);border-radius:8px;padding:14px 16px}
.sg-par h3{margin:0 0 6px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#9C5822}
.sg-par p{margin:0;font-weight:600;color:var(--forest);line-height:1.5}
.sg-links{display:flex;flex-wrap:wrap;gap:10px 22px;margin:0;padding:0;list-style:none}
.sg-links a{font-weight:600;display:inline-flex;align-items:center;gap:5px}
.sg-links svg{width:14px;height:14px}
.sg-gtk{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:0}
.sg-gtk div{background:#fff;border:1px solid var(--line);border-radius:8px;padding:12px 14px}
.sg-gtk dt{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mu);font-weight:700}
.sg-gtk dd{margin:4px 0 0;font-weight:600;color:var(--forest)}
.sg-faq details{background:#fff;border:1px solid var(--line);border-radius:8px;margin:0 0 10px;padding:0 16px}
.sg-faq summary{cursor:pointer;font-weight:700;color:var(--forest);padding:14px 0;list-style-position:outside}
.sg-faq details p{margin:0 0 14px;line-height:1.6}
.sg-guide{display:grid;grid-template-columns:200px minmax(0,1fr);gap:22px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:10px;padding:18px;margin:44px 0 0}
.sg-guide-img{display:block}
.sg-guide img{width:100%;height:auto;border-radius:6px;display:block}
.sg-guide h2{font-family:var(--serif);color:var(--forest);font-size:24px;margin:0 0 8px}
.sg-guide p{margin:0 0 10px}
.sg-src{font-size:13px;color:var(--mu);padding:22px 0 50px;max-width:900px}
@media (max-width:900px){
  .sg-hgrid,.sg-part{grid-template-columns:minmax(0,1fr)}
  .sg-g4,.sg-figs,.sg-hotels,.sg-gtk{grid-template-columns:repeat(2,minmax(0,1fr))}
  .sg-g3,.sg-par{grid-template-columns:minmax(0,1fr)}
  .sg-progs{grid-template-columns:minmax(0,1fr)}
}
@media (max-width:560px){
  .sg-g2,.sg-g4,.sg-hotels,.sg-guide{grid-template-columns:minmax(0,1fr)}
  .sg-guide img{max-width:220px}
  .sg-figs,.sg-gtk{grid-template-columns:repeat(2,minmax(0,1fr))}
  .sg-fig b{font-size:28px}
  .sg-btn{flex:1 1 auto;justify-content:center}
}
"""

# Fills the "Right now" tiles from /data/home_live.json (the homepage's own feed). Only numbers are written;
# every word on the tiles is static data-l10n text. A failed or stale feed leaves the links in place.
PAGE_JS = r"""(function(){
var box=document.getElementById('sg-now');if(!box||!window.fetch)return;
function set(k,v){var e=box.querySelector('[data-v="'+k+'"]');if(e&&v!=null&&v!=='')e.textContent=v;}
function fresh(it){if(!it||!it.ok||!it.as_of)return false;var t=Date.parse(it.as_of);return !isNaN(t)&&(Date.now()-t)<(it.stale_after_h||24)*3600e3;}
fetch('/data/home_live.json',{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){
 var i=(d&&d.items)||{};
 var r=i.rates;if(fresh(r)&&r.usd){set('usd',Number(r.usd[0]).toFixed(2));}
 var w=i.weather;if(fresh(w)&&w.temp!=null){set('temp',Math.round(w.temp)+'\u00b0');if(w.tmax!=null&&w.tmin!=null)set('hilo',Math.round(w.tmax)+'\u00b0 / '+Math.round(w.tmin)+'\u00b0');}
 var f=i.flights;if(fresh(f)&&f.arrivals){var nx=null;for(var k=0;k<f.arrivals.length;k++){var a=f.arrivals[k];if(!/landed|cancel|divert/i.test(a.status||'')){nx=a;break;}}
  if(nx){set('fn',nx.flight);set('fa',nx.airport);var m=/(\d{1,2}:\d{2})/.exec(nx.time||'');set('ft',m?m[1]:'');var s=box.querySelector('[data-fl]');if(s)s.hidden=false;}}
}).catch(function(){});
})();"""


def _sea_svg():
    """Quiet line drawing behind the hero: horizon, swell and an offshore production vessel."""
    return ('<svg class="sg-sea" viewBox="0 0 760 300" aria-hidden="true" focusable="false" fill="none" stroke="#F2C14E" stroke-width="2">'
            '<path d="M0 230c60-10 120 10 190 0s130-12 190 0 130 12 190 0 130-10 190 0"/>'
            '<path d="M0 262c70-8 130 8 200 0s140-10 200 0 140 10 200 0 110-8 160 0" opacity=".7"/>'
            '<path d="M330 214h300l-22 18H352z"/><path d="M380 214v-40h50v40M430 190h70v24M520 214v-64h14v64M527 150l40-60"/>'
            '<path d="M567 90v124M540 120h54M550 150h34M560 180h14" opacity=".8"/><path d="M567 70c6 6 6 14 0 20-6-6-6-14 0-20z"/>'
            '<circle cx="150" cy="96" r="34" opacity=".6"/></svg>')


def _countdown(today):
    start = _dt.date.fromisoformat(C.EVENT["start"])
    end = _dt.date.fromisoformat(C.EVENT["end"])
    if today < start:
        n = (start - today).days
        return (f'<div class="sg-cd" role="timer"><b translate="no">{n}</b>'
                + tx(T["day_to_go"] if n == 1 else T["days_to_go"]) + "</div>")
    if today <= end:
        return '<div class="sg-cd"><b translate="no">SEOGS</b>' + tx(T["on_now"]) + "</div>"
    return '<div class="sg-cd">' + tx(T["ended"]) + "</div>"


def _hero(site, today):
    ev = C.EVENT
    crumb = (f'<nav class="sg-crumb"{attr("aria-label", {"en": "Breadcrumb", "nl": "Kruimelpad", "es": "Ruta de navegación", "zh": "导航路径", "fr": "Fil d’Ariane", "pt": "Trilha de navegação"})}>'
             f'<a href="./">{tx(T["home"])}</a> › <a href="events.html">{tx(T["crumb_events"])}</a> › {tx(T["crumb_self"])}</nav>')
    facts = ('<ul class="sg-facts">'
             f'<li>{IC["cal"]}{tx(T["dates"])}</li>'
             f'<li>{IC["pin"]}<span translate="no">{esc(ev["venue"])}, {esc(ev["city"])}</span></li>'
             f'<li>{IC["flame"]}{tx(T["hosted"])}</li></ul>')
    btns = ('<div class="sg-btns">'
            f'<a class="sg-btn sg-b1" href="{esc(se("reg"))}" target="_blank" rel="noopener">{tx(T["b_reg"])}{IC["arrow"]}</a>'
            f'<a class="sg-btn sg-b2" href="{esc(se("expo"))}" target="_blank" rel="noopener">{tx(T["b_expo"])}</a>'
            f'<a class="sg-btn sg-b3" href="{esc(_gcal(site))}" target="_blank" rel="noopener">{IC["cal"]}{tx(T["b_cal"])}</a>'
            "</div>")
    venue = ('<div class="sg-venue">'
             f'<h2>{tx(T["venue_h"])}</h2><div class="v" translate="no">{esc(ev["venue"])}</div>'
             f'<p translate="no">{esc(ev["street"])}, {esc(ev["city"])}</p>'
             f'<a href="{esc(C.MAP)}" target="_blank" rel="noopener">{tx(T["b_dir"])}</a> · '
             + ext("home", tx(T["official"])) + "</div>")
    return ('<header class="sg-hero">' + _sea_svg() + '<div class="sg-in">' + crumb
            + '<div class="sg-hgrid"><div>'
            + f'<p class="sg-kick">{tx(T["kicker"])}</p>'
            + f'<h1 class="sg-h1"><span translate="no">SEOGS 2027</span><small>{tx(T["h1_sub"])}</small></h1>'
            + gp(T["lead"], "p", "sg-lead") + facts + btns + "</div>"
            + '<div class="sg-side">' + _countdown(today) + venue + "</div>"
            + "</div></div></header>")


def _toc():
    lis = "".join(f'<li><a href="#{a}">{tx(d)}</a></li>' for a, d in T["toc_items"])
    return f'<nav class="sg-toc"{attr("aria-label", T["toc"])}><ul><li class="t">{tx(T["toc"])}</li>{lis}</ul></nav>'


def _head2(ey, h, sub=None):
    out = f'<p class="sg-ey">{tx(T[ey])}</p><h2 class="sg-h2">{tx(T[h])}</h2>'
    if sub:
        out += gp(T[sub], "p", "sg-sub")
    return out


def _about():
    sep = {"en": ",", "zh": ",", "nl": ".", "es": ".", "pt": ".", "fr": "\u202f"}
    figs = "".join(f'<div class="sg-fig">{tx({lg: f"{n:,}".replace(",", sep[lg]) + "+" for lg in LANGS}, "b")}'
                   f'{tx(T["fig_" + k])}</div>' for n, k in C.FIGS)
    return ('<section class="sg-sec" id="about">' + _head2("about_ey", "about_h")
            + gp(T["about_p1"], "p", "sg-p") + gp(T["about_p2"], "p", "sg-p")
            + f'<div class="sg-figs">{figs}</div>'
            + f'<p class="sg-note">{tx(T["fig_note"])} · ' + ext("home", tx(T["official"])) + "</p></section>")


def _programme():
    items = ""
    for name, key, d in T["progs"]:
        items += (f'<li><b translate="no">{esc(name)}</b>' + gp(d)
                  + ext(key, tx(T["prog_link"])) + "</li>")
    rows = ""
    for n, d in T["passes"]:
        name = tx(n) if isinstance(n, dict) else '<span translate="no">' + esc(n) + "</span>"
        rows += f'<tr><th scope="row">{name}</th><td>{tx(d)}</td></tr>'
    return ('<section class="sg-sec" id="programme">' + _head2("prog_ey", "prog_h", "prog_p")
            + f'<ul class="sg-progs">{items}</ul>'
            + f'<table class="sg-pass"><caption>{tx(T["passes_h"])}</caption><tbody>{rows}</tbody></table>'
            + '<p class="sg-note">' + ext("prog", tx(T["prog_more"])) + " · " + ext("cfs", tx(T["cfs"])) + "</p>"
            + "</section>")


def _part(site):
    code = (f'<div><span class="sg-note">{tx(T["disc_code"])}</span><br><span class="sg-code" translate="no">{esc(C.DISCOUNT_CODE)}</span></div>'
            if C.DISCOUNT_CODE else "")
    disc = (f'<div class="sg-disc"><h3>{IC["tag"]}{tx(T["disc_h"])}</h3>' + gp(T["disc_p"]) + code + "</div>")
    banner = (f'<a class="sg-banner" href="{esc(se("reg"))}" target="_blank" rel="noopener">'
              f'<img src="{IMG}seogs-2027-banner.webp" srcset="{IMG}seogs-2027-banner-600.webp 600w, {IMG}seogs-2027-banner.webp 1200w" '
              f'sizes="(max-width:900px) 100vw, 560px" width="1200" height="600" loading="lazy" decoding="async"'
              + attr("alt", T["banner_alt"]) + "></a>")
    cards = ('<div class="sg-stack">'
             f'<div class="sg-card"><h3>{tx(T["del_h"])}</h3>' + gp(T["del_p"])
             + ext("reg", tx(T["b_reg"]) + IC["arrow"], "lk") + "</div>"
             f'<div class="sg-card"><h3>{tx(T["exp_h"])}</h3>' + gp(T["exp_p"])
             + '<span class="lk">' + ext("expo", tx(T["b_expo"])) + " · " + ext("exhibitors", tx(T["exp_l2"])) + "</span></div>"
             f'<div class="sg-card"><h3>{tx(T["spo_h"])}</h3>' + gp(T["spo_p"])
             + '<span class="lk">' + ext("spons", tx(T["spo_l"])) + " · " + ext("sponsors", tx(T["spo_l2"])) + "</span></div>"
             "</div>")
    return ('<section class="sg-sec" id="take-part">' + _head2("part_ey", "part_h")
            + '<div class="sg-part"><div>' + banner + disc + "</div>" + cards + "</div></section>")


def _now():
    t1 = (f'<div class="sg-card sg-tile dk"><div class="ey2">{IC["cash"]}{tx(T["t_usd"])}</div>'
          f'<div class="big"><strong data-v="usd" translate="no">…</strong></div><div class="s2">{tx(T["t_usd_s"])}</div>'
          f'<a class="lk" href="currency.html">{tx(T["l_rates"])}</a></div>')
    t2 = (f'<div class="sg-card sg-tile"><div class="ey2">{IC["sun"]}{tx(T["t_wx"])}</div>'
          f'<div class="big"><strong data-v="temp" translate="no">…</strong></div>'
          f'<div class="s2">{tx(T["t_wx_s"])}: <span data-v="hilo" translate="no">…</span></div>'
          f'<a class="lk" href="conditions.html">{tx(T["l_wx"])}</a></div>')
    t3 = (f'<div class="sg-card sg-tile"><div class="ey2">{IC["plane"]}{tx(T["t_fl"])}</div>'
          f'<div class="big"><strong data-v="fn" translate="no">…</strong></div>'
          f'<div class="s2" data-fl hidden>{tx(T["from"])} <span data-v="fa" translate="no"></span> · <span data-v="ft" translate="no"></span></div>'
          f'<div class="s2">{tx(T["t_fl_s"])}</div>'
          f'<a class="lk" href="flights.html">{tx(T["l_fl"])}</a></div>')
    return ('<section class="sg-sec" id="now">' + _head2("now_ey", "now_h", "now_p")
            + f'<div class="sg-g3" id="sg-now">{t1}{t2}{t3}</div></section>')


def _cards(lst, href_first=True):
    out = ""
    for it in lst:
        if len(it) == 4 and isinstance(it[0], str):            # trav: (href, title, text, link)
            href, h, p, lk = it
        else:                                                   # mon/aro: (title, text, href, link)
            h, p, href, lk = it
        link = f'<a class="lk" href="{href}">{tx(lk)}{IC["arrow"]}</a>' if href else ""
        out += f'<div class="sg-card"><h3>{tx(h)}</h3>' + gp(p) + link + "</div>"
    return out


def _travel():
    return ('<section class="sg-sec" id="travel">' + _head2("trav_ey", "trav_h", "trav_p")
            + f'<div class="sg-g4">{_cards(T["trav_cards"])}</div></section>')


def _arrive():
    return ('<section class="sg-sec" id="arrive">' + _head2("arr_ey", "arr_h")
            + gp(T["arr_p"], "p", "sg-p")
            + f'<a class="sg-more" href="flights.html">{tx(T["l_fl"])}{IC["arrow"]}</a>'
            + gp(T["arr_tip"], "p", "sg-tip") + "</section>")


def _money():
    return ('<section class="sg-sec" id="money">' + _head2("mon_ey", "mon_h")
            + f'<div class="sg-g3">{_cards(T["mon_cards"])}</div></section>')


def _hotels():
    cards = ""
    for slug, name, addr in C.HOTELS:
        cards += (f'<div class="sg-hotel"><b translate="no">{esc(name)}</b><span translate="no">{esc(addr)}</span>'
                  f'<div class="row"><a href="listing/{slug}/">{tx(T["details"])}</a>'
                  f'<a href="{esc(_gm(name + ", " + addr + ", Paramaribo"))}" target="_blank" rel="noopener">{tx(T["directions"])}</a></div></div>')
    return ('<section class="sg-sec" id="hotels">' + _head2("hot_ey", "hot_h", "hot_p")
            + f'<div class="sg-hotels">{cards}</div>'
            + f'<a class="sg-more" href="hotels.html">{tx(T["hot_all"])}{IC["arrow"]}</a></section>')


def _around():
    return ('<section class="sg-sec" id="around">' + _head2("aro_ey", "aro_h")
            + f'<div class="sg-g3">{_cards(T["aro_cards"])}</div>'
            + f'<h3 class="sg-h2" style="font-size:22px;margin-top:28px">{tx(T["june_h"])}</h3>'
            + gp(T["june_p"], "p", "sg-p")
            + f'<a class="sg-more" href="conditions.html">{tx(T["l_wx"])}{IC["arrow"]}</a></section>')


def _after():
    cards = ""
    for href, dur, h, p in T["aft_cards"]:
        cards += (f'<a class="sg-card" href="{href}" style="text-decoration:none;color:inherit">'
                  f'<div class="sg-dur">{tx(dur)}</div><h3>{tx(h)}</h3>' + gp(p) + "</a>")
    return ('<section class="sg-sec" id="after">' + _head2("aft_ey", "aft_h", "aft_p")
            + f'<div class="sg-g4">{cards}</div>'
            + f'<a class="sg-more" href="activities.html">{tx(T["aft_all"])}{IC["arrow"]}</a></section>')


def _news_partners():
    links = ('<ul class="sg-links">'
             f'<li>{ext("news", tx(T["n_industry"]) + IC["ext"])}</li>'
             f'<li>{ext("highlights", tx(T["n_high"]) + IC["ext"])}</li>'
             f'<li><a href="news.html#economy">{tx(T["n_ours"])}{IC["arrow"]}</a></li></ul>')
    P = C.PARTNERS
    par = ('<div class="sg-par">'
           f'<div><h3>{tx(T["par_host"])}</h3><p translate="no">{esc(P["host"])}</p></div>'
           f'<div><h3>{tx(T["par_strat"])}</h3><p translate="no">{esc(P["strategic"])}</p></div>'
           f'<div><h3>{tx(T["par_prin"])}</h3><p translate="no">{esc(", ".join(P["principal"]))}</p></div>'
           f'<div><h3>{tx(T["par_sup"])}</h3><p translate="no">{ext("our_partner", "Explore Suriname")}</p></div></div>')
    return ('<section class="sg-sec" id="news">' + f'<h2 class="sg-h2">{tx(T["news_h"])}</h2>' + gp(T["news_p"], "p", "sg-sub")
            + links + "</section>"
            + '<section class="sg-sec" id="partners">' + f'<h2 class="sg-h2">{tx(T["par_h"])}</h2>' + par
            + '<p class="sg-note">' + ext("sponsors", tx(T["par_all"])) + "</p></section>")


def _gtk():
    items = "".join(f'<div><dt>{tx(k)}</dt><dd>{tx(v)}</dd></div>' for k, v in T["gtk"])
    return f'<section class="sg-sec" id="good-to-know"><h2 class="sg-h2">{tx(T["gtk_h"])}</h2><dl class="sg-gtk">{items}</dl></section>'


def _faq():
    per = {}
    for lg in LANGS:
        f = _f(lg)
        per[lg] = "".join(f"<details><summary>{esc(f(q))}</summary><p>{esc(f(a))}</p></details>" for q, a in C.FAQ[lg])
    return f'<section class="sg-sec sg-faq" id="faq"><h2 class="sg-h2">{tx(T["faq_h"])}</h2>' + grp(per) + "</section>"


def _guide_note():
    img = (f'<img src="{IMG}seogs-2027-supporting-partner-480.webp" width="480" height="600" loading="lazy" decoding="async"'
           + attr("alt", T["partner_alt"]) + ">")
    return ('<div class="sg-guide">' + ext("our_partner", img, "sg-guide-img") + "<div>"
            + f'<h2>{tx(T["about_guide_h"])}</h2>' + gp(T["about_guide_p"])
            + '<ul class="sg-links">'
            + f'<li>{ext("home", "suriname-energy.com" )}</li>'
            + f'<li>{ext("reg", tx(T["b_reg"]))}</li>'
            + f'<li>{ext("contact", tx(T["contact_seogs"]))}</li></ul>'
            + "</div></div>")


def _sources():
    links = ", ".join(f'<a href="{esc(u)}" target="_blank" rel="noopener" translate="no">{esc(n)}</a>' for n, u in C.SOURCES)
    per = {lg: (f'<b>{esc(_f(lg)(T["src"][lg]))}</b> {links}. '
                + esc(_f(lg)(T["checked"][lg].format(d=C.CHECKED[lg]))) + " " + _f(lg)(T["wrong"][lg]))
           for lg in LANGS}
    return grp(per, "div", "sg-src")


def _ld(site, url):
    ev = C.EVENT
    title, desc = _fr(T["title"]), _fr(T["desc"])
    img = f"{site}{IMG}seogs-2027-og.jpg"
    per = {}
    for lg in LANGS:
        f = _f(lg)
        crumbs = [(T["home"][lg], site + "/"), (T["crumb_events"][lg], site + "/events"), (f(T["crumb_self"][lg]), url)]
        graph = [
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title[lg], "description": desc[lg],
             "inLanguage": IN_LANG[lg], "isPartOf": {"@type": "WebSite", "name": "Explore Suriname", "url": site + "/"},
             "primaryImageOfPage": img, "breadcrumb": {"@id": url + "#breadcrumb"}, "about": {"@id": url + "#event"},
             "datePublished": "2026-12-20", "dateModified": C.CHECKED["iso"]},
            {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]},
            {"@type": "Event", "@id": url + "#event",
             "name": "SEOGS 2027: Suriname Energy, Oil & Gas Summit & Exhibition", "url": C.URL["home"],
             "description": desc[lg], "startDate": ev["start"], "endDate": ev["end"], "inLanguage": IN_LANG[lg],
             "eventStatus": "https://schema.org/EventScheduled",
             "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode", "image": [img],
             "location": {"@type": "Place", "name": ev["venue"],
                          "address": {"@type": "PostalAddress", "streetAddress": ev["street"],
                                      "addressLocality": ev["city"], "addressCountry": "SR"}},
             "organizer": {"@type": "Organization", "name": "Global Event Partners", "url": "https://www.gep-events.com/"},
             "sponsor": {"@type": "Organization", "name": "Staatsolie", "url": "https://www.staatsolie.com/"}},
            {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
                {"@type": "Question", "name": f(q), "acceptedAnswer": {"@type": "Answer", "text": f(a)}}
                for q, a in C.FAQ[lg]]},
        ]
        per[lg] = ('<script type="application/ld+json">'
                   + _json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False,
                                 separators=(",", ":")).replace("</", "<\\/") + "</script>")
    return grp(per)


def _head(ctx, url):
    site = ctx["SITE_URL"]
    title, desc = _fr(T["title"]), _fr(T["desc"])
    og = f"{site}{IMG}seogs-2027-og.jpg"
    head = ctx["PAGE_HEAD"]
    if DRAFT:   # review draft: one robots tag, noindex (PAGE_HEAD carries max-image-preview:large)
        head = head.replace('<meta name="robots" content="max-image-preview:large">',
                            '<meta name="robots" content="noindex,follow">', 1)
        if 'content="noindex,follow"' not in head:
            head += '\n  <meta name="robots" content="noindex,follow">'
    return (head
            + f'\n  <title translate="no" data-l10n="{_lj(title)}">{esc(title["en"])}</title>'
            + f'\n  <meta name="description" content="{esc(desc["en"])}" data-l10n-content="{_lj(desc)}">'
            + f'\n  <link rel="canonical" href="{url}">'
            + '\n  <meta property="og:type" content="website">'
            + '\n  <meta property="og:site_name" content="Explore Suriname">'
            + f'\n  <meta property="og:url" content="{url}">'
            + f'\n  <meta property="og:title" content="{esc(title["en"])}" data-l10n-content="{_lj(title)}">'
            + f'\n  <meta property="og:description" content="{esc(desc["en"])}" data-l10n-content="{_lj(desc)}">'
            + f'\n  <meta property="og:image" content="{og}">'
            + '\n  <meta property="og:image:width" content="1200">\n  <meta property="og:image:height" content="630">'
            + f'\n  <meta property="og:image:alt" content="{esc(T["og_alt"]["en"])}" data-l10n-content="{_lj(_fr(T["og_alt"]))}">'
            + '\n  <meta name="twitter:card" content="summary_large_image">'
            + f'\n  <meta name="twitter:title" content="{esc(title["en"])}" data-l10n-content="{_lj(title)}">'
            + f'\n  <meta name="twitter:description" content="{esc(desc["en"])}" data-l10n-content="{_lj(desc)}">'
            + f'\n  <meta name="twitter:image" content="{og}">'
            + "\n  <style>" + PAGE_CSS + "</style>"
            + "\n</head>")


def build_seogs_pages(ctx):
    site = ctx["SITE_URL"]
    url = f"{site}/{PATH}"
    today = ctx.get("today") or _dt.date.today()
    body = ('<div class="sg">' + _hero(site, today) + _toc()
            + '<main class="sg-in">' + _about() + _programme() + _part(site) + _now() + _travel() + _arrive()
            + _money() + _hotels() + _around() + _after() + _news_partners() + _gtk() + _faq() + _guide_note()
            + _sources() + _ld(site, url) + "</main></div>"
            + "<script>" + PAGE_JS + "</script>")
    page = (_head(ctx, url) + '\n<body class="bg-gray-50 overflow-x-hidden">\n' + ctx["nav_html"](NAV_KEY)
            + body + "\n" + ctx["footer_html"]() + "\n</body>\n</html>")
    return {FILE: page}


def seogs_index():
    """For generate.py search index / llms.txt: (file, English title, keywords, one line)."""
    return (FILE, "SEOGS 2027 Delegate Guide: Travel, Venue & Registration", C.KW,
            "SEOGS 2027, 22 to 25 June 2027 at Roeli's Event Venue in Paramaribo: programme, delegate registration, "
            "entry rules, flights, money, hotels and getting around.")
