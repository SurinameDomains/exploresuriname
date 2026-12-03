"""Official Documents in Suriname (Plan menu), added 3 Dec 2026.

Six pages, all with clean URLs:
  official-documents-suriname.html   hub: which document, offices, tips
  suriname-passport.html             e-passport (Directoraat Burgerzaken)
  suriname-id-card.html              e-ID card (Directoraat Burgerzaken)
  suriname-extracts-certificates.html uittreksels, declarations, akten, legalisation
  suriname-driving-licence.html      KPS Afdeling Rijbewijzen, rijbewijzen.gov.sr
  psa-document-suriname.html         PSA document (Ministry of Foreign Affairs, psa.gov.sr)

Facts checked 3 Dec 2026 against burgerzaken.gov.sr (fees: SB 2026 no. 93 of 9 Sep 2026), gov.sr (PSA page,
last modified 4 Feb 2026), the Wet Reisdocumenten resolution (SB 2025 no. 40) and KPS announcements. Every page
names its sources and the check date (CHECKED). Re-check fees every 3 months; they live in papers_content.py.
Left out on purpose: certificate of good conduct (sources disagree on fee and office) and residence permits
(sources disagree on the address). rijbewijzen.gov.sr cannot be read by our tools, so no licence fees are printed.

All words are baked in per language with data-l10n / data-l10n-group (resolved by build_i18n.apply_l10n);
nothing goes through translations.json. Content lives in papers_content.py (6 languages, hand-written).
Everything this module needs from generate.py comes in through `ctx`: PAGE_HEAD, nav_html, footer_html, SITE_URL.
"""
import html as _html
import json as _json

from papers_content import DOCS, HUB, U, OFFICES, CHECKED

LANGS = ("en", "nl", "es", "zh", "fr", "pt")
IN_LANG = {"en": "en", "nl": "nl", "es": "es", "zh": "zh-Hans", "fr": "fr", "pt": "pt-BR"}
HUB_FILE = "official-documents-suriname.html"
NAV_KEY = "papers"


def esc(s):
    return _html.escape(str(s), quote=True)


def _nb(s):
    """French: no-break space before : ; ? ! (only after a normal space, so URLs are untouched)."""
    for ch in ":;?!":
        s = s.replace(" " + ch, " " + ch)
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
    d = _fr(d)
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{extra} translate="no" data-l10n="{_lj(d)}">{esc(d["en"])}</{tag}>'


def group_block(per_lang, tag="div", cls=""):
    c = f' class="{cls}"' if cls else ""
    kids = "".join(
        f'<div data-l10n-lang="{lg}"{"" if lg == "en" else " hidden"}>{per_lang[lg]}</div>'
        for lg in LANGS if per_lang.get(lg))
    return f'<{tag}{c} translate="no" data-l10n-group>{kids}</{tag}>'


def _per(field, docs_t):
    return {lg: docs_t[lg][field] for lg in LANGS}


# ── Icons (line style, currentColor) ───────────────────────────────────────
_SV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ICONS = {
    "passport": _SV + '<rect x="5" y="2.5" width="14" height="19" rx="1.8"/><circle cx="12" cy="10" r="3.4"/>'
                      '<path d="M8.6 10h6.8M12 6.6c1.2 1.1 1.2 5.7 0 6.8M12 6.6c-1.2 1.1-1.2 5.7 0 6.8M9 17h6"/></svg>',
    "idcard": _SV + '<rect x="2.5" y="5" width="19" height="14" rx="2"/><circle cx="8.3" cy="11" r="2.2"/>'
                    '<path d="M5 16.2c.6-1.6 1.8-2.4 3.3-2.4s2.7.8 3.3 2.4M14 9.5h4.5M14 12.5h4.5M14 15.5h3"/></svg>',
    "extract": _SV + '<path d="M14 2.5H7a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7.5z"/><path d="M14 2.5v5h5"/>'
                     '<path d="M8.5 12.5h7M8.5 15.5h7M8.5 9.5h3"/><circle cx="15.5" cy="18.6" r=".2"/></svg>',
    "licence": _SV + '<circle cx="12" cy="12" r="9.2"/><circle cx="12" cy="12" r="2.2"/>'
                     '<path d="M3.4 10.4c3.4-1.2 5.9-1.2 6.4 1.6M20.6 10.4c-3.4-1.2-5.9-1.2-6.4 1.6M12 14.2v7"/></svg>',
    "psa": _SV + '<circle cx="12" cy="12" r="9.2"/><path d="M2.8 12h18.4M12 2.8c2.6 2.6 3.8 5.8 3.8 9.2s-1.2 6.6-3.8 9.2'
                 'M12 2.8C9.4 5.4 8.2 8.6 8.2 12s1.2 6.6 3.8 9.2"/></svg>',
}
I_PIN = _SV + '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>'
I_EXT = ('<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5'
         'a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>')

PAGE_CSS = r"""
.pp-main{max-width:1000px;margin:0 auto;padding:28px 16px 64px;color:var(--ink)}
.pp-crumb{font-size:13px;color:var(--ink-soft);margin:0 0 14px}
.pp-crumb a{color:var(--forest2);font-weight:600;text-decoration:none}
.pp-crumb a:hover{text-decoration:underline}
.pp-short{background:var(--mint);border-left:4px solid var(--forest2);border-radius:var(--r-card);padding:18px 20px;
  font-size:16px;line-height:1.6;margin:0 0 18px}
.pp-short b{color:var(--forest)}
.pp-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:0 0 26px}
@media(min-width:760px){.pp-facts{grid-template-columns:repeat(4,minmax(0,1fr))}}
.pp-fact{background:var(--card);border:1px solid var(--bd-card);border-radius:var(--r-card);box-shadow:var(--sh-card);
  padding:14px 16px;min-width:0}
.pp-fact .l{display:block;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-soft);margin-bottom:6px}
.pp-fact .v{display:block;font-family:Newsreader,Georgia,serif;font-size:21px;line-height:1.2;font-weight:600;color:var(--forest);
  overflow-wrap:anywhere}
.pp-sec{background:var(--card);border:1px solid var(--bd-card);border-radius:var(--r-card);box-shadow:var(--sh-card);
  padding:22px 22px 18px;margin:0 0 16px}
@media(min-width:760px){.pp-sec{padding:26px 30px 22px}}
.pp-sec h2{font-family:Newsreader,Georgia,serif;font-size:24px;line-height:1.25;font-weight:600;color:var(--ink);margin:0 0 12px}
.pp-sec h3{font-size:15px;font-weight:700;margin:16px 0 6px;color:var(--ink)}
.pp-sec p{font-size:15px;line-height:1.65;margin:0 0 12px}
.pp-sec ul{margin:0 0 12px;padding:0;list-style:none}
.pp-sec ul li{position:relative;padding-left:20px;font-size:15px;line-height:1.6;margin:0 0 7px}
.pp-sec ul li::before{content:"";position:absolute;left:4px;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--leaf)}
.pp-sec ol{counter-reset:pp;margin:0 0 12px;padding:0;list-style:none}
.pp-sec ol li{counter-increment:pp;position:relative;padding:2px 0 0 42px;font-size:15px;line-height:1.6;margin:0 0 12px;min-height:30px}
.pp-sec ol li::before{content:counter(pp);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;
  background:var(--forest);color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center}
.pp-sec a,.pp-short a,.pp-src a{color:var(--forest2);font-weight:600;text-decoration:underline;text-underline-offset:2px}
.pp-sec a:hover{color:var(--forest)}
.pp-note{font-size:13.5px!important;color:var(--ink-soft);margin-top:-2px!important}
.pp-tw{overflow-x:auto;margin:0 0 12px;-webkit-overflow-scrolling:touch}
.pp-tbl{width:100%;border-collapse:collapse;font-size:14.5px;line-height:1.5}
.pp-tbl th{text-align:left;font-size:12px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:var(--ink-soft);
  padding:8px 14px 8px 0;border-bottom:1px solid var(--line);white-space:nowrap}
.pp-tbl td{padding:10px 14px 10px 0;border-bottom:1px solid var(--line);vertical-align:top}
.pp-tbl tr:last-child td{border-bottom:0}
.pp-tbl td:first-child{font-weight:600;min-width:130px}
.pp-tbl td.n{font-variant-numeric:tabular-nums}
@media(min-width:640px){.pp-tbl td.n{white-space:nowrap}}
.pp-src{font-size:13.5px;line-height:1.6;color:var(--ink-soft);border-top:1px solid var(--line);padding-top:16px;margin-top:26px}
.pp-src b{color:var(--ink)}
.pp-faq details{border-bottom:1px solid var(--line);padding:12px 0}
.pp-faq details:last-child{border-bottom:0}
.pp-faq summary{cursor:pointer;font-weight:700;font-size:15.5px;list-style:none;position:relative;padding-right:28px}
.pp-faq summary::-webkit-details-marker{display:none}
.pp-faq summary::after{content:"+";position:absolute;right:4px;top:-2px;font-size:20px;font-weight:400;color:var(--forest2)}
.pp-faq details[open] summary::after{content:"\2212"}
.pp-faq details p{margin:8px 0 0}
.pp-rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:8px 0 0}
.pp-rc{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid var(--bd-card);border-radius:var(--r-card);
  padding:12px 14px;text-decoration:none!important;color:var(--ink)!important;transition:box-shadow .15s,transform .15s}
.pp-rc:hover{box-shadow:var(--sh-lift);transform:translateY(-2px)}
.pp-rc svg{width:28px;height:28px;flex:0 0 28px;color:var(--forest2)}
.pp-rc span{font-weight:700;font-size:14.5px;line-height:1.3}
.pp-h2{font-family:Newsreader,Georgia,serif;font-size:24px;font-weight:600;margin:30px 0 12px}
/* hub */
.pp-docs{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;margin:0 0 26px}
@media(min-width:640px){.pp-docs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:980px){.pp-docs{grid-template-columns:repeat(3,minmax(0,1fr))}}
.pp-dc{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--bd-card);border-radius:var(--r-card);
  box-shadow:var(--sh-card);padding:20px;text-decoration:none!important;color:var(--ink)!important;transition:box-shadow .15s,transform .15s}
.pp-dc:hover{box-shadow:var(--sh-lift);transform:translateY(-3px)}
.pp-dc .ic{width:44px;height:44px;border-radius:10px;background:var(--mint);color:var(--forest);display:flex;align-items:center;
  justify-content:center;margin-bottom:14px}
.pp-dc .ic svg{width:26px;height:26px}
.pp-dc .t{font-family:Newsreader,Georgia,serif;font-size:21px;font-weight:600;line-height:1.2;margin-bottom:6px}
.pp-dc .d{font-size:14.5px;line-height:1.55;color:var(--ink-soft);flex:1}
.pp-dc .m{margin-top:14px;padding-top:12px;border-top:1px solid var(--line);font-size:13.5px;font-weight:700;color:var(--forest2)}
.pp-need{list-style:none;margin:0;padding:0}
.pp-need li{display:grid;grid-template-columns:minmax(0,1fr);gap:2px;padding:11px 0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.5}
.pp-need li:last-child{border-bottom:0}
.pp-sec .pp-need li{padding-left:0;margin:0}
.pp-sec .pp-need li::before{display:none}
@media(min-width:700px){.pp-need li{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:18px}}
.pp-need .q{color:var(--ink-soft)}
.pp-need .a a{font-weight:700}
.pp-off{display:grid;grid-template-columns:minmax(0,1fr);gap:10px;margin:0 0 12px}
@media(min-width:640px){.pp-off{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:980px){.pp-off{grid-template-columns:repeat(3,minmax(0,1fr))}}
.pp-o{border:1px solid var(--line);border-radius:var(--r-card);padding:12px 14px;font-size:14px;line-height:1.5}
.pp-o b{display:block;font-size:15px}
.pp-o a{font-weight:600}
.pp-o .hq{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#fff;
  background:var(--forest2);border-radius:3px;padding:1px 6px;margin-left:6px;vertical-align:2px}
"""


# ── Content blocks ─────────────────────────────────────────────────────────
def _blocks(blocks, f):
    out = []
    for b in blocks:
        k = b[0]
        if k == "p":
            out.append(f"<p>{f(b[1])}</p>")
        elif k == "note":
            out.append(f'<p class="pp-note">{f(b[1])}</p>')
        elif k == "h3":
            out.append(f"<h3>{f(b[1])}</h3>")
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{f(i)}</li>" for i in b[1]) + "</ul>")
        elif k == "ol":
            out.append("<ol>" + "".join(f"<li>{f(i)}</li>" for i in b[1]) + "</ol>")
        elif k == "tbl":
            head, rows = b[1], b[2]
            num = set(b[3]) if len(b) > 3 else set()
            th = "".join(f"<th>{f(h)}</th>" for h in head)
            ncls = ' class="n"'
            trs = "".join("<tr>" + "".join(
                f'<td{ncls if i in num else ""}>{f(c)}</td>' for i, c in enumerate(r)) + "</tr>" for r in rows)
            out.append(f'<div class="pp-tw"><table class="pp-tbl"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
        else:
            raise ValueError(f"unknown block {k}")
    return "".join(out)


def _secs(t, lg):
    f = _f(lg)
    return "".join(f'<section class="pp-sec"><h2>{f(h)}</h2>{_blocks(bl, f)}</section>' for h, bl in t["secs"])


def _facts(t, lg):
    f = _f(lg)
    return ('<div class="pp-facts">' + "".join(
        f'<div class="pp-fact"><span class="l">{f(l)}</span><span class="v">{f(v)}</span></div>' for l, v in t["facts"])
        + "</div>")


def _faq(t, lg):
    f = _f(lg)
    return "".join(f"<details><summary>{f(q)}</summary><p>{f(a)}</p></details>" for q, a in t["faq"])


def _strip_tags(s):
    import re
    return _html.unescape(re.sub(r"<[^>]+>", "", s))


def _ld(site, lg, url, title, desc, crumbs, faq):
    f = _f(lg)
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": IN_LANG[lg], "isPartOf": {"@type": "WebSite", "name": "Explore Suriname", "url": site + "/"},
         "about": {"@type": "Country", "name": "Suriname"}, "breadcrumb": {"@id": url + "#breadcrumb"},
         "datePublished": "2026-12-03", "dateModified": CHECKED["iso"]},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]},
    ]
    if faq:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": _strip_tags(f(q)),
             "acceptedAnswer": {"@type": "Answer", "text": _strip_tags(f(a))}} for q, a in faq]})
    return ('<script type="application/ld+json">'
            + _json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False,
                          separators=(",", ":")).replace("</", "<\\/") + "</script>")


def _head(ctx, url, title, desc):
    og = f'{ctx["SITE_URL"]}/og-image.jpg'      # swapped for images/og-pages/<key>.jpg by _og_swap when a card exists
    return (ctx["PAGE_HEAD"]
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


def _hero(back_href, back_label, kicker, h1, sub):
    return ('<div class="pg-hero text-white py-14 text-center" style="background:var(--forest)">'
            f'<a href="{back_href}" class="inline-flex items-center gap-1 text-white/60 text-sm hover:text-white mb-8 transition">'
            + tx(back_label) + '</a>'
            + tx(kicker, "p", "text-xs font-semibold uppercase tracking-widest mb-3", ' style="color:var(--coral)"')
            + tx(h1, "h1", "serif text-4xl sm:text-5xl font-bold mb-3")
            + tx(sub, "p", "text-white/65 text-lg max-w-2xl mx-auto px-5")
            + "</div>")


def _src(lg, sources):
    f = _f(lg)
    links = " · ".join(f'<a href="{esc(u)}" target="_blank" rel="noopener">{esc(n)}</a>' for n, u in sources)
    wrong = f(U["wrong"][lg]).replace("{contact}", '<a href="contact.html">' + esc(U["contact"][lg]) + "</a>")
    return f'<p class="pp-src"><b>{f(U["src"][lg])}</b> {links}<br>{f(U["checked"][lg])} {wrong}</p>'


def _rel(exclude):
    cards = "".join(
        f'<a class="pp-rc" href="{d["file"]}">{ICONS[d["icon"]]}{tx(_per("short_name", d["t"]))}</a>'
        for d in DOCS if d["file"] != exclude)
    return f'<div class="pp-rel">{cards}</div>'


def _page(ctx, fname, title, desc, hero, body):
    return (_head(ctx, f'{ctx["SITE_URL"]}/{fname[:-5]}', title, desc)
            + '\n<body class="bg-gray-50 overflow-x-hidden">\n' + ctx["nav_html"](NAV_KEY) + hero
            + body + "\n" + ctx["footer_html"]() + "\n</body>\n</html>")


def _doc_page(ctx, d):
    site = ctx["SITE_URL"]
    fname = d["file"]
    url = f"{site}/{fname[:-5]}"
    hub_url = f"{site}/{HUB_FILE[:-5]}"
    t = d["t"]
    title, desc = _fr(_per("title", t)), _fr(_per("desc", t))
    hero = _hero(HUB_FILE, U["back_hub"], U["kicker_doc"], _per("h1", t), _per("sub", t))
    per = {}
    for lg in LANGS:
        f = _f(lg)
        crumbs = [(U["home"][lg], site + "/"), (U["hub_name"][lg], hub_url), (t[lg]["h1"], url)]
        per[lg] = (f'<p class="pp-short">{f(t[lg]["short"])}</p>' + _facts(t[lg], lg) + _secs(t[lg], lg)
                   + f'<section class="pp-sec pp-faq"><h2>{f(U["faq"][lg])}</h2>{_faq(t[lg], lg)}</section>'
                   + _src(lg, d["sources"])
                   + _ld(site, lg, url, title[lg], desc[lg], crumbs, t[lg]["faq"]))
    crumb = (f'<p class="pp-crumb"><a href="{HUB_FILE}">{tx(U["hub_name"])}</a> › {tx(_per("short_name", t))}</p>')
    body = ('<main class="pp-main">' + crumb + group_block(per)
            + f'<h2 class="pp-h2">{tx(U["other"])}</h2>' + _rel(fname) + "</main>")
    return _page(ctx, fname, title, desc, hero, body)


def _hub_page(ctx):
    site = ctx["SITE_URL"]
    url = f"{site}/{HUB_FILE[:-5]}"
    t = HUB
    title, desc = _fr(_per("title", t)), _fr(_per("desc", t))
    hero = _hero("./", U["back_home"], U["kicker_hub"], _per("h1", t), _per("sub", t))
    cards = "".join(
        f'<a class="pp-dc" href="{d["file"]}"><span class="ic">{ICONS[d["icon"]]}</span>'
        + tx(_per("short_name", d["t"]), "span", "t") + tx(_per("card", d["t"]), "span", "d")
        + tx(_per("meta", d["t"]), "span", "m") + "</a>" for d in DOCS)
    files = {d["key"]: d["file"] for d in DOCS}
    per = {}
    for lg in LANGS:
        f = _f(lg)
        need = "".join(
            f'<li><span class="q">{f(q)}</span><span class="a"><a href="{files[k]}">{f(a)}</a></span></li>'
            for q, a, k in t[lg]["need"])
        offices = "".join(
            f'<div class="pp-o"><b translate="no">{esc(o["name"])}'
            + (f'<span class="hq">{esc(U["hq"][lg])}</span>' if o.get("hq") else "") + "</b>"
            f'<span translate="no">{esc(o["addr"])}</span><br>'
            + " / ".join(f'<a href="tel:+597{p.replace(" ", "")}" translate="no">{p}</a>' for p in o["tel"])
            + "</div>" for o in OFFICES)
        crumbs = [(U["home"][lg], site + "/"), (t[lg]["h1"], url)]
        per[lg] = (f'<p class="pp-short">{f(t[lg]["short"])}</p>'
                   + f'<section class="pp-sec"><h2>{f(t[lg]["need_h"])}</h2><ul class="pp-need">{need}</ul></section>'
                   + f'<section class="pp-sec"><h2>{f(t[lg]["off_h"])}</h2>{_blocks(t[lg]["off_intro"], f)}'
                   + f'<div class="pp-off">{offices}</div>{_blocks(t[lg]["off_after"], f)}</section>'
                   + _secs(t[lg], lg)
                   + f'<section class="pp-sec pp-faq"><h2>{f(U["faq"][lg])}</h2>{_faq(t[lg], lg)}</section>'
                   + _src(lg, t["sources"])
                   + _ld(site, lg, url, title[lg], desc[lg], crumbs, t[lg]["faq"]))
    body = ('<main class="pp-main"><div class="pp-docs">' + cards + "</div>" + group_block(per) + "</main>")
    return _page(ctx, HUB_FILE, title, desc, hero, body)


def build_papers_pages(ctx):
    pages = {HUB_FILE: _hub_page(ctx)}
    for d in DOCS:
        pages[d["file"]] = _doc_page(ctx, d)
    return pages


def papers_index():
    """For generate.py: (file, English title, search keywords) per page, hub first."""
    out = [(HUB_FILE, HUB["en"]["title"], HUB["kw"])]
    out += [(d["file"], d["t"]["en"]["title"], d["kw"]) for d in DOCS]
    return out


def papers_llms():
    """For llms.txt: (clean path, label, one line)."""
    out = [("/" + HUB_FILE[:-5], HUB["en"]["h1"], HUB["en"]["llms"])]
    out += [("/" + d["file"][:-5], d["t"]["en"]["h1"], d["t"]["en"]["llms"]) for d in DOCS]
    return out
