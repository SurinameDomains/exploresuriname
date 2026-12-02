"""Tax-deadline calendar feed: data/belasting-deadlines.ics

Kept on Explore after the business tools moved to surinamebusiness.com (Oct 2026):
people subscribed to this feed from the old Tax deadlines page, and a calendar
subscription cannot be redirected on GitHub Pages. Split out of business_pages.py
on 2 Dec 2026; the functions below are copied unchanged from it.

Reads data/business_rules.json (deadline rules), data/holidays.json and
data/biz_holidays_extra.json. No network. Called from generate.py.
"""
import datetime as _dt
import json as _json
from pathlib import Path as _Path

_ROOT = _Path(__file__).resolve().parent
_SR = _dt.timezone(_dt.timedelta(hours=-3))

ICS_PATH = "data/belasting-deadlines.ics"   # calendar feed; root-absolute links so /nl/ and /es/ work


def _load(name, default):
    try:
        return _json.loads((_ROOT / name).read_text(encoding="utf-8"))
    except Exception:
        return default


def _holidays_table():
    H = {"dates": {}, "names": {}, "complete": {}, "incomplete": {}}
    base = _load("data/holidays.json", {"year": 0, "public": []})
    if base.get("year"):
        H["complete"][str(base["year"])] = True
    for h in base.get("public", []):
        H["dates"][h["date"]] = 1
        H["names"][h["date"]] = h.get("name_nl", "")
    extra = _load("data/biz_holidays_extra.json", {"years": {}})
    for y, v in extra.get("years", {}).items():
        if y in H["complete"]:
            continue
        if v.get("incomplete"):
            H["incomplete"][y] = v.get("missing_note", "")
        else:
            H["complete"][y] = True
        for h in v.get("public", []):
            H["dates"][h["date"]] = 1
            H["names"][h["date"]] = h.get("name_nl", "")
    return H


def _is_workday(d, H):
    return d.weekday() < 5 and d.isoformat() not in H["dates"]


def _nth_workday(y, m, n, H):
    d = _dt.date(y, m, 1)
    c = 0
    while True:
        if _is_workday(d, H):
            c += 1
            if c == n:
                return d
        d += _dt.timedelta(days=1)


def _wage_tax_due(y, m, rule, H):
    """Earliest of: the nth working day (Wet LB art. 20) and the last day of the
    Belastingdienst portal window (26th - 10th). Showing the later date could make
    someone miss the portal window, so the earlier one is the deadline we show."""
    nth = _nth_workday(y, m, rule["n"], H)
    cap = _dt.date(y, m, rule["portal_last_day"]) if rule.get("portal_last_day") else None
    if nth is None:
        return cap
    return min(nth, cap) if cap else nth


def _coverage(d, H):
    y = str(d.year)
    return "complete" if y in H["complete"] else ("incomplete" if y in H["incomplete"] else "unknown")


def monthly_deadlines(year, month, R, H):
    ny, nm = (year + 1, 1) if month == 12 else (year, month + 1)
    dl = R["deadlines"]
    return {"btw": _dt.date(ny, nm, dl["btw"]["day"] - 1),
            "wage_tax": _wage_tax_due(ny, nm, dl["wage_tax"], H),
            "apf": _dt.date(ny, nm, dl["apf"]["day"]),
            "coverage": _coverage(_dt.date(ny, nm, 1), H)}


def upcoming_deadlines(R, H, start, months=13):
    """All deadlines from `start` for the next `months` months, sorted."""
    out = []
    y, m = start.year, start.month
    # obligations for the previous month fall due this month
    py, pm = (y - 1, 12) if m == 1 else (y, m - 1)
    for i in range(months):
        yy, mm = py + (pm - 1 + i) // 12, (pm - 1 + i) % 12 + 1
        d = monthly_deadlines(yy, mm, R, H)
        period = f"{yy}-{mm:02d}"
        out.append({"date": d["btw"], "kind": "btw", "period": period, "coverage": "complete"})
        out.append({"date": d["wage_tax"], "kind": "wage_tax", "period": period, "coverage": d["coverage"]})
        out.append({"date": d["apf"], "kind": "apf", "period": period, "coverage": "complete"})
    ib = R["deadlines"]["ib"]
    for yy in (start.year, start.year + 1):
        for kind, md in [("ib_prov", ib["provisional"]), ("ib_final", ib["final"])] + \
                        [("ib_inst", x) for x in ib["installments"]]:
            out.append({"date": _dt.date(yy, int(md[:2]), int(md[3:])), "kind": kind, "period": str(yy), "coverage": "complete"})
    out = [o for o in out if o["date"] >= start]
    out.sort(key=lambda o: (o["date"], o["kind"]))
    seen, res = set(), []
    for o in out:
        k = (o["date"], o["kind"])
        if k not in seen:
            seen.add(k)
            res.append(o)
    return res


_DL_LABEL = {  # calendar feed is Dutch-first (local audience), with English in the description
    "btw": ("BTW-aangifte en betaling", "BTW-aangifte en betaling over {p} / BTW return and payment for {pe}"),
    "wage_tax": ("Loonbelasting en AOV aangifte", "Aangifte en afdracht loonbelasting en AOV over {p} (portaal: 26ste t/m 10de; wet: 7e werkdag, de vroegste geldt) / Wage tax and AOV return for {pe} (portal window 26th to 10th; law: 7th working day, whichever is first)"),
    "apf": ("APF pensioenpremie", "Afdracht APF pensioenpremie over {p} / APF pension premium for {pe}"),
    "ib_prov": ("Inkomstenbelasting: voorlopige aangifte", "Voorlopige aangifte inkomstenbelasting {p} / Provisional income tax return {p}"),
    "ib_final": ("Inkomstenbelasting: definitieve aangifte", "Definitieve aangifte inkomstenbelasting over {p0} / Final income tax return for {p0}"),
    "ib_inst": ("Inkomstenbelasting: termijn voorlopige aanslag", "Betaaltermijn voorlopige aanslag inkomstenbelasting {p} / Provisional income tax instalment {p}"),
}


_NL_MONTHS = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september",
              "oktober", "november", "december"]


_EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
              "October", "November", "December"]


_DL_TOOL = {"btw": "btw-calculator", "wage_tax": "salary-calculator", "apf": "salary-calculator",
            "ib_prov": "income-tax-calculator", "ib_final": "income-tax-calculator",
            "ib_inst": "income-tax-calculator"}


def build_ics(R, H, site_url, start):
    """RFC 5545 all-day events. Stable UIDs so calendar apps update, not duplicate."""
    def esc(t):
        return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")

    def fold(line):
        out, b = [], line.encode("utf-8")
        while len(b) > 73:
            cut = 73
            while (b[cut] & 0xC0) == 0x80:
                cut -= 1
            out.append(b[:cut].decode("utf-8"))
            b = b[cut:]
        out.append(b.decode("utf-8"))
        return "\r\n ".join(out)

    stamp = start.strftime("%Y%m%dT000000Z")  # per-day stamp: no git churn on every 15-min build
    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//ExploreSuriname//Business deadlines//EN",
         "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Suriname tax deadlines (ExploreSuriname)",
         "X-WR-TIMEZONE:America/Paramaribo", "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    for o in upcoming_deadlines(R, H, start, months=14):
        short, long_ = _DL_LABEL[o["kind"]]
        p = o["period"]
        if len(p) == 7:
            per = f"{_NL_MONTHS[int(p[5:7]) - 1]} {p[:4]}"
            per_en = f"{_EN_MONTHS[int(p[5:7]) - 1]} {p[:4]}"
        else:
            per = per_en = p
        prev = str(int(p) - 1) if len(p) == 4 else p
        summary = short
        desc = long_.format(p=per, pe=per_en, p0=prev)
        if o["coverage"] != "complete":
            desc += (". Datum berekend met de feestdagen die nu bekend zijn / date based on the public holidays known today")
        desc += f". {site_url}/{_DL_TOOL[o['kind']]}"
        d = o["date"]
        L += ["BEGIN:VEVENT", f"UID:{o['kind']}-{p}-{d:%Y%m%d}@exploresuriname.com", f"DTSTAMP:{stamp}",
              f"DTSTART;VALUE=DATE:{d:%Y%m%d}", f"DTEND;VALUE=DATE:{(d + _dt.timedelta(days=1)):%Y%m%d}",
              fold("SUMMARY:" + esc(summary)), fold("DESCRIPTION:" + esc(desc)),
              f"URL:{site_url}/tax-deadlines", "TRANSP:TRANSPARENT",
              "BEGIN:VALARM", "ACTION:DISPLAY", fold("DESCRIPTION:" + esc(summary)), "TRIGGER:-P2D", "END:VALARM",
              "END:VEVENT"]
    L.append("END:VCALENDAR")
    return "\r\n".join(L) + "\r\n"


def build_tax_calendar(site_url):
    """Return {path: content} for the .ics feed, or {} on any error (the previous
    file in data/ then stays live, as before)."""
    try:
        R = _load("data/business_rules.json", {})
        H = _holidays_table()
        today = _dt.datetime.now(_SR).date()
        return {ICS_PATH: build_ics(R, H, site_url, today)}
    except Exception as e:  # noqa: BLE001
        print(f"  ERROR {ICS_PATH} skipped (previous version kept): {type(e).__name__}: {e}")
        return {}
