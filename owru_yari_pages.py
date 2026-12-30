"""Owru Yari 2026 page (/owru-yari), added 4 Dec 2026. SEO play for "owru yari", "owru yari fest", "pagara estafette".

One page about Owru Yari Fest (31 December, Paramaribo city centre): hero with countdown and a pagara string that
fires once on load, festival map (the organisers' 2026 map with clickable areas), programme, pagara estafette,
getting there, rules, what to bring, what Owru Yari is, other Owru Yari events from the
events feed, vendors, plan links, organiser contact and FAQ. Content, facts and sources live in
owru_yari_content.py (6 languages, hand-written). Facts from owruyarifest.com (organisers' OK, Dec 2026); only
their festival map is reused (images/owru-yari/). AB, 5 Dec 2026: no photos, aftermovies or sponsor logos of theirs:
the hero photo is the Wikimedia Commons Owru Yari photo already used by events.json (Ada Korbee, CC BY 3.0).

The events.json entry "owru-yari" points here: generate.py turns /event-owru-yari into a forward stub and every
"Event page" link goes to /owru-yari (_EVENT_OWN_PAGES). If this module fails, generate.py restores the normal
event page and makes owru-yari.html a forward stub to it.

All words via data-l10n / data-l10n-group (build_i18n.apply_l10n); nothing in translations.json. Street and
festival names are translate="no". No Tailwind classes (own CSS, oy-*). Display face: Big Shoulders Display (OFL),
self-hosted at /fonts/bigshoulders-latin-var.woff2, loaded on this page only.
ctx: PAGE_HEAD, nav_html, footer_html, SITE_URL, today (date, SR), events (optional list of
{"name", "label", "href", "venue"} for 24 Dec to 2 Jan, from build_events_page).
"""
import datetime as _dt
import html as _html
import json as _json
import urllib.parse as _up

import owru_yari_content as C

LANGS = ("en", "nl", "es", "zh", "fr", "pt")
IN_LANG = {"en": "en", "nl": "nl", "es": "es", "zh": "zh-Hans", "fr": "fr", "pt": "pt-BR"}
FILE = "owru-yari.html"
AFTER = False   # set by build_owru_yari_pages() once the edition is past
NAV_KEY = "events"
IMG = "/images/owru-yari/"
HERO = "/images/event-photo-owru-yari"   # Wikimedia Commons, Ada Korbee, CC BY 3.0 (also used by events.json)
HERO_SRC = "https://commons.wikimedia.org/wiki/File:Owru_yari_in_Paramaribo,_foto_Ada_Korbee,_02.png"
T = C.T


def esc(s):
    return _html.escape(str(s), quote=True)


def _nb(s):
    """French: no-break space before : ; ? ! (only after a normal space, so URLs are untouched)."""
    for ch in ":;?!":
        s = s.replace(" " + ch, " " + ch)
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


def _fmt(d, **kw):
    return {lg: v.format(**kw) for lg, v in d.items()}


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


def gp(key, tag="p", cls="", **kw):
    """One translated HTML string (may hold links) as a group, wrapped in <tag>."""
    d = T[key]
    c = f' class="{cls}"' if cls else ""
    per = {lg: f"<{tag}{c}>" + _f(lg)(d[lg].format(**kw) if kw else d[lg]) + f"</{tag}>" for lg in LANGS}
    return grp(per)


def attr(name, d):
    """Attribute in 6 languages: name="en" data-l10n-name="{...}"."""
    d = _fr(d)
    return f' {name}="{esc(d["en"])}" data-l10n-{name}="{_lj(d)}"'


def _area_name(a):
    n = a["name"]
    return n if isinstance(n, dict) else {lg: n for lg in LANGS}


# ── icons (line, currentColor) ─────────────────────────────────────────────
_SV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
       'stroke-linejoin="round" aria-hidden="true">')
IC = {
    "shoe": _SV + '<path d="M3 16.5V8.8c0-.6.5-1 1-.9l3.2.7c.6.1 1 .7 1.1 1.3.3 1.5 1.6 2.6 3.2 2.6h1.2l5.8 1.8c1.4.4 2.4 1.7 2.4 3.1v.4c0 .6-.4 1-1 1H4c-.6 0-1-.4-1-1z"/><path d="M3 15h18.5M10.5 12.2l1-2M13.4 12.6l.9-1.8"/></svg>',
    "bottle": _SV + '<path d="M10 2.5h4M10.5 2.5v3.2L8.6 8.4c-.4.5-.6 1.1-.6 1.8v9.8c0 .8.7 1.5 1.5 1.5h5c.8 0 1.5-.7 1.5-1.5v-9.8c0-.7-.2-1.3-.6-1.8l-1.9-2.7V2.5"/><path d="M8 12.5h8M8 17h8"/></svg>',
    "sun": _SV + '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6 6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/></svg>',
    "ear": _SV + '<path d="M7 9a5 5 0 0 1 10 0c0 3-2.5 3.8-3 6a3 3 0 0 1-5.6 1.4"/><path d="M10 9.2a2 2 0 0 1 4 0c0 1-.8 1.4-1.3 2"/><path d="M19 4.5l2-1.5M20 9h2.2"/></svg>',
    "cash": _SV + '<rect x="2.5" y="6" width="19" height="12" rx="1.6"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/></svg>',
    "phone": _SV + '<rect x="6.5" y="2.5" width="11" height="19" rx="2"/><path d="M10.5 18.5h3M9.5 10.5l2-3v4l2-3"/></svg>',
    "id": _SV + '<rect x="2.5" y="5" width="19" height="14" rx="2"/><circle cx="8.3" cy="11" r="2.2"/><path d="M5 16.2c.6-1.6 1.8-2.4 3.3-2.4s2.7.8 3.3 2.4M14 9.5h4.5M14 12.5h4.5M14 15.5h3"/></svg>',
    "ok": _SV + '<path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
    "no": _SV + '<circle cx="12" cy="12" r="9"/><path d="m5.6 5.6 12.8 12.8"/></svg>',
    "pin": _SV + '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>',
    "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>',
    "mail": _SV + '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="m3 6.5 9 6.5 9-6.5"/></svg>',
    "wa": _SV + '<path d="M4 20l1.2-3.9A8.5 8.5 0 1 1 8.2 19z"/><path d="M9 8.5c0 3.5 2.9 6.5 6.5 6.5l1-1.6-2.2-1-1 .9c-1.2-.5-2.2-1.5-2.7-2.7l.9-1-1-2.2z"/></svg>',
    "web": _SV + '<circle cx="12" cy="12" r="9.2"/><path d="M2.8 12h18.4M12 2.8c2.6 2.6 3.8 5.8 3.8 9.2s-1.2 6.6-3.8 9.2M12 2.8C9.4 5.4 8.2 8.6 8.2 12s1.2 6.6 3.8 9.2"/></svg>',
    "ig": _SV + '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r=".6" fill="currentColor"/></svg>',
    "fb": _SV + '<path d="M14.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H9.2v3h2.5V21"/></svg>',
}

FONT_FACE = ("@font-face{font-family:'Big Shoulders Display';font-style:normal;font-weight:100 900;font-display:swap;"
             "src:url(/fonts/bigshoulders-latin-var.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,"
             "U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}")

# Palette: pagara red (the paper of the crackers), maroon (the organisers' festival map), ember gold (sparks / flag
# star), and the site's own paper and ink. One loud moment: the pagara string in the hero.
PAGE_CSS = FONT_FACE + r"""
.oy{--red:#C8231B;--red2:#E0341F;--maroon:#4A0E1E;--maroon2:#6B1530;--ember:#F4A52B;--ink:#233028;--soft:#5C6657;
  --pap:#FBF5E9;--line:#EBE0CB;--disp:'Big Shoulders Display','Arial Narrow',Impact,sans-serif;color:var(--ink)}
.oy a{color:var(--red);text-underline-offset:2px}
.oy a:focus-visible,.oy button:focus-visible,.oy [tabindex]:focus-visible{outline:3px solid var(--ember);outline-offset:2px}
/* hero */
.oy-hero{position:relative;overflow:hidden;background:var(--red);color:#fff;isolation:isolate}
.oy-hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%;
  mix-blend-mode:multiply;opacity:.55;filter:grayscale(1) contrast(1.15);z-index:-1}
.oy-hero::after{content:"";position:absolute;inset:0;z-index:-1;
  background:linear-gradient(180deg,rgba(200,35,27,.15) 0%,rgba(200,35,27,.55) 55%,var(--red) 100%)}
.oy-hero-in{max-width:1080px;margin:0 auto;padding:34px 18px 8px}
@media(min-width:760px){.oy-hero-in{padding:40px 24px 6px}}
.oy-hcred{position:absolute;right:10px;bottom:6px;margin:0;font-size:11px;color:rgba(255,255,255,.7);z-index:1}
.oy-hcred a{color:inherit}
.oy-crumb{font-size:13px;margin:0 0 20px;color:rgba(255,255,255,.75)}
.oy-crumb a{color:#fff;font-weight:600;text-decoration:none}
.oy-crumb a:hover{text-decoration:underline}
.oy-date{font-weight:700;font-size:15px;margin:0 0 10px;color:#fff}
.oy-h1{font-family:var(--disp);font-weight:900;font-size:clamp(64px,13.5vw,136px);line-height:.86;letter-spacing:-.01em;
  margin:0 0 18px;text-transform:uppercase}
.oy-h1 span{display:block}
.oy-lead{font-size:17px;line-height:1.6;max-width:640px;margin:0 0 22px;color:#fff}
@media(min-width:760px){.oy-lead{font-size:19px}}
.oy-partner{display:inline-block;font-size:13px;font-weight:700;background:#fff;color:var(--red);border-radius:3px;padding:4px 9px;margin:0 0 16px}
.oy-cta{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 8px}
.oy-btn{display:inline-flex;align-items:center;gap:8px;font-weight:700;font-size:15px;padding:12px 18px;border-radius:4px;
  text-decoration:none!important;background:#fff;color:var(--red)!important;border:2px solid #fff}
.oy-btn:hover{background:var(--pap)}
.oy-btn.gh{background:transparent;color:#fff!important}
.oy-btn.gh:hover{background:rgba(255,255,255,.12)}
/* pagara string */
.oy-fuse{max-width:1080px;margin:0 auto;padding:0 6px}
.oy-fuse svg{display:block;width:100%;height:auto;overflow:visible}
.oy-pk rect.b{fill:#E8361F;stroke:#7A0F12;stroke-width:1}
.oy-pk rect.g{fill:var(--ember)}
.oy-pk{transform-box:fill-box;transform-origin:50% 0}
.oy-pk.pop{animation:oyPop .42s ease-out forwards}
@keyframes oyPop{0%{transform:scale(1)}35%{transform:scale(1.5);opacity:1}100%{transform:scale(.2) translateY(30px);opacity:0}}
.oy-bit{fill:#fff;opacity:0}
.oy-bit.fly{animation:oyBit 1.1s ease-out forwards}
@keyframes oyBit{0%{opacity:1;transform:translate(0,0) rotate(0)}100%{opacity:0;transform:translate(var(--dx),var(--dy)) rotate(var(--r))}}
.oy-spark{opacity:0}
.oy-spark.on{opacity:1}
.oy-rest{fill:rgba(255,255,255,.75);opacity:0;transition:opacity .6s}
.oy-rest.on{opacity:1}
/* countdown */
.oy-cd{max-width:1080px;margin:0 auto;padding:4px 18px 34px;display:flex;flex-wrap:wrap;align-items:flex-end;gap:6px 22px}
@media(min-width:760px){.oy-cd{padding:6px 24px 46px}}
.oy-cd .u{display:flex;flex-direction:column;min-width:64px}
.oy-cd .n{font-family:var(--disp);font-weight:800;font-size:clamp(46px,9vw,84px);line-height:.9;font-variant-numeric:tabular-nums}
.oy-cd .l{font-size:13px;font-weight:600;color:rgba(255,255,255,.85)}
.oy-cd .to{font-size:15px;font-weight:700;padding-bottom:6px}
.oy-cd .msg{font-family:var(--disp);font-weight:800;font-size:clamp(28px,5vw,44px);line-height:1.05;max-width:820px}
.oy-cd [hidden]{display:none!important}
/* toc */
.oy-toc{position:sticky;top:var(--oy-top,64px);z-index:20;background:var(--pap);border-bottom:1px solid var(--line)}
.oy-toc ul{max-width:1080px;margin:0 auto;padding:0 12px;list-style:none;display:flex;gap:2px;overflow-x:auto;scrollbar-width:none}
.oy-toc ul::-webkit-scrollbar{display:none}
.oy-toc a{display:block;padding:12px 10px;font-weight:700;font-size:14px;color:var(--ink);text-decoration:none;white-space:nowrap;border-bottom:3px solid transparent}
.oy-toc a:hover,.oy-toc a.on{color:var(--red);border-bottom-color:var(--red)}
/* layout */
.oy-main{max-width:1080px;margin:0 auto;padding:8px 18px 64px}
@media(min-width:760px){.oy-main{padding:12px 24px 80px}}
.oy-sec{padding:44px 0 6px;scroll-margin-top:120px}
.oy-h2{font-family:var(--disp);font-weight:800;font-size:clamp(34px,5.4vw,52px);line-height:.98;margin:0 0 16px;color:var(--ink)}
.oy-sec p,.oy-sec li{font-size:16px;line-height:1.65}
.oy-sec p{margin:0 0 14px;max-width:72ch}
.oy-note{font-size:14px!important;color:var(--soft)}
/* glance */
.oy-glance{max-width:860px}
.oy-dl{margin:0 0 16px;border-top:3px solid var(--ink)}
.oy-dl div{display:grid;grid-template-columns:minmax(0,1fr);gap:2px;padding:12px 0;border-bottom:1px solid var(--line)}
@media(min-width:560px){.oy-dl div{grid-template-columns:150px minmax(0,1fr);gap:16px}}
.oy-dl dt{font-weight:700;font-size:14px;color:var(--soft)}
.oy-dl dd{margin:0;font-size:16.5px;font-weight:600;line-height:1.45}
.oy-cap{font-size:13px;color:var(--soft);margin-top:6px}
.oy-upd{border-left:6px solid var(--red);background:#fff;padding:16px 18px;margin:26px 0 0;border-radius:0 4px 4px 0;box-shadow:0 12px 26px -20px rgba(35,48,40,.5)}
.oy-upd h2{font-family:var(--disp);font-weight:800;font-size:30px;margin:0 0 8px;color:var(--red)}
.oy-upd ol{list-style:none;margin:0;padding:0}
.oy-upd li{padding:8px 0;border-top:1px solid var(--line);font-size:15.5px;line-height:1.55}
.oy-upd li:first-child{border-top:0}
.oy-upd time{font-weight:800;margin-right:8px;font-variant-numeric:tabular-nums}
/* map */
.oy-map{display:grid;grid-template-columns:minmax(0,1fr);gap:16px;align-items:start}
@media(min-width:900px){.oy-map{grid-template-columns:minmax(0,1.9fr) minmax(0,1fr)}}
.oy-mapfig{position:relative;margin:0;border-radius:4px;overflow:hidden;background:var(--maroon2);line-height:0}
.oy-mapfig img{width:100%;height:auto;display:block}
.oy-mapfig svg{position:absolute;inset:0;width:100%;height:100%}
.oy-zone{cursor:pointer}
.oy-zone rect{fill-opacity:.82;stroke:#fff;stroke-width:3;transition:fill-opacity .15s,stroke-width .15s}
.oy-zone text{font-family:var(--disp);font-weight:900;font-size:40px;fill:#fff;paint-order:stroke;stroke:rgba(0,0,0,.55);stroke-width:5px;pointer-events:none}
.oy-zone.food text{fill:var(--maroon);stroke:#fff}
.oy-zone:hover rect,.oy-zone[aria-pressed=true] rect{fill-opacity:1;stroke-width:8}
.oy-zone[aria-pressed=true] rect{stroke:var(--ember)}
.oy-zone:focus{outline:none}
.oy-zone:focus-visible rect{stroke:var(--ember);stroke-width:10}
.oy-areas{list-style:none;margin:0 0 12px;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.oy-areas button{display:inline-flex;align-items:center;gap:7px;font:inherit;font-size:14px;font-weight:700;background:#fff;
  border:1px solid var(--line);border-radius:4px;padding:7px 10px;cursor:pointer;color:var(--ink)}
.oy-areas button i{width:12px;height:12px;border-radius:3px;border:1px solid rgba(0,0,0,.25);flex:0 0 12px}
.oy-areas button[aria-pressed=true]{border-color:var(--red);box-shadow:inset 0 0 0 1px var(--red)}
.oy-panel{background:#fff;border:1px solid var(--line);border-top:5px solid var(--red);border-radius:4px;padding:16px 18px}
.oy-panel[hidden]{display:none}
.oy-panel .k{font-size:13px;font-weight:700;color:var(--soft);margin:0 0 2px}
.oy-panel h3{font-family:var(--disp);font-weight:800;font-size:30px;line-height:1;margin:0 0 10px}
.oy-panel p{font-size:15px!important;margin:0 0 12px}
.oy-panel ul{list-style:none;margin:0 0 12px;padding:0}
.oy-panel li{font-size:15px;padding:4px 0;border-bottom:1px solid var(--line)}
.oy-panel li b{display:inline-block;min-width:54px;font-variant-numeric:tabular-nums}
.oy-gm{display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:14.5px}
.oy-gm svg{width:18px;height:18px}
/* programme */
.oy-prog{list-style:none;margin:6px 0 0;padding:0;border-top:3px solid var(--ink)}
.oy-prog li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:12px;padding:12px 0;border-bottom:1px solid var(--line);font-size:16px}
.oy-prog li b{font-weight:700;display:flex;align-items:center;gap:9px}
.oy-prog .sw{width:14px;height:14px;border-radius:3px;flex:0 0 14px}
.oy-prog li span{color:var(--soft);font-weight:600;font-size:14.5px;text-align:right}
@media(max-width:620px){.oy-prog li{grid-template-columns:minmax(0,1fr);gap:3px}.oy-prog li>span{text-align:left;padding-left:23px}}
.oy-prog li ol{grid-column:1/-1;list-style:none;margin:2px 0 0;padding:0}
.oy-prog li ol li{border:0;padding:2px 0;display:block;font-size:15px}
/* pagara band */
.oy-band{background:var(--maroon);color:#fff;margin:48px 0 0;scroll-margin-top:120px}
.oy-band-in{max-width:1080px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr);gap:0}
@media(min-width:860px){.oy-band-in{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
.oy-band .ill{display:flex;align-items:center;justify-content:center;padding:26px 18px 0;min-height:200px}
.oy-band .ill svg{width:100%;max-width:420px;height:auto}
@media(min-width:860px){.oy-band .ill{padding:40px}}
.oy-band .t{padding:34px 18px 30px}
@media(min-width:760px){.oy-band .t{padding:52px 40px 44px}}
.oy-band .oy-h2{color:#fff}
.oy-band p{font-size:16px;line-height:1.65;margin:0 0 14px;color:rgba(255,255,255,.92)}
.oy-band p.w{font-weight:700;color:#fff;border-left:4px solid var(--ember);padding-left:12px}
/* know */
.oy-go{list-style:none;margin:0;padding:0;counter-reset:none}
.oy-go li{position:relative;padding:0 0 12px 26px;margin:0 0 12px;border-bottom:1px solid var(--line)}
.oy-go li::before{content:"";position:absolute;left:2px;top:.55em;width:12px;height:12px;background:var(--red);transform:rotate(45deg)}
.oy-rules{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin:4px 0 18px}
@media(min-width:760px){.oy-rules{grid-template-columns:minmax(0,1fr) minmax(0,1.25fr)}}
.oy-rule{background:#fff;border:1px solid var(--line);border-radius:4px;padding:16px 18px}
.oy-rule h3{font-size:16px;font-weight:800;margin:0 0 10px;display:flex;align-items:center;gap:8px}
.oy-rule h3 svg{width:22px;height:22px}
.oy-rule.ok h3{color:#1F7A3E}.oy-rule.no h3{color:var(--red)}
.oy-rule ul{list-style:none;margin:0;padding:0}
.oy-rule li{font-size:15px!important;padding:7px 0;border-top:1px solid var(--line)}
.oy-rule li:first-child{border-top:0}
.oy-sos{display:inline-block;font-weight:800;background:var(--ink);color:#fff;border-radius:3px;padding:6px 10px;font-size:15px!important}
.oy-bring{list-style:none;margin:10px 0 12px;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
@media(min-width:700px){.oy-bring{grid-template-columns:repeat(4,minmax(0,1fr))}}
.oy-bring li{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:4px;padding:10px 12px;font-size:14.5px!important;font-weight:600;line-height:1.3!important}
.oy-bring svg{width:26px;height:26px;flex:0 0 26px;color:var(--red)}
/* more events + plan */
.oy-ev{list-style:none;margin:0 0 12px;padding:0;border-top:3px solid var(--ink)}
.oy-ev li{border-bottom:1px solid var(--line)}
.oy-ev a{display:grid;grid-template-columns:minmax(0,1fr);gap:2px;padding:12px 0;text-decoration:none;color:var(--ink)}
@media(min-width:640px){.oy-ev a{grid-template-columns:220px minmax(0,1fr)}}
.oy-ev a:hover b{color:var(--red);text-decoration:underline}
.oy-ev .w{font-weight:700;font-size:14.5px;color:var(--red)}
.oy-ev b{font-size:16px}
.oy-ev small{display:block;color:var(--soft);font-size:14px}
.oy-plan{display:grid;grid-template-columns:minmax(0,1fr);gap:0;border-top:3px solid var(--ink)}
@media(min-width:640px){.oy-plan{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:28px}}
@media(min-width:960px){.oy-plan{grid-template-columns:repeat(3,minmax(0,1fr))}}
.oy-plan a{display:block;padding:13px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}
.oy-plan a b{display:block;font-size:16px}
.oy-plan a span{font-size:14px;color:var(--soft)}
.oy-plan a:hover b{color:var(--red);text-decoration:underline}
/* vendors, organiser */
.oy-ven{background:#fff;border:1px solid var(--line);border-radius:4px;padding:20px;max-width:860px}
@media(min-width:860px){.oy-ven{padding:26px}}
.oy-btn.rd{background:var(--red);border-color:var(--red);color:#fff!important}
.oy-btn.rd:hover{background:var(--red2)}
.oy-org{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 0}
.oy-org a{display:inline-flex;align-items:center;gap:7px;font-weight:700;font-size:14.5px;background:#fff;border:1px solid var(--line);border-radius:4px;padding:9px 12px;text-decoration:none}
.oy-org a:hover{border-color:var(--red)}
.oy-org svg{width:18px;height:18px}
/* faq */
.oy-faq{border-top:3px solid var(--ink)}
.oy-faq details{border-bottom:1px solid var(--line)}
.oy-faq summary{cursor:pointer;list-style:none;position:relative;padding:14px 34px 14px 0;font-weight:700;font-size:16.5px}
.oy-faq summary::-webkit-details-marker{display:none}
.oy-faq summary::after{content:"+";position:absolute;right:6px;top:8px;font-size:26px;font-weight:400;color:var(--red)}
.oy-faq details[open] summary::after{content:"\2212"}
.oy-faq details p{margin:0 0 16px}
.oy-src{font-size:13.5px;line-height:1.6;color:var(--soft);border-top:1px solid var(--line);padding-top:16px;margin-top:34px}
@media(prefers-reduced-motion:reduce){.oy-pk.pop,.oy-bit.fly{animation:none}.oy-zone rect{transition:none}}
"""

PAGE_JS = r"""
(function(){
var R=document.querySelector('.oy');if(!R)return;
var red=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
function ga(n,p){try{if(window.gtag)gtag('event',n,p||{})}catch(e){}}
/* sticky table of contents sits under the site's sticky nav */
var nav=document.querySelector('nav');function top(){var h=nav&&getComputedStyle(nav).position==='sticky'?nav.getBoundingClientRect().height:0;R.style.setProperty('--oy-top',Math.round(h)+'px')}
top();window.addEventListener('resize',top);
var toc=[].slice.call(document.querySelectorAll('.oy-toc a'));
if('IntersectionObserver' in window&&toc.length){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){toc.forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-40% 0px -55% 0px'});
 toc.forEach(function(a){var s=document.getElementById(a.getAttribute('href').slice(1));if(s)io.observe(s)});
 var g=document.getElementById('glance');window.addEventListener('scroll',function(){if(g&&g.getBoundingClientRect().top>200)toc.forEach(function(a){a.classList.remove('on')})},{passive:true})}
/* countdown: Suriname time is UTC-3 all year */
var cd=document.querySelector('.oy-cd');
if(cd){var st=+cd.getAttribute('data-start'),en=+cd.getAttribute('data-end');
 var parts={d:cd.querySelector('[data-v=d]'),h:cd.querySelector('[data-v=h]'),m:cd.querySelector('[data-v=m]'),s:cd.querySelector('[data-v=s]')};
 var sB=cd.querySelector('[data-st=before]'),sN=cd.querySelector('[data-st=now]'),sA=cd.querySelector('[data-st=after]');
 function pad(n){return n<10?'0'+n:''+n}
 function tick(){var t=Date.now();
  if(t<st){var r=Math.floor((st-t)/1000);parts.d.textContent=Math.floor(r/86400);parts.h.textContent=pad(Math.floor(r%86400/3600));
   parts.m.textContent=pad(Math.floor(r%3600/60));parts.s.textContent=pad(r%60);sB.hidden=false;sN.hidden=true;sA.hidden=true}
  else if(t<en){sB.hidden=true;sN.hidden=false;sA.hidden=true}else{sB.hidden=true;sN.hidden=true;sA.hidden=false}}
 tick();setInterval(tick,1000)}
/* the pagara string fires once, left to right */
var fz=document.querySelector('.oy-fuse svg');
if(fz&&!red&&fz.querySelector('path.f').getTotalLength){
 var path=fz.querySelector('path.f'),L=path.getTotalLength(),spark=fz.querySelector('.oy-spark'),pk=[].slice.call(fz.querySelectorAll('.oy-pk')),rest=fz.querySelectorAll('.oy-rest'),
  bits=fz.querySelector('.oy-bits'),done=0,T0=0,DUR=2600;
 function burst(x,y){for(var i=0;i<5;i++){var b=document.createElementNS('http://www.w3.org/2000/svg','rect');b.setAttribute('class','oy-bit fly');b.setAttribute('x',x);b.setAttribute('y',y);
  b.setAttribute('width',5);b.setAttribute('height',3);b.style.setProperty('--dx',(Math.random()*60-30)+'px');b.style.setProperty('--dy',(Math.random()*50+10)+'px');
  b.style.setProperty('--r',(Math.random()*540-270)+'deg');if(Math.random()<.5)b.style.fill='#F4A52B';bits.appendChild(b);(function(b){setTimeout(function(){b.remove()},1200)})(b)}}
 function step(ts){if(!T0)T0=ts;var p=Math.min(1,(ts-T0)/DUR),pt=path.getPointAtLength(p*L);spark.setAttribute('cx',pt.x);spark.setAttribute('cy',pt.y);
  while(done<pk.length&&+pk[done].getAttribute('data-x')<=pt.x){pk[done].classList.add('pop');burst(+pk[done].getAttribute('data-x'),+pk[done].getAttribute('data-y'));done++}
  if(p<1)requestAnimationFrame(step);else{spark.classList.remove('on');for(var i=0;i<rest.length;i++)rest[i].classList.add('on')}}
 var go=function(){spark.classList.add('on');requestAnimationFrame(step)};
 if('IntersectionObserver' in window){var fo=new IntersectionObserver(function(es){if(es[0].isIntersecting){fo.disconnect();setTimeout(go,500)}});fo.observe(fz)}else setTimeout(go,500)}
/* festival map */
var zs=[].slice.call(document.querySelectorAll('[data-area]')),ps=[].slice.call(document.querySelectorAll('.oy-panel'));
function pick(k,src){zs.forEach(function(z){z.setAttribute('aria-pressed',String(z.getAttribute('data-area')===k))});
 ps.forEach(function(p){p.hidden=p.getAttribute('data-panel')!==k});if(src)ga('oy_area',{oy_area:k})}
zs.forEach(function(z){z.addEventListener('click',function(){pick(z.getAttribute('data-area'),1)});
 if(z.tagName!=='BUTTON')z.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(z.getAttribute('data-area'),1)}})});
[].forEach.call(document.querySelectorAll('[data-oy-out]'),function(a){a.addEventListener('click',function(){ga('oy_click',{oy_link:a.getAttribute('data-oy-out')})})});
})();
"""


# ── pieces ──────────────────────────────────────────────────────────────────
def _fuse_svg():
    """A pagara string: a wavy fuse with packets hanging off it, drawn as SVG (viewBox 1200 x 110)."""
    n = 38
    pts = []
    for i in range(n):
        x = 30 + i * (1140 / (n - 1))
        import math
        y = 26 + 6 * math.sin(i / 3.1)
        pts.append((round(x, 1), round(y, 1)))
    d = "M10 24 " + " ".join(f"L{x} {y}" for x, y in pts) + " L1190 30"
    pk, rest = [], []
    for i, (x, y) in enumerate(pts):
        r = (-10 if i % 2 else 10) + (i % 5) - 2
        pk.append(f'<g transform="rotate({r} {x} {y})"><g class="oy-pk" data-x="{x}" data-y="{y + 14}">'
                  f'<rect class="b" x="{x - 7}" y="{y + 2}" width="14" height="34" rx="2"/>'
                  f'<rect class="g" x="{x - 7}" y="{y + 12}" width="14" height="4"/></g></g>')
        rx = x + ((i * 37) % 23) - 11
        rest.append(f'<rect class="oy-rest" x="{round(rx, 1)}" y="{86 + (i * 13) % 18}" width="6" height="3" '
                    f'transform="rotate({(i * 47) % 180} {round(rx, 1)} {86 + (i * 13) % 18})"/>')
    return ('<div class="oy-fuse" aria-hidden="true"><svg viewBox="0 0 1200 110" focusable="false">'
            f'<path class="f" d="{d}" fill="none" stroke="#2A0A0C" stroke-width="3" stroke-linecap="round"/>'
            + "".join(pk) + '<g class="oy-bits"></g>' + "".join(rest)
            + '<circle class="oy-spark" cx="10" cy="24" r="7" fill="#FFE7A8" stroke="#F4A52B" stroke-width="4"/>'
            '</svg></div>')


def _countdown(today):
    ed = C.EDITION
    d0 = _dt.date.fromisoformat(ed["date"])
    st = int(_dt.datetime(d0.year, d0.month, d0.day, 3, 0, tzinfo=_dt.timezone.utc).timestamp() * 1000)  # 00:00 SRT
    en = st + 86400 * 1000
    phase = "before" if today < d0 else ("now" if today == d0 else "after")
    days = max(0, (d0 - today).days)
    unit = lambda v, k, val: (f'<span class="u"><span class="n" data-v="{v}">{val}</span>' + tx(T[k], "span", "l") + "</span>")
    before = (f'<div class="oy-cd-b" data-st="before"{"" if phase == "before" else " hidden"} style="display:contents">'
              + unit("d", "cd_d", days) + unit("h", "cd_h", "00") + unit("m", "cd_m", "00") + unit("s", "cd_s", "00")
              + tx(T["cd_to"], "span", "to") + "</div>")
    now = (f'<p class="msg" data-st="now"{"" if phase == "now" else " hidden"}>' + tx(T["cd_now"]) + "</p>")
    after = (f'<p class="msg" data-st="after"{"" if phase == "after" else " hidden"}>'
             + tx(_fmt(T["cd_over"], y=d0.year, n=d0.year + 1)) + "</p>")
    return f'<div class="oy-cd" data-start="{st}" data-end="{en}" role="timer">{before}{now}{after}</div>'


def _hero(today):
    partner = (tx(T["partner"], "p", "oy-partner") if C.PARTNER else "")
    return ('<header class="oy-hero">'
            f'<img class="oy-hero-img" src="{HERO}.webp" srcset="{HERO}-480.webp 480w, {HERO}.webp 900w" '
            'sizes="100vw" width="900" height="655" alt="" fetchpriority="high">'
            f'<p class="oy-hcred"><a href="{HERO_SRC}" target="_blank" rel="noopener">{tx(T["hero_credit"])}</a></p>'
            '<div class="oy-hero-in">'
            f'<p class="oy-crumb"><a href="./">{tx(T["home"])}</a> / <a href="events.html">{tx(T["crumb_events"])}</a></p>'
            + partner
            + tx(T["date_line"], "p", "oy-date")
            + '<h1 class="oy-h1" translate="no"><span>Owru Yari</span><span>' + ("Fest" if AFTER else f"Fest {C.EDITION['year']}") + '</span></h1>'
            + tx(T["lead"], "p", "oy-lead")
            + '<div class="oy-cta">'
            + f'<a class="oy-btn" href="#map">{tx(T["btn_map"])}</a>'
            + f'<a class="oy-btn gh" href="#know">{tx(T["btn_know"])}</a></div></div>'
            + _fuse_svg() + _countdown(today) + "</header>")


def _toc():
    items = [("map", "nav_map"), ("programme", "nav_prog"), ("pagara", "nav_pagara"), ("know", "nav_go"),
             ("rules", "nav_rules"), ("faq", "nav_faq")]
    return ('<nav class="oy-toc"' + attr("aria-label", T["toc"]) + '><ul>'
            + "".join(f'<li><a href="#{a}">{tx(T[k])}</a></li>' for a, k in items) + "</ul></nav>")


def _updates(today):
    ups = [u for u in C.UPDATES if u.get("until", "9999") >= today.isoformat()]   # "until" = last day to show it
    if not ups or AFTER:
        return ""
    lis = ""
    for u in ups:
        at = u["at"]
        if at[:10] == C.EDITION["date"]:      # on the day itself: the time, before that: the date
            when = f'<time datetime="{esc(at)}-03:00" translate="no">{esc(at[11:16])}</time>'
        else:
            when = tx(C.day_label(at[:10]), "time", "", f' datetime="{esc(at[:10])}"')
        lis += f'<li>{when}{tx(u["t"])}</li>'
    return f'<section class="oy-upd" id="updates" aria-live="polite"><h2>{tx(T["upd_h"])}</h2><ol>{lis}</ol></section>'


def _glance(today):
    rows = [("g_date_l", T["g_date_v"]), ("g_time_l", T["g_time_v"]), ("g_where_l", T["g_where_v"]),
            ("g_entry_l", T["g_entry_v"]), ("g_areas_l", T["g_areas_v"]), ("g_crowd_l", T["g_crowd_v"]),
            ("g_org_l", None)]
    dl = ""
    for k, v in rows:
        dd = (f'<dd translate="no"><a href="{C.ORG["site"]}" target="_blank" rel="noopener" data-oy-out="site">{esc(C.ORG["name"])}</a></dd>'
              if v is None else tx(v, "dd"))
        dl += f"<div>{tx(T[k], 'dt')}{dd}</div>"
    return ('<section class="oy-sec" id="glance"><div class="oy-glance">'
            f'<h2 class="oy-h2">{tx(T["glance_h"])}</h2><dl class="oy-dl">{dl}</dl>'
            + tx(T["glance_note"], "p", "oy-note") + _updates(today) + "</div></section>")


def _gm(q):
    return "https://www.google.com/maps/search/?api=1&query=" + _up.quote(q)


def _map():
    W, H = 1628, 966
    zones, chips, panels = "", "", ""
    first = C.AREAS[0]["k"]
    for a in C.AREAS:
        nm = _area_name(a)
        cx, cy = a["x"] + a["w"] / 2, a["y"] + a["h"] / 2
        rot = f' transform="rotate({a["rot"]} {cx:.1f} {cy:.1f})"' if a["rot"] else ""
        food = a["kind"] == "food"
        label = nm["en"]
        zones += (f'<g class="oy-zone{" food" if food else ""}" data-area="{a["k"]}" role="button" tabindex="0" '
                  f'aria-pressed="{"true" if a["k"] == first else "false"}"' + attr("aria-label", nm) + '>'
                  f'<rect x="{a["x"]}" y="{a["y"]}" width="{a["w"]}" height="{a["h"]}" rx="24" fill="{a["c"]}"{rot}/>'
                  f'<text x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle" dominant-baseline="central">{a["tag"]}</text></g>')
        name_html = (tx(nm) if isinstance(a["name"], dict) else f'<span translate="no">{esc(label)}</span>')
        chips += (f'<li><button type="button" data-area="{a["k"]}" aria-pressed="{"true" if a["k"] == first else "false"}">'
                  f'<i style="background:{a["c"]}"></i>{name_html}</button></li>')
        lu = C.LINEUP.get(a["k"]) or []
        lu_html = ("<ul>" + "".join(f'<li translate="no"><b>{esc(t)}</b> {esc(n)}</li>' for t, n in lu) + "</ul>") if lu else ""
        body = tx(T["food_txt"] if food else _fmt(T["stage_txt"], h=a["host"]), "p") if not lu else lu_html
        h3 = (tx(nm, "h3") if isinstance(a["name"], dict) else f'<h3 translate="no">{esc(label)}</h3>')
        panels += (f'<div class="oy-panel" data-panel="{a["k"]}"{"" if a["k"] == first else " hidden"}>'
                   + tx(T["kind_food" if food else "kind_stage"], "p", "k") + h3 + body
                   + f'<a class="oy-gm" href="{esc(_gm(a["q"]))}" target="_blank" rel="noopener" data-oy-out="gmaps">'
                   + IC["pin"] + tx(T["gmaps"]) + "</a></div>")
    fig = ('<figure class="oy-mapfig">'
           f'<img src="{IMG}festival-map.webp" srcset="{IMG}festival-map-820.webp 820w, {IMG}festival-map.webp 1629w" '
           'sizes="(min-width:900px) 680px, 100vw" width="1629" height="967" loading="lazy" alt="">'
           f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid meet" translate="no">{zones}</svg></figure>')
    return ('<section class="oy-sec" id="map">'
            f'<h2 class="oy-h2">{tx(T["map_h"])}</h2>' + tx(T["map_intro"], "p")
            + f'<div class="oy-map"><div>{fig}<p class="oy-cap">{tx(T["map_credit"])}</p></div>'
            f'<div><ul class="oy-areas">{chips}</ul>{panels}</div></div></section>')


def _programme():
    lis = ""
    for a in C.AREAS:
        if a["kind"] != "stage":
            continue
        lu = C.LINEUP.get(a["k"]) or []
        inner = ("<ol>" + "".join(f'<li translate="no"><b>{esc(t)}</b> {esc(n)}</li>' for t, n in lu) + "</ol>") if lu else ""
        lis += (f'<li><b translate="no"><i class="sw" style="background:{a["c"]}"></i>{esc(a["name"])}</b>'
                + ("" if lu else tx(_fmt(T["lineup_tba"], h=a["host"]))) + inner + "</li>")
    return ('<section class="oy-sec" id="programme">'
            f'<h2 class="oy-h2">{tx(T["prog_h"])}</h2>' + gp("prog_txt", ig=C.ORG["ig"], fb=C.ORG["fb"])
            + f'<ul class="oy-prog">{lis}</ul></section>')


def _pagara_ill():
    """A pagara ribbon hanging in an S: decorative SVG, no photo."""
    import math
    out, n = [], 26
    for i in range(n):
        t = i / (n - 1)
        x = 210 + 120 * math.sin(t * math.pi * 1.6)
        y = 24 + t * 300
        r = -18 * math.cos(t * math.pi * 1.6)
        out.append(f'<g transform="rotate({r:.1f} {x:.1f} {y:.1f})"><rect x="{x - 26:.1f}" y="{y - 7:.1f}" width="52" height="14" rx="2" fill="#E8361F" stroke="#7A0F12"/>'
                   f'<rect x="{x - 4:.1f}" y="{y - 7:.1f}" width="8" height="14" fill="#F4A52B"/></g>')
    bits = "".join(f'<rect x="{40 + (i * 53) % 340}" y="{340 + (i * 29) % 40}" width="9" height="5" fill="{"#F4A52B" if i % 3 == 0 else "#E8361F"}" '
                   f'transform="rotate({(i * 61) % 180} {40 + (i * 53) % 340} {340 + (i * 29) % 40})"/>' for i in range(18))
    return ('<svg viewBox="0 0 420 390" aria-hidden="true" focusable="false"><path d="M210 0V18" stroke="#F4A52B" stroke-width="3"/>'
            + "".join(out) + bits + "</svg>")


def _pagara():
    return ('<section class="oy-band" id="pagara"><div class="oy-band-in">'
            f'<div class="ill">{_pagara_ill()}</div>'
            f'<div class="t"><h2 class="oy-h2">{tx(T["pag_h"])}</h2>'
            + tx(T["pag_p1"], "p") + tx(T["pag_p2"], "p") + tx(T["pag_p3"], "p", "w") + "</div></div></section>")


def _know():
    go = grp({lg: "<ul class=\"oy-go\">" + "".join(f"<li>{_f(lg)(x)}</li>" for x in T["go_li"][lg]) + "</ul>" for lg in LANGS})
    ok = grp({lg: "<ul>" + "".join(f"<li>{_f(lg)(x)}</li>" for x in T["ok_li"][lg]) + "</ul>" for lg in LANGS})
    no = grp({lg: "<ul>" + "".join(f"<li>{_f(lg)(x)}</li>" for x in T["no_li"][lg]) + "</ul>" for lg in LANGS})
    bring = grp({lg: '<ul class="oy-bring">' + "".join(f"<li>{IC[i]}<span>{esc(_f(lg)(t))}</span></li>"
                                                       for i, t in T["bring_li"][lg]) + "</ul>" for lg in LANGS})
    return ('<section class="oy-sec" id="know">'
            f'<h2 class="oy-h2">{tx(T["go_h"])}</h2>{go}</section>'
            '<section class="oy-sec" id="rules">'
            f'<h2 class="oy-h2">{tx(T["rules_h"])}</h2>'
            f'<div class="oy-rules"><div class="oy-rule ok"><h3>{IC["ok"]}{tx(T["ok_h"])}</h3>{ok}</div>'
            f'<div class="oy-rule no"><h3>{IC["no"]}{tx(T["no_h"])}</h3>{no}</div></div>'
            + tx(T["safety_p"], "p") + f'<p>{tx(T["sos"], "span", "oy-sos")}</p>'
            f'<h3 class="oy-h2" style="font-size:34px;margin-top:28px">{tx(T["bring_h"])}</h3>{bring}'
            + gp("bring_more") + "</section>")


def _what():
    per = {lg: "".join(f"<p>{_f(lg)(x)}</p>" for x in T["what_p"][lg]) for lg in LANGS}
    return (f'<section class="oy-sec" id="what"><h2 class="oy-h2">{tx(T["what_h"])}</h2>' + grp(per) + "</section>")


def _more(events):
    if not events:
        return ""
    import re as _re
    hot = _re.compile(r"owru|yari|oud\s?jaar|oudjaar|nieuwjaar|new year|nye|pagara|countdown|aftellen", _re.I)
    events = sorted(events, key=lambda e: (0 if hot.search(e.get("name", "")) else 1, e.get("date", "")))[:10]
    events = sorted(events, key=lambda e: e.get("date", ""))
    lis = "".join(f'<li><a href="{esc(e["href"])}"><span class="w" translate="no" data-srdate="{esc(e.get("date", ""))}">{esc(e["label"])}</span>'
                  f'<span><b translate="no">{esc(e["name"])}</b>'
                  + (f'<small translate="no">{esc(e["venue"])}</small>' if e.get("venue") else "")
                  + "</span></a></li>" for e in events)
    return ('<section class="oy-sec" id="more">'
            f'<h2 class="oy-h2">{tx(T["more_h"])}</h2>' + tx(T["more_txt"], "p")
            + f'<ul class="oy-ev">{lis}</ul>'
            f'<p><a class="oy-btn rd" href="events-december.html">{tx(T["more_all"])}</a></p>' + gp("more_sub") + "</section>")


def _vendors():
    return ('<section class="oy-sec" id="vendors">'
            f'<h2 class="oy-h2">{tx(T["ven_h"])}</h2><div class="oy-ven">' + tx(T["ven_p"], "p")
            + f'<a class="oy-btn rd" href="{C.ORG["vendors"]}" target="_blank" rel="noopener" data-oy-out="vendors">{tx(T["ven_btn"])}</a>'
            "</div></section>")


def _plan():
    per = {lg: '<div class="oy-plan">' + "".join(
        f'<a href="{h}"><b>{esc(_f(lg)(t))}</b><span>{esc(_f(lg)(s))}</span></a>' for h, t, s in T["plan"][lg]) + "</div>"
        for lg in LANGS}
    return f'<section class="oy-sec" id="plan"><h2 class="oy-h2">{tx(T["plan_h"])}</h2>{grp(per)}</section>'


def _organiser():
    o = C.ORG
    links = (f'<a href="{o["site"]}" target="_blank" rel="noopener" data-oy-out="site">{IC["web"]}{tx(T["org_site"])}</a>'
             f'<a href="mailto:{o["email"]}" data-oy-out="mail" translate="no">{IC["mail"]}{o["email"]}</a>'
             f'<a href="{o["wa"]}" target="_blank" rel="noopener" data-oy-out="whatsapp" translate="no">{IC["wa"]}{o["tel_txt"]}</a>'
             f'<a href="{o["ig"]}" target="_blank" rel="noopener" data-oy-out="instagram" translate="no">{IC["ig"]}Instagram</a>'
             f'<a href="{o["fb"]}" target="_blank" rel="noopener" data-oy-out="facebook" translate="no">{IC["fb"]}Facebook</a>')
    return ('<section class="oy-sec" id="organiser">'
            f'<h2 class="oy-h2">{tx(T["org_h"])}</h2>' + tx(T["org_p"], "p") + f'<div class="oy-org">{links}</div></section>')


def _faq():
    per = {lg: "".join(f"<details><summary>{esc(_f(lg)(q))}</summary><p>{esc(_f(lg)(a))}</p></details>"
                       for q, a in C.FAQ[lg]) for lg in LANGS}
    return (f'<section class="oy-sec" id="faq"><h2 class="oy-h2">{tx(T["faq_h"])}</h2>'
            + grp(per, "div", "oy-faq") + "</section>")


def _sources():
    links = ", ".join(f'<a href="{esc(u)}" target="_blank" rel="noopener" translate="no">{esc(n)}</a>' for n, u in C.SOURCES)
    per = {lg: (f'<b>{esc(_f(lg)(T["src"][lg]))}</b> {links}. '
                + esc(_f(lg)(T["checked"][lg].format(d=C.CHECKED[lg]))) + " " + _f(lg)(T["wrong"][lg]))
           for lg in LANGS}
    return grp(per, "div", "oy-src")


def _ld(site, url, today):
    ed = C.EDITION
    title, desc = _fr(T["title"]), _fr(T["desc"])
    imgs = [f"{site}{IMG}owru-yari-2026-og.jpg", f"{site}{HERO}.webp"]
    start = ed["date"] + (f'T{ed["start"]}:00-03:00' if ed["times_known"] else "")
    end = ed["date"] + (f'T{ed["end"]}:00-03:00' if ed["times_known"] else "")
    per = {}
    for lg in LANGS:
        f = _f(lg)
        crumbs = [(T["home"][lg], site + "/"), (T["crumb_events"][lg], site + "/events"), ("Owru Yari Fest 2026", url)]
        graph = [
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title[lg], "description": desc[lg],
             "inLanguage": IN_LANG[lg], "isPartOf": {"@type": "WebSite", "name": "Explore Suriname", "url": site + "/"},
             "primaryImageOfPage": imgs[0], "breadcrumb": {"@id": url + "#breadcrumb"}, "about": {"@id": url + "#event"},
             "datePublished": "2026-12-04", "dateModified": C.CHECKED["iso"]},
            {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]},
            {"@type": "Event", "@id": url + "#event", "name": "Owru Yari Fest " + str(ed["year"]), "url": url,
             "description": desc[lg], "startDate": start, "endDate": end, "inLanguage": IN_LANG[lg],
             "eventStatus": "https://schema.org/EventScheduled",
             "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
             "isAccessibleForFree": True, "image": imgs,
             "location": {"@type": "Place", "name": "Binnenstad Paramaribo",
                          "address": {"@type": "PostalAddress", "streetAddress": "Zwartenhovenbrugstraat",
                                      "addressLocality": "Paramaribo", "addressRegion": "Paramaribo", "addressCountry": "SR"},
                          "geo": {"@type": "GeoCoordinates", "latitude": 5.8255, "longitude": -55.1605}},
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "SRD", "url": url,
                        "availability": "https://schema.org/InStock", "validFrom": "2026-11-01"},
             "organizer": {"@type": "Organization", "name": C.ORG["name"], "url": C.ORG["site"],
                           "email": C.ORG["email"], "telephone": C.ORG["tel"], "sameAs": [C.ORG["ig"], C.ORG["fb"]]}},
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
    og = f"{site}{IMG}owru-yari-2026-og.jpg"
    return (ctx["PAGE_HEAD"]
            + f'\n  <title translate="no" data-l10n="{_lj(title)}">{esc(title["en"])}</title>'
            + f'\n  <meta name="description" content="{esc(desc["en"])}" data-l10n-content="{_lj(desc)}">'
            + f'\n  <link rel="canonical" href="{url}">'
            + '\n  <link rel="preload" as="font" type="font/woff2" href="/fonts/bigshoulders-latin-var.woff2" crossorigin>'
            + f'\n  <link rel="preload" as="image" href="{HERO}.webp" imagesrcset="{HERO}-480.webp 480w, {HERO}.webp 900w" imagesizes="100vw">'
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


def build_owru_yari_pages(ctx):
    site = ctx["SITE_URL"]
    url = f"{site}/{FILE[:-5]}"
    today = ctx.get("today") or _dt.date.today()
    # From 1 January the guide looks back on the past edition instead of announcing it (C.AFTER_T / AFTER_FAQ).
    global AFTER
    if today > _dt.date.fromisoformat(C.EDITION["date"]) and not AFTER:
        AFTER = True
        T.update(C.AFTER_T)
        for _lg in LANGS:
            C.FAQ[_lg].insert(0, C.AFTER_FAQ[_lg])
    events = ctx.get("events") or []
    body = ('<div class="oy">' + _hero(today) + _toc()
            + '<main class="oy-main">' + _glance(today) + _map() + _programme() + "</main>"
            + _pagara()
            + '<div class="oy-main">' + _know() + _what() + _more(events)
            + _vendors() + _plan() + _organiser() + _faq() + _sources() + _ld(site, url, today)
            + "</div></div>"
            + "<script>" + PAGE_JS + "</script>")
    page = (_head(ctx, url) + '\n<body class="bg-gray-50 overflow-x-hidden">\n' + ctx["nav_html"](NAV_KEY)
            + body + "\n" + ctx["footer_html"]() + "\n</body>\n</html>")
    return {FILE: page}


def owru_yari_index():
    """For generate.py search index / llms.txt: (file, English title, keywords, one line)."""
    return (FILE, "Owru Yari Fest 2026: Guide, Map & Pagara Estafette", C.KW,
            "Owru Yari Fest on 31 December in the Paramaribo city centre: festival map, programme, pagara estafette, "
            "road closures, rules and FAQ.")
