# -*- coding: utf-8 -*-
"""Bygger de faste SEO-sider: bysider på Fyn (/bilpleje/{by}/) og guides (/guide/...).

Kør fra repoets rod:  python3 seo-kilde/byg_sider.py
Teksterne ligger i byer.py og guides.py. Siderne er almindelig HTML, så Google
kan læse al teksten med det samme. Listen over bilplejere bygges også ind i
HTML'en (fra databasen ved byg), og js/by-side.js genopfrisker den i browseren.
"""
import datetime, hashlib, json, os, html, math, re, shutil, subprocess, urllib.request
from byer import BYER, FYN_BYER_ORDEN, ANDRE_BYER_ORDEN, OMDIRIGERINGER, PROFIL_FLYT
from guides import GUIDES
from ydelsessider import YDELSESSIDER
import figurer

ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMÆNE = "https://findbilplejere.dk"
OPDATERET = "2026-11-26"  # pladsholder; byg_sitemap() sætter de rigtige datoer ind
DATOER = os.path.join(ROD, "seo-kilde", "sidedatoer.json")

HEAD_START = """<!DOCTYPE html>
<html lang="da">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- Google tag (gtag.js) -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {ad_storage: 'denied', analytics_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', wait_for_update: 500});
  gtag('js', new Date());
  gtag('config', 'AW-18378049298');
  gtag('config', 'G-KTK6266STG');
</script>
<script src="/js/samtykke.js"></script>
<script src="/js/kilde.js"></script>
"""

HEAD_FÆLLES = """<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="512x512" href="/favicon-512.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/css/fonts.css">
<link rel="stylesheet" href="/css/style.css">
"""

NAV = """<nav>
  <a class="skip-link" href="#indhold">Spring til indhold</a>
  <div class="wrap">
    <a href="/" class="logo"><span class="logo-prefix">find</span>bilplejere<span class="logo-suffix">.dk</span></a>
    <div class="nav-links">
      <a href="/#search">Find en bilplejer</a>
      <a href="/behandlinger/">Behandlinger</a>
      <a href="/guide/">Guides</a>
      <a href="/#shops">For bilplejere</a>
    </div>
    <a href="/#search" class="nav-cta">Find bilplejer</a>
  </div>
</nav>
<span id="indhold" tabindex="-1"></span>
"""

FOOTER = """<footer>
  <a href="/privatlivspolitik.html">Privatlivspolitik</a> · <a href="/guide/">Guides</a> · <a href="/behandlinger/">Behandlinger forklaret</a> · <a href="/bilpleje/odense/">Bilpleje i Odense</a> · <a href="/leasing/">Aflevering af leasingbil</a> · FindBilplejere.dk v/ Daniel · <a href="mailto:kontakt@findbilplejere.dk">kontakt@findbilplejere.dk</a>
</footer>
"""

BY_SCRIPTS = """<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js"></script>
<script src="/js/geo.js"></script>
<script src="/js/profil-niveau.js"></script>
<script src="/js/by-side.js"></script>
"""


def esc(t):
    return html.escape(t, quote=True)


def jsonld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=1) + "\n</script>\n"


def brødkrummer(items):
    """items: [(navn, url eller None)]"""
    schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMÆNE + (u or "")}
            for i, (n, u) in enumerate(items) if u
        ],
    }
    dele = []
    for n, u in items:
        dele.append(f'<a href="{u}">{esc(n)}</a>' if u and u != items[-1][1] else esc(n))
    synlig = '<span class="sep">/</span>'.join(dele)
    return schema, f'<div class="breadcrumb" id="breadcrumb">{synlig}</div>'


def faq_html(faq):
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
        ],
    }
    items = "\n".join(
        f'    <details class="faq-item">\n      <summary>{esc(q)}</summary>\n      <p>{esc(a)}</p>\n    </details>'
        for q, a in faq
    )
    return schema, f'<div class="faq-list">\n{items}\n    </div>'


SUFFIKS = " | FindBilplejere"


def fuld_titel(titel):
    """Ens suffiks på alle titler og maks 60 tegn (Martins gennemgang, T11)."""
    titel = re.sub(r"\s*\|\s*FindBilplejere(\.dk)?\s*$", "", titel) + SUFFIKS
    if len(titel) > 60:
        print(f"ADVARSEL: titel er {len(titel)} tegn (maks 60):", titel)
    return titel


def head(titel, beskrivelse, url, og_type="website", ekstra="", og_billede="/og-image.png"):
    titel = fuld_titel(titel)
    return (
        HEAD_START
        + f"<title>{esc(titel)}</title>\n"
        + f'<meta name="description" content="{esc(beskrivelse)}" id="metaDescription">\n'
        + f'<link rel="canonical" href="{DOMÆNE}{url}">\n'
        + f'<meta property="og:title" content="{esc(titel.split(" | ")[0])}">\n'
        + f'<meta property="og:description" content="{esc(beskrivelse)}">\n'
        + f'<meta property="og:url" content="{DOMÆNE}{url}">\n'
        + f'<meta property="og:image" content="{DOMÆNE}{og_billede}">\n'
        + f'<meta property="og:type" content="{og_type}">\n'
        + HEAD_FÆLLES
        + ekstra
    )


def skriv(relsti, indhold):
    sti = os.path.join(ROD, relsti)
    os.makedirs(os.path.dirname(sti), exist_ok=True)
    with open(sti, "w", encoding="utf-8") as f:
        f.write(indhold)
    print("skrev", relsti)


def guide_links(slugs):
    out = []
    for s in slugs:
        g = next(g for g in GUIDES if g["slug"] == s)
        out.append(f'<a href="/guide/{s}/">{esc(g["kort"])}</a>')
    return '<div class="related-links">\n      ' + "\n      ".join(out) + "\n    </div>"


def i_navn(b):
    """'i Odense' eller 'på Vestfyn'."""
    return f'{b.get("praep", "i")} {b["navn"]}'


# ---------- Afstand til nærmeste bilplejer (ægte, lokalt indhold pr. by) ----------
SUPABASE_URL = "https://xeosltdpvkcaudiijtge.supabase.co"
SUPABASE_KEY = "sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd"  # offentlig nøgle, samme som js/by-side.js
_POST = None
_BUTIKKER = None


def _slug(t):
    t = (t or "").strip().split(" ")[0].lower().replace("æ", "e").replace("ø", "o").replace("å", "a")
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def geo(by):
    """Samme regel som js/geo.js: første ord, laveste postnummer."""
    global _POST
    if _POST is None:
        _POST = {}
        for p in json.load(open(os.path.join(ROD, "data", "postnumre.json"), encoding="utf-8")):
            k = _slug(p["navn"])
            if k and (k not in _POST or int(p["nr"]) < int(_POST[k]["nr"])):
                _POST[k] = p
    return _POST.get(_slug(by))


def km(a, b):
    la1, la2 = math.radians(a["lat"]), math.radians(b["lat"])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin(math.radians(b["lng"] - a["lng"]) / 2) ** 2
    return round(6371 * 2 * math.atan2(math.sqrt(h), math.sqrt(1 - h)))


STOREBAELT = {"sjaelland": {"lat": 55.326, "lng": 11.089}, "fyn": {"lat": 55.317, "lng": 10.807}}
LILLEBAELT = {"fyn": {"lat": 55.505, "lng": 9.738}, "jylland": {"lat": 55.566, "lng": 9.751}}


def _hav(a, b):
    la1, la2 = math.radians(a["lat"]), math.radians(b["lat"])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin(math.radians(b["lng"] - a["lng"]) / 2) ** 2
    return 6371 * 2 * math.atan2(math.sqrt(h), math.sqrt(1 - h))


def vej_km(a, b):
    """Samme som geoDistanceKm i js/geo.js: via broerne, når landsdelene er forskellige."""
    la, lb = landsdel(a["nr"]), landsdel(b["nr"])
    if la == lb or "bornholm" in (la, lb):
        return round(_hav(a, b))
    p = {la: a, lb: b}
    if "sjaelland" in p and "fyn" in p:
        return round(_hav(p["sjaelland"], STOREBAELT["sjaelland"]) + _hav(STOREBAELT["fyn"], p["fyn"]))
    if "fyn" in p and "jylland" in p:
        return round(_hav(p["fyn"], LILLEBAELT["fyn"]) + _hav(LILLEBAELT["jylland"], p["jylland"]))
    return round(_hav(p["sjaelland"], STOREBAELT["sjaelland"]) + _hav(STOREBAELT["fyn"], LILLEBAELT["fyn"]) + _hav(LILLEBAELT["jylland"], p["jylland"]))


def afstand_tekst(d, fra):
    """Én afstand pr. bilplejer pr. side, altid fra samme punkt (T14)."""
    return f"under 3 km fra {fra}" if d < 3 else f"ca. {d} km fra {fra}"


def side_fra(key):
    """Referencepunktet for afstande på en byside: byens centrum, eller områdets midte."""
    b = BYER[key]
    if b.get("praep") == "på":
        g = geo(b.get("origin", key))
        return g["navn"].split(" ")[0] if g else b["navn"]
    return "centrum"


def landsdel(nr):
    n = int(nr)
    if 3700 <= n <= 3799: return "bornholm"
    if n < 5000: return "sjaelland"
    if n < 6000: return "fyn"
    return "jylland"


def butikker():
    """Alle godkendte bilplejere med kendt by, hentet ved byg."""
    global _BUTIKKER
    if _BUTIKKER is None:
        req = urllib.request.Request(
            SUPABASE_URL + "/rest/v1/shops?select=*&godkendt=eq.true&order=name",
            headers={"apikey": SUPABASE_KEY, "Authorization": "Bearer " + SUPABASE_KEY})
        try:
            alle = json.load(urllib.request.urlopen(req, timeout=20))
        except Exception as e:
            print("ADVARSEL: kunne ikke hente bilplejere, springer afstandstabeller over:", e)
            alle = []
        _BUTIKKER = []
        for s in alle:
            g = geo(s["city"])
            if g:
                _BUTIKKER.append({**s, "_geo": g})
    return _BUTIKKER


def afstand_tabel(b):
    byer = b.get("afstand_fra")
    alle = butikker()
    if not byer or not alle or b.get("praep") != "på":
        return ""
    rækker = []
    for by in byer:
        g = geo(by)
        if not g:
            print("ADVARSEL: ukendt by i afstand_fra:", by)
            continue
        # Kun bilplejere på samme landsdel (luftlinje over vandet giver forkerte afstande).
        samme = [s for s in alle if landsdel(s["_geo"]["nr"]) == landsdel(g["nr"])]
        nærmeste = sorted(samme, key=lambda s: km(g, s["_geo"]))[:2]
        celler = []
        for s in nærmeste:
            navn = esc(s["name"])
            if s.get("profile_url"):
                navn = f'<a href="/{esc(s["profile_url"])}">{navn}</a>'
            mobil = ", kommer ud til dig" if any("mobil" in str(x).lower() for x in (s.get("services") or [])) else ""
            celler.append(f'{navn} ({esc(s["city"])}{mobil})')
        rækker.append(f"        <tr><th>{esc(by)}</th><td>{'<br>'.join(celler)}</td></tr>")
    return (
        f"    <h2>Nærmeste bilplejere fra hver by {esc(i_navn(b))}</h2>\n"
        '    <div class="seo-text">\n'
        '      <table class="afstand-tabel">\n        <thead><tr><th>Bor du i</th><th>Nærmeste bilplejere</th></tr></thead>\n'
        + "\n".join(rækker)
        + f"\n      </table>\n      <p class=\"seo-note\">Ud fra bilplejerne på FindBilplejere.dk.</p>\n"
        "    </div>\n\n"
    )


def by_links(udelad):
    out = [
        f'<a href="/bilpleje/{k}/">Bilpleje {esc(i_navn(BYER[k]))}</a>'
        for k in FYN_BYER_ORDEN if k != udelad
    ]
    return '<div class="related-links">\n      ' + "\n      ".join(out) + "\n    </div>"


def side_geo(key):
    return geo(BYER[key].get("origin", key))


def nabo_links(key, antal=5):
    """De nærmeste andre bysider på samme landsdel (kun sider vi selv har)."""
    g = side_geo(key)
    andre = []
    for k in BYER:
        if k == key:
            continue
        gk = side_geo(k)
        if g and gk and landsdel(gk["nr"]) == landsdel(g["nr"]):
            andre.append((km(g, gk), k))
    out = [f'<a href="/bilpleje/{k}/">Bilpleje {esc(i_navn(BYER[k]))}</a>' for _, k in sorted(andre)[:antal]]
    if not out:
        out = ['<a href="/bilpleje/odense/">Bilpleje i Odense</a>', '<a href="/bilpleje/aarhus/">Bilpleje i Aarhus</a>']
    return '<div class="related-links">\n      ' + "\n      ".join(out) + "\n    </div>"


BEDST_MIN_ANTAL, BEDST_MIN_STJERNER, BEDST_KM = 5, 4.0, 40


def bedst_bedoemte(key):
    """Ærlig liste over de bedst bedømte bilplejere tæt på byen, efter Trustpilot."""
    b = BYER[key]
    g = side_geo(key)
    if not g:
        return ""
    kandidater = []
    for s in butikker():
        if not s.get("review_visible") or (s.get("review_source") or "").lower() != "trustpilot":
            continue
        try:
            st, n = float(s.get("review_rating") or 0), int(s.get("review_count") or 0)
        except (TypeError, ValueError):
            continue
        if n < BEDST_MIN_ANTAL or st < BEDST_MIN_STJERNER:
            continue
        if landsdel(s["_geo"]["nr"]) != landsdel(g["nr"]):
            continue
        afst = vej_km(g, s["_geo"])
        if afst > BEDST_KM:
            continue
        kandidater.append((-st, -n, afst, s))
    if not kandidater:
        return ""
    rækker = []
    for i, (_, _, afst, s) in enumerate(sorted(kandidater, key=lambda x: x[:3])[:5], 1):
        navn = esc(s["name"])
        if s.get("profile_url"):
            navn = f'<a href="/{esc(s["profile_url"])}">{navn}</a>'
        st = f'{float(s["review_rating"]):.1f}'.replace(".", ",")
        sted = afstand_tekst(afst, side_fra(key))
        rækker.append(f'        <li><strong>{navn}</strong> ({esc(s["city"])}, {sted}): {st} af 5 stjerner på Trustpilot ud fra {int(s["review_count"])} anmeldelser</li>')
    return (
        f"    <h2>Bedst bedømte bilplejere {esc(i_navn(b))} og omegn</h2>\n"
        '    <div class="seo-text">\n      <ol class="bedst-liste">\n' + "\n".join(rækker) + "\n      </ol>\n"
        f'      <p class="seo-note">Sådan er denne liste lavet: kun bilplejere inden for {BEDST_KM} km med mindst {BEDST_MIN_ANTAL} anmeldelser og mindst {int(BEDST_MIN_STJERNER)} stjerner, sorteret efter stjerner og derefter antal anmeldelser. Ingen kan betale sig til en plads her. Bedømmelserne er hentet fra Trustpilot. Vi kontrollerer ikke selv anmeldelsernes ægthed.</p>\n'
        "    </div>\n\n"
    )


# ---------- Bilplejerlisten i den statiske HTML (T7) ----------
# Samme kort og samme rækkefølge som js/by-side.js og js/main.js, så Google ser
# alle bilplejere uden JavaScript. JS genopfrisker listen i browseren (fx annoncer).
KUN_KOMPLET = ["hero_image_url", "card_image_url", "coverage_areas", "review_rating", "review_count", "review_source"]
PRISNIVEAU = {1: "Budget", 2: "Mellem", 3: "Premium"}
LUP = ('<div class="card-media-fallback"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
       'stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="10" r="6"/><path d="M20 20l-5.5-5.5"/></svg></div>')


def komplet(s):
    return s.get("tier") == "betalt"


def basis(s):
    """Som toBasisView i js/profil-niveau.js: basisprofiler viser ikke billeder, anmeldelser osv."""
    if komplet(s):
        return s
    return {**s, **{k: None for k in KUN_KOMPLET}, "review_visible": False}


def er_mobil(s):
    return any("mobil" in str(x).lower() for x in (s.get("services") or []))


def ydelser_kort(services, maks=3):
    services = services or []
    rest = len(services) - maks
    return ", ".join(services[:maks]) + (f" +{rest} flere" if rest > 0 else "")


def prisniveau_html(level):
    if level not in PRISNIVEAU:
        return ""
    on, off = " ".join(["kr"] * level), " ".join(["kr"] * (3 - level))
    return (f'<span class="price-level" title="Prisniveau: {PRISNIVEAU[level]}"><span class="price-level-on">{on}</span>'
            + (f' <span class="price-level-off">{off}</span>' if off else "") + "</span>")


def fb_billede(src, w):
    """Som fbBillede i js/profil-niveau.js: egne billeder skaleres via Netlify Image CDN."""
    from urllib.parse import quote
    if not src:
        return src
    m = re.match(r"^https?://(?:www\.)?(?:findbilplejere\.dk|bilpleje-dk\.netlify\.app)(/[^?#]*)", src, re.I)
    sti = m.group(1) if m else (re.split(r"[?#]", src)[0] if re.match(r"^/[^/]", src) and not src.startswith("/.netlify/") else None)
    if not sti or not re.search(r"\.(png|jpe?g|webp)$", sti, re.I):
        return src
    return f"/.netlify/images?url={quote(sti, safe='')}&w={w}"


def kort_html(r, afst_txt=None):
    s = basis(r)
    url = "/" + s["profile_url"] if s.get("profile_url") else None
    navn = esc(s["name"])
    billede = s.get("card_image_url") or s.get("hero_image_url")
    dele = ['    <div class="card">']
    if url:
        dele.append(f'      <a class="card-link-overlay" href="{esc(url)}" aria-label="Se profil for {navn}"></a>')
    dele.append(f'      <img class="card-media" src="{esc(fb_billede(billede, 160))}" alt="" width="72" height="72" loading="lazy" decoding="async">' if billede else "      " + LUP)
    dele.append('      <div class="card-body">')
    dele.append(f'        <div class="card-title-row">\n          <div class="card-name">{navn}</div>'
                + (f'\n          <div class="card-distance">{esc(afst_txt)}</div>' if afst_txt else "") + "\n        </div>")
    if s.get("review_rating") and s.get("review_count") and s.get("review_visible") is not False:
        kilde = f' på {esc(s["review_source"])}' if s.get("review_source") else ""
        dele.append(f'        <div class="card-rating"><span class="card-rating-stars" aria-hidden="true">★</span> {s["review_rating"]} '
                    f'<span class="card-rating-count">({s["review_count"]} anmeldelser{kilde})</span></div>')
    dele.append(f'        <div class="card-meta">{esc(s.get("city") or "")} · {esc(ydelser_kort(s.get("services")))}</div>')
    tags = []
    if s.get("kun_erhverv"):
        tags.append('<span class="pill erhverv">Kun erhverv</span>')
    if er_mobil(s):
        tags.append('<span class="pill mobil">Kommer ud til dig</span>')
    if s.get("verificeret"):
        tags.append('<span class="pill verified">Verificeret</span>')
    if s.get("price_level") in PRISNIVEAU:
        tags.append(f'<span class="pill">{prisniveau_html(s["price_level"])} {PRISNIVEAU[s["price_level"]]}</span>')
    dele.append('        <div class="card-tags">' + "".join(tags) + "</div>")
    knapper = []
    if url:
        knapper.append(f'<a class="card-see-more" href="{esc(url)}">Se mere</a>')
    tlf = re.sub(r"\s", "", s.get("phone") or "")
    if tlf:
        knapper.append(f'<a class="card-call" href="tel:{esc(tlf)}" onclick="trackContact({esc(json.dumps(s["name"]))}, \'phone\')">Ring</a>')
    if knapper:
        dele.append('        <div class="card-actions">' + "".join(knapper) + '</div>')
    dele.append("      </div>\n    </div>")
    return "\n".join(dele)


def byliste(key, maks=12):
    """De nærmeste bilplejere, sorteret som i js/by-side.js. Returnerer (html, ItemList-schema)."""
    b = BYER[key]
    g = geo(b.get("origin", key))
    fra = side_fra(key)
    rækker = []
    for s in butikker():
        d = vej_km(g, s["_geo"]) if g else None
        rækker.append((d, s))
    rækker.sort(key=lambda x: ((x[0] if x[0] is not None else 10**6) - (10 if komplet(x[1]) else 0), x[1]["name"]))
    valgt = rækker[:maks]
    if not valgt:
        return '<p class="intro">Ingen bilplejere fundet endnu.</p>', None
    kort = "\n".join(kort_html(s, afstand_tekst(d, fra) if d is not None else None) for d, s in valgt)
    schema = {
        "@context": "https://schema.org", "@type": "ItemList", "name": f"Bilplejere {i_navn(b)}",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["name"], "url": DOMÆNE + "/" + s["profile_url"]}
                            for i, (_, s) in enumerate(valgt) if s.get("profile_url")],
    }
    return f'<div class="results">\n{kort}\n    </div>', schema


# ---------- Kort svar øverst på bysiden (til ChatGPT og anden AI-søgning) ----------
# AI-assistenter citerer helst en side, der svarer direkte på spørgsmålet
# ("find en bilplejer i Odense") i én klar sætning. Samme rækkefølge som listen.
KORT_SVAR_ANTAL = 5
KORT_SVAR_KM = 40


def kort_svar(key):
    b = BYER[key]
    g = geo(b.get("origin", key))
    fra = side_fra(key)
    rækker = []
    for s in butikker():
        d = vej_km(g, s["_geo"]) if g else None
        rækker.append((d, s))
    rækker.sort(key=lambda x: ((x[0] if x[0] is not None else 10**6) - (10 if komplet(x[1]) else 0), x[1]["name"]))
    nære = [(d, s) for d, s in rækker if d is not None and d <= KORT_SVAR_KM]
    valgt = (nære or rækker[:3])[:KORT_SVAR_ANTAL]
    if not valgt:
        return ""
    dele = []
    for d, r in valgt:
        s = basis(r)
        navn = esc(s["name"])
        if s.get("profile_url"):
            navn = f'<a href="/{esc(s["profile_url"])}">{navn}</a>'
        info = [esc(s.get("city") or "")]
        if d is not None:
            info.append(esc(afstand_tekst(d, fra)))
        if s.get("review_rating") and s.get("review_count") and s.get("review_visible") is not False:
            st = str(s["review_rating"]).replace(".", ",")
            kilde = f' på {esc(s["review_source"])}' if s.get("review_source") else ""
            info.append(f'{st} af 5 stjerner{kilde}')
        ydelser = ", ".join((s.get("services") or [])[:3])
        if ydelser:
            info.append(esc(ydelser.lower()))
        dele.append(f"<li><strong>{navn}</strong> ({', '.join(x for x in info if x)})</li>")
    intro = (f"Skal du finde en bilplejer {esc(i_navn(b))}? De nærmeste bilplejere på FindBilplejere.dk er:"
             if nære else
             f"Der er endnu ingen bilplejer helt tæt på {esc(b['navn'])} på FindBilplejere.dk. De nærmeste er:")
    return (
        '    <div class="kort-svar">\n'
        f'      <h2>Kort fortalt: bilplejere {esc(i_navn(b))}</h2>\n'
        f'      <p>{intro}</p>\n'
        '      <ul>\n        ' + "\n        ".join(dele) + '\n      </ul>\n'
        '      <p>Klik på en bilplejer for at se alle ydelser og kontakte dem direkte på telefon, mail eller hjemmeside. '
        'Det er gratis at bruge FindBilplejere.dk, og der er ingen mellemled.</p>\n'
        '    </div>\n\n'
    )


def byg_forside_liste():
    """Alle bilplejere i forsidens liste (#resultsGrid), som js/main.js viser dem uden søgning."""
    alle = sorted(butikker(), key=lambda s: (not komplet(s), s["name"].lower()))
    if not alle:
        return
    sti = os.path.join(ROD, "index.html")
    tekst = open(sti, encoding="utf-8").read()
    start, slut = "<!--LISTE-START-->", "<!--LISTE-SLUT-->"
    if start not in tekst:
        tekst = tekst.replace('<div class="results" id="resultsGrid"></div>',
                              f'<div class="results" id="resultsGrid">{start}{slut}</div>', 1)
    kort = "\n".join(kort_html(s) for s in alle)
    tekst = tekst[:tekst.index(start) + len(start)] + "\n" + kort + "\n" + tekst[tekst.index(slut):]
    open(sti, "w", encoding="utf-8").write(tekst)
    print("skrev forsidens liste med", len(alle), "bilplejere")


def byg_forside_byer():
    """Lille liste nederst på forsiden med links til alle faste bysider, delt efter landsdel.
    Forsiden er sitets stærkeste side, så links herfra hjælper bysiderne i Google.
    Nye bysider kommer automatisk med ved næste byg."""
    grupper = {"fyn": [], "jylland": [], "sjaelland": [], "bornholm": []}
    for k in FYN_BYER_ORDEN + ANDRE_BYER_ORDEN:
        g = side_geo(k)
        grupper[landsdel(g["nr"]) if g else "jylland"].append(k)
    navne = {"fyn": "Fyn", "jylland": "Jylland", "sjaelland": "Sjælland", "bornholm": "Bornholm"}
    blokke = []
    for ld, keys in grupper.items():
        if not keys:
            continue
        keys.sort(key=lambda k: BYER[k]["navn"].replace("Aa", "Å").translate(str.maketrans("ÆØÅ", "{|}")))  # dansk rækkefølge
        links = "".join(f'<li><a href="/bilpleje/{k}/">Bilpleje {esc(i_navn(BYER[k]))}</a></li>' for k in keys)
        blokke.append(f'<div class="byer-gruppe"><h3>{navne[ld]}</h3><ul>{links}</ul></div>')
    # Søgesiderne pr. behandling (fx rengøring af bil på Fyn) får også et link herfra,
    # så Google finder dem hurtigere.
    ydelse_links = "".join(f'<li><a href="{ydelse_url(y)}">{esc(y["kort"])} {esc(y["praep"])} {esc(y["omraade_navn"])}</a></li>'
                           for y in YDELSESSIDER)
    if ydelse_links:
        blokke.insert(0, f'<div class="byer-gruppe"><h3>Efter behandling</h3><ul>{ydelse_links}</ul></div>')
    html_ = "\n" + "\n".join(blokke) + "\n"
    sti = os.path.join(ROD, "index.html")
    tekst = open(sti, encoding="utf-8").read()
    start, slut = "<!--BYER-START-->", "<!--BYER-SLUT-->"
    if start not in tekst:
        print("forsiden mangler <!--BYER-START--> – springer bylisten over")
        return
    tekst = tekst[:tekst.index(start) + len(start)] + html_ + tekst[tekst.index(slut):]
    open(sti, "w", encoding="utf-8").write(tekst)
    print("skrev forsidens byliste med", sum(len(v) for v in grupper.values()), "bysider")


def byg_by(key):
    b = BYER[key]
    url = f"/bilpleje/{key}/"
    krumme_schema, krumme = brødkrummer([("Forside", "/"), (f"Bilpleje {i_navn(b)}", url)])
    faq_schema, faq = faq_html(b["faq"])
    liste_html, liste_schema = byliste(key)
    sektioner = ""
    for overskrift, afsnit in b["sektioner"]:
        sektioner += f"    <h2>{esc(overskrift)}</h2>\n    <div class=\"seo-text\">\n{afsnit}\n    </div>\n\n"

    side = (
        head(b.get("titel_kort") or f"Bilpleje {i_navn(b)} – rengøring af bil", b["beskrivelse"], url,
             ekstra=jsonld(faq_schema) + jsonld(krumme_schema) + (jsonld(liste_schema) if liste_schema else ""))
        + "</head>\n<body>\n\n" + NAV + "\n"
        + '<section class="seo-page">\n  <div class="wrap">\n    ' + krumme + "\n\n"
        + f"    <h1>{esc(b['h1'])}</h1>\n"
        + f"    <p class=\"intro\">{b['intro']}</p>\n\n"
        + kort_svar(key)
        + f'    <div id="cityContent" data-static data-city="{b.get('origin', key)}" data-fra="{esc(side_fra(key))}">\n    {liste_html}\n    </div>\n'
        + f'    <p class="seo-note"><strong>Sådan sorterer vi:</strong> Listen viser bilplejere nærmest {esc(b["navn"])}, sorteret efter afstand fra {esc(side_fra(key))}. Bilplejere med komplet profil får et lille forspring i rækkefølgen, og bilplejere mærket "Annonce" er fremhævet øverst. Bedømmelser er hentet fra Trustpilot. Vi kontrollerer ikke selv anmeldelsernes ægthed. Klik på en bilplejer for at se ydelser og kontakte dem direkte.</p>\n\n'
        + afstand_tabel(b)
        + bedst_bedoemte(key)
        + sektioner
        + f"    <h2>Ofte stillede spørgsmål om bilpleje og rengøring af bil {esc(i_navn(b))}</h2>\n    {faq}\n\n"
        + "    <h2>Gode råd før du bestiller</h2>\n    " + guide_links(b.get("guides", [g["slug"] for g in GUIDES][:3])) + "\n\n"
        + (("    <h2>Find efter behandling</h2>\n    " + ydelse_links() + "\n\n") if key in FYN_BYER_ORDEN else "")
        + (("    <h2>Bilpleje og rengøring af bil i andre byer på Fyn</h2>\n    " + by_links(key)) if key in FYN_BYER_ORDEN
           else ("    <h2>Bilpleje i nærheden</h2>\n    " + nabo_links(key)))
        + "\n\n"
        + f'    <p class="seo-cta">Er du bilplejer {esc(i_navn(b))}? <a href="/#shops">Bliv listet gratis på FindBilplejere.dk</a>.</p>\n'
        + "  </div>\n</section>\n\n" + FOOTER + "\n" + BY_SCRIPTS + "\n</body>\n</html>\n"
    )
    skriv(f"bilpleje/{key}/index.html", side)


# ---------- Sider til én købs-søgning: én ydelse i ét område ----------
def _har(s, ord_):
    ydelser = " ".join(str(x) for x in (s.get("services") or [])).lower()
    return any(o in ydelser for o in ord_)


def _profil_link(s):
    navn = esc(s["name"])
    return f'<a href="/{esc(s["profile_url"])}">{navn}</a>' if s.get("profile_url") else navn


def _sproglig_liste(navne):
    return navne[0] if len(navne) == 1 else ", ".join(navne[:-1]) + " og " + navne[-1]


def ydelse_url(y):
    return f"/{y['slug']}/{y.get('by') or y['omraade']}/"


def ydelse_links(udelad=None):
    """Links mellem søgesiderne (og fra Fyns bysider), så Google finder dem."""
    out = [f'<a href="{ydelse_url(y)}">{esc(y["h1"])}</a>' for y in YDELSESSIDER if ydelse_url(y) != udelad]
    return '<div class="related-links">\n      ' + "\n      ".join(out) + "\n    </div>"


def byg_ydelse(y):
    url = ydelse_url(y)
    navn_omr = f"{y['praep']} {y['omraade_navn']}"
    def i_omraade(s):
        if y.get("by"):  # én byside: bilplejere hvis profil ligger under den by
            return (s.get("profile_url") or "").split("/")[1:2] == [y["by"]]
        return landsdel(s["_geo"]["nr"]) == y["omraade"]
    valgt = sorted([s for s in butikker() if i_omraade(s) and (not y["kraever"] or _har(s, y["kraever"])) and not s.get("kun_erhverv")],
                   key=lambda s: (not komplet(s), -(basis(s).get("review_count") or 0), s["name"].lower()))
    if not valgt:
        print("ingen bilplejere til", url, "– springer over")
        return None
    krumme_schema, krumme = brødkrummer([("Forside", "/"), (f"{y['kort']} {navn_omr}", url)])

    # Kort svar øverst (til Google og AI-søgning)
    punkter = []
    for r in valgt[:5]:
        s = basis(r)
        info = [esc(s.get("city") or "")]
        if s.get("review_rating") and s.get("review_count") and s.get("review_visible") is not False:
            info.append(f'{str(s["review_rating"]).replace(".", ",")} af 5 stjerner på {esc(s.get("review_source") or "Trustpilot")}')
        if er_mobil(s):
            info.append("kommer ud til dig")
        punkter.append(f"<li><strong>{_profil_link(s)}</strong> ({', '.join(x for x in info if x)})</li>")
    kort_svar_html = (
        '    <div class="kort-svar">\n'
        f'      <h2>Kort fortalt: {esc(y["kort"].lower())} {esc(navn_omr)}</h2>\n'
        f'      <p>{len(valgt)} bilplejere {esc(navn_omr)} på FindBilplejere.dk laver {esc(y["kort"].lower())}. Blandt dem er:</p>\n'
        '      <ul>\n        ' + "\n        ".join(punkter) + '\n      </ul>\n'
        '      <p>Klik på en bilplejer for at se alle ydelser og kontakte dem direkte.</p>\n    </div>\n\n')

    # Hvem laver hvad
    hoved = "".join(f"<th>{esc(k)}</th>" for k, _ in y["kolonner"])
    rækker = []
    for s in valgt:
        celler = "".join(f'<td>{"✓" if _har(s, ord_) else "–"}</td>' for _, ord_ in y["kolonner"])
        rækker.append(f"        <tr><th>{_profil_link(s)}<br><span class=\"seo-note\">{esc(s.get('city') or '')}</span></th>{celler}</tr>")
    tabel = (
        f"    <h2>Hvem laver hvad {esc(navn_omr)}?</h2>\n"
        '    <div class="seo-text" style="max-width:none; overflow-x:auto">\n'
        f'      <table class="afstand-tabel ydelse-tabel">\n        <thead><tr><th>Bilplejer</th>{hoved}</tr></thead>\n'
        + "\n".join(rækker)
        + '\n      </table>\n      <p class="seo-note">Ud fra de ydelser, bilplejerne selv har oplyst på FindBilplejere.dk.</p>\n    </div>\n\n')

    # Fordelt på bysider
    pr_by = {}
    for s in valgt:
        mappe = (s.get("profile_url") or "").split("/")[1:2]
        if mappe and mappe[0] in BYER:
            pr_by.setdefault(mappe[0], []).append(_profil_link(s))
    by_html = "".join(
        f'      <li><a href="/bilpleje/{k}/">{esc(BYER[k]["navn"])} og omegn</a>: {_sproglig_liste(v)}</li>\n'
        for k, v in sorted(pr_by.items(), key=lambda kv: -len(kv[1])))
    by_sektion = (f"    <h2>{esc(y['kort'])} i din del af {esc(y['omraade_navn'])}</h2>\n"
                  f'    <div class="seo-text">\n      <ul>\n{by_html}      </ul>\n    </div>\n\n') if by_html else ""

    # FAQ med svar ud fra de rigtige bilplejere
    mobil = [f'{s["name"]} ({s.get("city") or ""})' for s in valgt if er_mobil(s)]

    def udfyld(tekst):
        def har(m):
            navne = [s["name"] for s in valgt if _har(s, [m.group(1)])]
            return _sproglig_liste(navne) if navne else "Ingen af bilplejerne her"
        tekst = re.sub(r"\{har:([^}]+)\}", har, tekst)
        return tekst.replace("{mobil}", (
            f"Ja. {_sproglig_liste(mobil)} kommer ud til dig. De andre bilplejere tager imod bilen på deres adresse." if mobil
            else "De fleste bilplejere tager imod bilen på deres adresse. Spørg bilplejeren, om de kan komme ud til dig."))
    faq_liste = [(q, udfyld(a)) for q, a in y["faq"]]
    faq_schema, faq = faq_html(faq_liste)

    liste_schema = {
        "@context": "https://schema.org", "@type": "ItemList", "name": f"{y['kort']} {navn_omr}",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": s["name"], "url": DOMÆNE + "/" + s["profile_url"]}
                            for i, s in enumerate(valgt) if s.get("profile_url")],
    }
    sektioner = "".join(f"    <h2>{esc(o)}</h2>\n    <div class=\"seo-text\">\n{a}\n    </div>\n\n" for o, a in y["sektioner"])
    kort = "\n".join(kort_html(s) for s in valgt)
    side = (
        head(y["titel"], y["beskrivelse"], url,
             ekstra=jsonld(faq_schema) + jsonld(krumme_schema) + jsonld(liste_schema))
        + "</head>\n<body>\n\n" + NAV + "\n"
        + '<section class="seo-page">\n  <div class="wrap">\n    ' + krumme + "\n\n"
        + f"    <h1>{esc(y['h1'])}</h1>\n"
        + f"    <p class=\"intro\">{y['intro']}</p>\n\n"
        + kort_svar_html
        + f'    <div class="results">\n{kort}\n    </div>\n'
        + '    <p class="seo-note"><strong>Sådan sorterer vi:</strong> Listen viser kun bilplejere, der selv har oplyst, at de laver denne ydelse. Bilplejere med komplet profil og flest anmeldelser står først. Bedømmelser er hentet fra Trustpilot. Vi kontrollerer ikke selv anmeldelsernes ægthed.</p>\n\n'
        + tabel
        + by_sektion
        + sektioner
        + f"    <h2>Ofte stillede spørgsmål om {esc(y['kort'].lower())} {esc(navn_omr)}</h2>\n    {faq}\n\n"
        + "    <h2>Gode råd før du bestiller</h2>\n    " + guide_links(y["guides"]) + "\n\n"
        + "    <h2>Find også</h2>\n    " + ydelse_links(udelad=url) + "\n\n"
        + f'    <p class="seo-cta">Laver du {esc(y["kort"].lower())} {esc(navn_omr)}? <a href="/#shops">Bliv listet gratis på FindBilplejere.dk</a>.</p>\n'
        + "  </div>\n</section>\n\n" + FOOTER + "\n</body>\n</html>\n"
    )
    skriv(url.strip("/") + "/index.html", side)
    return url


def byg_guide(g):
    url = f"/guide/{g['slug']}/"
    if g.get("type") == "forklaring":
        krumme_schema, krumme = brødkrummer([("Forside", "/"), ("Behandlinger", "/behandlinger/"), (g["kort"], url)])
    else:
        krumme_schema, krumme = brødkrummer([("Forside", "/"), ("Guides", "/guide/"), (g["kort"], url)])
    artikel = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": g["h1"],
        "description": g["beskrivelse"],
        "inLanguage": "da",
        "datePublished": OPDATERET,
        "dateModified": OPDATERET,
        "mainEntityOfPage": DOMÆNE + url,
        "image": DOMÆNE + "/og-image.png",
        "author": {"@type": "Organization", "name": "FindBilplejere.dk", "url": DOMÆNE + "/"},
        "publisher": {"@type": "Organization", "name": "FindBilplejere.dk", "logo": {"@type": "ImageObject", "url": DOMÆNE + "/favicon-512.png"}},
    }
    ekstra = jsonld(artikel) + jsonld(krumme_schema)
    faq_blok = ""
    if g.get("faq"):
        faq_schema, faq = faq_html(g["faq"])
        ekstra = jsonld(artikel) + jsonld(faq_schema) + jsonld(krumme_schema)
        faq_blok = f"    <h2>Ofte stillede spørgsmål</h2>\n    {faq}\n\n"
    andre = [x["slug"] for x in GUIDES if x["slug"] != g["slug"]]
    if g.get("type") == "forklaring":
        andre.sort(key=lambda x: next(y for y in GUIDES if y["slug"] == x).get("type") != "forklaring")
    forklaring = g.get("type") == "forklaring"
    brødtekst = figurer.indsæt(g["brødtekst"])
    if forklaring:
        ekstra = '<link rel="stylesheet" href="/css/forklaring.css">\n' + ekstra
        # "Hvad er X?"-sider søges i hele landet, så link til alle faste bysider.
        alle = FYN_BYER_ORDEN + [k for k in BYER if k not in FYN_BYER_ORDEN]
        by_blok = ("    <h2>Find en bilplejer nær dig</h2>\n    <div class=\"related-links\">\n      "
                   + "\n      ".join(f'<a href="/bilpleje/{k}/">Bilpleje {esc(i_navn(BYER[k]))}</a>' for k in alle)
                   + "\n    </div>\n\n")
    else:
        by_blok = "    <h2>Find bilpleje og rengøring af bil på Fyn</h2>\n    " + by_links(None) + "\n\n"
    side = (
        head(g["titel"], g["beskrivelse"], url, og_type="article", ekstra=ekstra)
        + "</head>\n<body>\n\n" + NAV + "\n"
        + '<section class="seo-page guide-artikel">\n  <div class="wrap">\n    ' + krumme + "\n\n"
        + f'    <p class="nb-eyebrow">{"Forklaret enkelt" if forklaring else "Guide"}</p>\n'
        + f"    <h1>{esc(g['h1'])}</h1>\n"
        + f"    <p class=\"intro\">{g['intro']}</p>\n\n"
        + '    <div class="seo-text">\n' + brødtekst + "\n    </div>\n\n"
        + faq_blok
        + '    <div class="guide-cta">\n      <h2>Få en professionel til at gøre det ordentligt</h2>\n'
        + f"      <p>{esc(g['cta'])}</p>\n"
        + '      <a href="/#search" class="btn-primary" style="display:inline-block; padding:12px 22px;">Find din bilplejer</a>\n    </div>\n\n'
        + by_blok
        + "    <h2>Find en bilplejer efter behandling</h2>\n    " + ydelse_links() + "\n\n"
        + ("    <h2>Flere behandlinger forklaret</h2>\n" if forklaring else "    <h2>Flere guides</h2>\n") + "    " + guide_links(andre) + "\n"
        + "  </div>\n</section>\n\n" + FOOTER + "\n</body>\n</html>\n"
    )
    skriv(f"guide/{g['slug']}/index.html", side)


LEASING_SCRIPT = """<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.min.js"></script>
<script src="/js/nyhedsbrev.js"></script>
<script src="/js/geo.js"></script>
<script>
// Tæl besøg og søgninger på leasing-siden, så de kan ses i admin -> Statistik -> Leasing-siden.
// Gemmes i soegninger med ydelse 'leasing-besoeg' (by = hvor de kom fra) og 'leasing-soeg' (by = søgt by).
function lsLog(by, ydelse){
  try {
    fetch('https://xeosltdpvkcaudiijtge.supabase.co/rest/v1/soegninger', {
      method: 'POST', keepalive: true,
      headers: { apikey: 'sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd', Authorization: 'Bearer sb_publishable_iG0iWu8szH_7-uwErdxN9g_pE9YGFWd', 'Content-Type': 'application/json', Prefer: 'return=minimal' },
      body: JSON.stringify({ by: by, ydelse: ydelse })
    }).catch(function(){});
  } catch (e) {}
}
try {
  if (!sessionStorage.getItem('fb_leasing_besoeg')) {
    sessionStorage.setItem('fb_leasing_besoeg', '1');
    lsLog(window.fbKilde ? window.fbKilde() : 'Ukendt', 'leasing-besoeg');
  }
} catch (e) {}
// Søg by/postnummer -> bysiden /bilpleje/{by}/ med de nærmeste bilplejere.
document.querySelectorAll('.ls-soeg').forEach(function(form){
  form.addEventListener('submit', async function(e){
    e.preventDefault();
    var felt = form.querySelector('input');
    var t = felt.value.trim();
    if (!t) { felt.focus(); return; }
    await loadGeoData();
    var hit = geoResolve(t);
    var key = geoKeyFor(hit ? hit.navn : t);
    if (!key) return;
    try { gtag('event', 'leasing_soeg', { by: key }); } catch (x) {}
    lsLog(key, 'leasing-soeg');
    location.href = '/bilpleje/' + key + '/';
  });
});
// Tjeklisten: sæt flueben og se hvor langt man er.
(function(){
  var bokse = document.querySelectorAll('.ls-tjek-item input');
  var tal = document.getElementById('lsTjekTal');
  var bar = document.getElementById('lsTjekBar');
  function opdater(){
    var n = 0; bokse.forEach(function(b){ if (b.checked) n++; });
    tal.textContent = n + ' af ' + bokse.length + ' tjekket';
    bar.style.width = (100 * n / bokse.length) + '%';
  }
  bokse.forEach(function(b){ b.addEventListener('change', opdater); });
  opdater();
})();
// "Find bilplejer"-knapper i løsningskortene: hop op til søgefeltet.
document.querySelectorAll('[data-til-soeg]').forEach(function(a){
  a.addEventListener('click', function(e){
    e.preventDefault();
    var f = document.getElementById('lsBy');
    f.scrollIntoView({ behavior: 'smooth', block: 'center' });
    setTimeout(function(){ f.focus({ preventScroll: true }); }, 400);
  });
});
</script>
"""


def _soegeboks(id_):
    return (f'<form class="ls-soeg" id="{id_}Form">\n'
            f'        <input type="text" id="{id_}" placeholder="By eller postnr., fx Odense" autocomplete="address-level2" aria-label="By eller postnummer">\n'
            '        <button type="submit" class="btn-primary">Find bilplejer</button>\n'
            '      </form>\n')


def byg_leasing():
    """Landingsside til folk, der skal aflevere en leasing-, abonnements- eller lejebil.
    Lavet så udlejere kan linke til den fra afleveringsmail/FAQ: findbilplejere.dk/leasing"""
    import leasing as L
    url = "/leasing/"
    titel = "Aflevering af leasingbil: tjekliste"
    beskrivelse = ("Skal leasingbilen, abonnementsbilen eller lejebilen afleveres? Tjek bilen med vores tjekliste, "
                   "vælg den rette klargøring og find en bilplejer nær dig på Fyn og i resten af Danmark.")
    krumme_schema, krumme = brødkrummer([("Forside", "/"), ("Aflevering af bil", url)])
    faq_schema, faq = faq_html(L.FAQ)
    howto = {
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": "Sådan gør du leasingbilen klar til aflevering",
        "inLanguage": "da",
        "image": DOMÆNE + "/img/leasing/hero.jpg",
        "step": [{"@type": "HowToStep", "position": i + 1, "name": navn, "text": tekst, "url": DOMÆNE + url + "#trin"}
                 for i, (_, navn, _, tekst) in enumerate(L.TRIN)],
    }

    trin = "\n".join(
        f'      <li class="ls-trin">\n'
        f'        <div class="ls-trin-ikon">{ik}<span>{i + 1}</span></div>\n'
        f'        <p class="ls-trin-naar">{esc(naar)}</p>\n'
        f'        <h3>{esc(navn)}</h3>\n'
        f'        <p>{esc(tekst)}</p>\n'
        f'      </li>'
        for i, (ik, navn, naar, tekst) in enumerate(L.TRIN))

    kort = []
    for l in L.LØSNINGER:
        punkter = "\n".join(f'            <li>{L.IKON_TJEK}{esc(p)}</li>' for p in l["punkter"])
        kort.append(
            f'      <article class="ls-loesning{" ls-fremhaevet" if l["fremhævet"] else ""}">\n'
            + ('        <span class="ls-maerke">Anbefalet</span>\n' if l["fremhævet"] else "")
            + f'        <div class="ls-loesning-billede" style="background-image:url(\'{l["billede"]}\')"></div>\n'
            f'        <div class="ls-loesning-krop">\n'
            f'          <div class="ls-loesning-top"><h3>{esc(l["navn"])}</h3></div>\n'
            f'          <p class="ls-passer"><strong>Passer til dig, hvis:</strong> {esc(l["passer"])}</p>\n'
            f'          <ul>\n{punkter}\n          </ul>\n'
            f'          <a href="#lsBy" class="ls-knap" data-til-soeg>Find bilplejer</a>\n'
            f'        </div>\n'
            f'      </article>')
    løsninger = "\n".join(kort)

    def løsning_klasse(t):
        return "ls-tag-vaerksted" if t in ("Værksted", "Dækforhandler") else ("ls-tag-selv" if t == "Find frem" else "ls-tag-bilpleje")

    zoner = []
    for zone, punkter in L.TJEKLISTE:
        rækker = "\n".join(
            f'          <label class="ls-tjek-item"><input type="checkbox"><span class="ls-boks">{L.IKON_TJEK}</span>'
            f'<span class="ls-tjek-tekst">{esc(p)}</span><span class="ls-tag {løsning_klasse(t)}">{esc(t)}</span></label>'
            for p, t in punkter)
        zoner.append(f'      <div class="ls-zone">\n        <h3>{esc(zone)}</h3>\n        <div class="ls-zone-liste">\n{rækker}\n        </div>\n      </div>')
    tjekliste = "\n".join(zoner)

    kan = "\n".join(f'          <li>{L.IKON_TJEK}{esc(x)}</li>' for x in L.KAN_KLARES)
    vaerk = "\n".join(f'          <li>{L.IKON_SKRUE}{esc(x)}</li>' for x in L.VÆRKSTED)

    side = (
        head(titel, beskrivelse, url, ekstra=jsonld(faq_schema) + jsonld(howto) + jsonld(krumme_schema), og_billede="/img/leasing/hero.jpg")
        + "</head>\n<body>\n\n" + NAV + "\n"
        # 1. Top med billede og søgning
        + '<header class="ls-hero">\n  <div class="wrap">\n    ' + krumme.replace('class="breadcrumb"', 'class="breadcrumb ls-krumme"') + "\n"
        + '    <p class="ls-eyebrow">Leasing · bilabonnement · langtidsleje</p>\n'
        + "    <h1>Skal leasingbilen afleveres?<br><span>Få den klargjort først.</span></h1>\n"
        + '    <p class="ls-hero-tekst">Bilen bliver gennemgået for skader og slid, når den afleveres. Følg 4 enkle trin, '
          'tjek bilen selv, og find en bilplejer nær dig.</p>\n'
        + "    " + _soegeboks("lsBy")
        + '    <p class="ls-hero-small">Gratis for dig. Du kontakter bilplejeren direkte.</p>\n'
        + "  </div>\n</header>\n\n"
        # 2. Trin
        + '<section class="ls-sektion" id="trin">\n  <div class="wrap">\n'
        + '    <p class="ls-label">Sådan gør du</p>\n    <h2 class="ls-h2">4 trin til en nem aflevering</h2>\n'
        + '    <ol class="ls-trin-liste">\n' + trin + "\n    </ol>\n  </div>\n</section>\n\n"
        # 3. Løsninger
        + '<section class="ls-sektion ls-lys">\n  <div class="wrap">\n'
        + '    <p class="ls-label">Vælg din løsning</p>\n    <h2 class="ls-h2">Hvor meget skal bilen have?</h2>\n'
        + '    <p class="ls-under">Tre typiske løsninger. Hvad den enkelte bilplejer tilbyder, aftaler du direkte med dem.</p>\n'
        + '    <div class="ls-loesninger">\n' + løsninger + "\n    </div>\n  </div>\n</section>\n\n"
        # 4. Tjekliste
        + '<section class="ls-sektion">\n  <div class="wrap">\n'
        + '    <p class="ls-label">Tjek bilen selv</p>\n    <h2 class="ls-h2">Gå bilen igennem i dagslys</h2>\n'
        + '    <p class="ls-under">Sæt flueben ud for det, du har tjekket. Mærket viser, hvem der typisk kan løse det.</p>\n'
        + '    <div class="ls-fremskridt"><div class="ls-fremskridt-bar"><span id="lsTjekBar"></span></div><span id="lsTjekTal"></span></div>\n'
        + '    <div class="ls-zoner">\n' + tjekliste + "\n    </div>\n"
        + '    <p class="ls-forklaring"><span class="ls-tag ls-tag-bilpleje">Bilplejer</span> = en bilplejer kan klare det. '
          '<span class="ls-tag ls-tag-vaerksted">Værksted</span> = det kræver værksted eller dækforhandler. '
          '<span class="ls-tag ls-tag-selv">Find frem</span> = det klarer du selv.</p>\n'
        + "  </div>\n</section>\n\n"
        # 5. Bilplejer eller værksted
        + '<section class="ls-sektion ls-lys">\n  <div class="wrap">\n'
        + '    <p class="ls-label">Bilplejer eller værksted?</p>\n    <h2 class="ls-h2">Hvad kan en bilplejer klare?</h2>\n'
        + '    <div class="ls-to">\n'
        + '      <div class="ls-to-kort ls-to-ja">\n        <h3>En bilplejer kan klare</h3>\n        <ul>\n' + kan + "\n        </ul>\n      </div>\n"
        + '      <div class="ls-to-kort ls-to-nej">\n        <h3>Det kræver et værksted</h3>\n        <ul>\n' + vaerk + "\n        </ul>\n      </div>\n"
        + "    </div>\n"
        + '    <p class="ls-under" style="margin-top:18px;">Tip: Ridser du kan mærke med neglen, går for dybt til polering. Vil du læse mere, så se '
          '<a href="/guide/aflevering-af-leasingbil/">guiden til aflevering af leasingbil</a>.</p>\n'
        + "  </div>\n</section>\n\n"
        # 6. CTA + FAQ + byer + partner
        + '<section class="seo-page ls-bund">\n  <div class="wrap">\n'
        + '    <div class="ls-cta">\n      <h2>Find en bilplejer, der kan gøre bilen klar</h2>\n'
          '      <p>Se hvad bilplejerne i nærheden tilbyder, og kontakt dem direkte.</p>\n      '
        + _soegeboks("lsBy2") + "    </div>\n\n"
        + LEASING_MAILBOKS
        + "    <h2>Klargøring af leasingbil før aflevering</h2>\n    <div class=\"seo-text\">\n" + L.SEO_TEKST + "\n    </div>\n\n"
        + f"    <h2>Ofte stillede spørgsmål om aflevering af leasingbil</h2>\n    {faq}\n\n"
        + "    <h2>Find en bilplejer efter behandling</h2>\n    " + ydelse_links() + "\n\n"
        + "    <h2>Find bilpleje og rengøring af bil på Fyn</h2>\n    " + by_links(None) + "\n\n"
        + "    <h2>Læs også</h2>\n    " + guide_links(["aflevering-af-leasingbil", "klargoering-foer-salg", "polering-eller-coating"]) + "\n\n"
        + '    <div class="ls-partner">\n'
          '      <h2>Udlejer eller sælger du biler?</h2>\n'
          '      <p>Link gerne til denne side i jeres afleveringsmail eller FAQ, så jeres kunder nemt kan få bilen gjort klar. '
          'Det er gratis, og I skal ikke gøre andet end at bruge linket <strong>findbilplejere.dk/leasing</strong>.</p>\n'
          '      <p>Spørgsmål? Skriv til <a href="mailto:kontakt@findbilplejere.dk">kontakt@findbilplejere.dk</a>.</p>\n'
          '    </div>\n'
        + "  </div>\n</section>\n\n" + FOOTER + "\n" + LEASING_SCRIPT + "\n</body>\n</html>\n"
    )
    skriv("leasing/index.html", side)


# "Vil du have to-do-listen på mail?" Bruger samme tilmelding som forsiden (js/nyhedsbrev.js),
# så samtykke-teksten gemmes ordret. Typen 'leasing' = send tjeklisten én gang.
LEASING_MAILBOKS = """    <div class="ls-mail" id="mail">
      <div class="ls-mail-tekst">
        <p class="nb-eyebrow">Gratis nyhedsbrev</p>
        <h2>Vil du have to-do-listen på mail?</h2>
        <p>Få de 4 trin og hele tjeklisten sendt til din mail, så du har den klar, når du går bilen igennem.</p>
        <ul class="nb-points">
          <li><strong>Tjekliste</strong> du kan krydse af ved bilen</li>
          <li><strong>Hvad bilplejeren kan klare</strong>, og hvad der kræver værksted</li>
          <li>Link til bilplejere nær dig</li>
        </ul>
      </div>
      <form class="nb-form" data-kilde="leasing" data-tak="/leasing/tak/" novalidate>
        <p class="hidden-field" aria-hidden="true"><label>Udfyld ikke dette felt: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <label class="nb-lbl" for="nbEmailLeasing">Din mail</label>
        <input type="email" name="email" id="nbEmailLeasing" placeholder="navn@mail.dk" autocomplete="email" required>
        <label class="nb-lbl" for="nbPostLeasing">Dit postnummer <span style="text-transform:none; letter-spacing:0;">(så vi kan vise bilplejere nær dig)</span></label>
        <input type="text" name="postnummer" id="nbPostLeasing" placeholder="Fx 5000" inputmode="numeric" maxlength="4" autocomplete="postal-code">
        <label class="nb-check"><input type="checkbox" name="interesse" value="leasing" checked><span class="nb-consent-text">Ja tak, send mig to-do-listen til aflevering af bilen på mail fra findbilplejere.dk.</span></label>
        <label class="nb-check"><input type="checkbox" name="interesse" value="tilbud"><span class="nb-consent-text">Ja tak, giv mig besked på mail fra findbilplejere.dk, når en bilplejer i mit område kører et tilbud.</span></label>
        <label class="nb-check"><input type="checkbox" name="interesse" value="saesontips"><span class="nb-consent-text">Ja tak, send mig sæsontips om, hvordan jeg plejer min bil bedst, på mail fra findbilplejere.dk.</span></label>
        <button type="submit" class="btn-primary">Send mig listen</button>
        <p class="nb-msg" role="alert"></p>
        <p class="nb-small" data-vilkaar>To-do-listen sendes én gang. Tilbud og tips højst 2 mails om måneden, og kun hvis du har sat flueben. Afmeld med ét klik i hver mail. Læs vores <a href="/privatlivspolitik.html">privatlivspolitik</a>.</p>
      </form>
    </div>

"""


def byg_leasing_tak():
    """Takkeside efter tilmelding til to-do-listen. noindex."""
    import leasing as L
    zoner = "\n".join(
        f'      <div class="ls-zone">\n        <h3>{esc(z)}</h3>\n        <ul class="ls-tak-liste">\n'
        + "\n".join(f'          <li><span class="ls-boks"></span>{esc(p)} <em>({esc(t)})</em></li>' for p, t in pk)
        + "\n        </ul>\n      </div>" for z, pk in L.TJEKLISTE)
    side = (
        HEAD_START + "<title>Tak! To-do-listen er på vej | FindBilplejere</title>\n"
        + '<meta name="robots" content="noindex">\n' + HEAD_FÆLLES
        + "</head>\n<body>\n\n" + NAV + "\n"
        + '<section class="seo-page">\n  <div class="wrap">\n'
        + '    <div class="guide-tak">Tak! Du er skrevet op. To-do-listen er på vej til din mail i løbet af dagen. Kig også i spam/reklamer, hvis den ikke dukker op.</div>\n'
        + "    <h1>Din to-do-liste til aflevering</h1>\n"
        + '    <p class="intro">Her er listen allerede nu, så du kan gå i gang. Tag den med ud til bilen, eller print siden.</p>\n'
        + '    <div class="ls-zoner">\n' + zoner + "\n    </div>\n"
        + '    <div class="ls-cta" style="margin-top:32px;">\n      <h2>Find en bilplejer, der kan gøre bilen klar</h2>\n'
          '      <p>Se hvad bilplejerne i nærheden tilbyder, og kontakt dem direkte.</p>\n      '
        + _soegeboks("lsBy") + "    </div>\n"
        + '    <p class="seo-cta"><a href="/leasing/">Tilbage til siden om aflevering af leasingbil</a> · <a href="#" onclick="window.print();return false;">Print listen</a></p>\n'
        + "  </div>\n</section>\n\n" + FOOTER + "\n" + LEASING_SCRIPT_TAK + "\n</body>\n</html>\n"
    )
    skriv("leasing/tak/index.html", side)


LEASING_SCRIPT_TAK = """<script src="/js/geo.js"></script>
<script>
document.querySelectorAll('.ls-soeg').forEach(function(form){
  form.addEventListener('submit', async function(e){
    e.preventDefault();
    var t = form.querySelector('input').value.trim(); if (!t) return;
    await loadGeoData(); var hit = geoResolve(t); var key = geoKeyFor(hit ? hit.navn : t);
    if (key) location.href = '/bilpleje/' + key + '/';
  });
});
</script>
"""


def byg_guide_oversigt():
    url = "/guide/"
    krumme_schema, krumme = brødkrummer([("Forside", "/"), ("Guides", url)])
    kort = '      <a class="guide-kort" href="/leasing/"><strong>Aflevering af leasingbil: 4 trin og tjekliste</strong><span>Skal leasing-, abonnements- eller lejebilen afleveres? Følg 4 trin, kryds af på tjeklisten, og find en bilplejer nær dig.</span></a>\n' + "\n".join(
        f'      <a class="guide-kort" href="/guide/{g["slug"]}/"><strong>{esc(g["h1"])}</strong><span>{esc(g["beskrivelse"])}</span></a>'
        for g in GUIDES if g.get("type") != "forklaring"
    )
    side = (
        head("Rengøring, vask og polering af bil – guides",
             "Gratis guides til bilejere: rengøring af bil, bilvask om vinteren, polering eller coating, klargøring af bil før salg og aflevering af leasingbil.", url,
             ekstra=jsonld(krumme_schema))
        + "</head>\n<body>\n\n" + NAV + "\n"
        + '<section class="seo-page">\n  <div class="wrap">\n    ' + krumme + "\n\n"
        + "    <h1>Guides til rengøring, vask og polering af bil</h1>\n"
        + '    <p class="intro">Korte, ærlige guides til dig, der vil passe godt på bilen. Skrevet af FindBilplejere.dk ud fra hvad professionelle bilplejere anbefaler.</p>\n\n'
        + '    <div class="guide-kort-liste">\n' + kort + "\n    </div>\n\n"
        + '    <p class="seo-cta">Hvad er coating, polering og PPF? <a href="/behandlinger/">Se bilplejerens behandlinger forklaret</a>.</p>\n\n'
        + "    <h2>Find en bilplejer efter behandling</h2>\n    " + ydelse_links() + "\n\n"
        + "    <h2>Find bilpleje og rengøring af bil på Fyn</h2>\n    " + by_links(None) + "\n\n"
        + '    <p class="seo-cta">Vil du have sæsontips på mail? <a href="/tips">Tilmeld dig gratis her</a>.</p>\n'
        + "  </div>\n</section>\n\n" + FOOTER + "\n</body>\n</html>\n"
    )
    skriv("guide/index.html", side)


def byg_behandlinger():
    """Samleside /behandlinger/: alle "Hvad er X?"-sider med en lille animeret tegning hver."""
    url = "/behandlinger/"
    krumme_schema, krumme = brødkrummer([("Forside", "/"), ("Behandlinger", url)])
    import re
    kort = []
    for g in GUIDES:
        if g.get("type") != "forklaring":
            continue
        m = re.search(r"<!--FIG:([a-z\-]+)-->", g["brødtekst"])
        tegning = ""
        if m:
            tegning = re.search(r"<svg.*?</svg>", figurer.FIGURER[m.group(1)](), re.S).group(0)
            tegning = tegning.replace('id="', 'id="h-').replace("url(#", "url(#h-")
        kort.append(
            f'      <a class="beh-kort" href="/guide/{g["slug"]}/"><div class="beh-tegning">{tegning}</div>'
            f'<strong>{esc(g["kort"])}</strong><span>{esc(g["intro"].split(". ")[0])}.</span><em>Se forklaringen</em></a>'
        )
    liste = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMÆNE}/guide/{g['slug']}/", "name": g["kort"]}
             for i, g in enumerate(x for x in GUIDES if x.get("type") == "forklaring")]
    samling = {"@context": "https://schema.org", "@type": "ItemList", "name": "Bilplejerens behandlinger forklaret", "itemListElement": liste}
    side = (
        head("Polering, coating og PPF på bil – forklaret",
             "Hvad er keramisk coating, polering, PPF, lakforsegling, foliering, lakrens, ozon og solfilm? Se hver behandling forklaret enkelt med animerede tegninger.",
             url, ekstra='<link rel="stylesheet" href="/css/forklaring.css">\n' + jsonld(samling) + jsonld(krumme_schema))
        + "</head>\n<body>\n\n" + NAV + "\n"
        + '<section class="seo-page">\n  <div class="wrap">\n    ' + krumme + "\n\n"
        + '    <p class="nb-eyebrow">Forklaret enkelt</p>\n'
        + "    <h1>Polering, coating og PPF: hvad laver en bilplejer?</h1>\n"
        + '    <p class="intro">Coating, polering, PPF, lakrens? Her er bilplejerens behandlinger forklaret enkelt, med tegninger der viser, hvad der sker med bilen. Vælg den, du vil vide mere om.</p>\n\n'
        + '    <div class="beh-liste">\n' + "\n".join(kort) + "\n    </div>\n\n"
        + '    <div class="guide-cta">\n      <h2>Klar til at få det lavet?</h2>\n'
        + "      <p>Find en bilplejer tæt på dig, og kontakt dem direkte. Det er gratis for dig.</p>\n"
        + '      <a href="/#search" class="btn-primary" style="display:inline-block; padding:12px 22px;">Find din bilplejer</a>\n    </div>\n\n'
        + '    <p class="seo-cta">Vil du have gode råd til vask, salg og aflevering? <a href="/guide/">Se vores guides</a>.</p>\n'
        + "  </div>\n</section>\n\n" + FOOTER + "\n</body>\n</html>\n"
    )
    skriv("behandlinger/index.html", side)


def omdirigeringer():
    """Gamle bysider -> områdeside (301). Skrives ind i _redirects mellem
    markørerne, så Google flytter placeringen med over på den nye side."""
    start, slut = "# SEO-OMDIRIGERINGER START (genereres af seo-kilde/byg_sider.py)", "# SEO-OMDIRIGERINGER SLUT"
    linjer = [f"/bilpleje/{fra}/  /bilpleje/{til}/  301!" for fra, til in OMDIRIGERINGER.items()]
    # Profiler flyttet fra en by uden byside til nærmeste byside (T9).
    linjer += [f"/bilpleje/{fra}/*  /bilpleje/{til}/:splat  301!" for fra, til in PROFIL_FLYT.items()]
    blok = start + "\n" + "\n".join(linjer) + "\n" + slut + "\n"
    sti = os.path.join(ROD, "_redirects")
    tekst = open(sti, encoding="utf-8").read()
    if start in tekst:
        tekst = tekst[:tekst.index(start)] + blok + tekst[tekst.index(slut) + len(slut) + 1:]
    else:
        # Skal stå før /bilpleje/:city/-reglerne, ellers rammer de først.
        anker = "# Nye butikker oprettet via admin-panelet"
        tekst = tekst.replace(anker, blok + "\n" + anker, 1)
    open(sti, "w", encoding="utf-8").write(tekst)
    for fra in OMDIRIGERINGER:
        mappe = os.path.join(ROD, "bilpleje", fra)
        if os.path.isdir(mappe):
            shutil.rmtree(mappe)
            print("slettede gammel side bilpleje/" + fra)


def skriv_bysider_json():
    data = {k: i_navn(BYER[k]) for k in FYN_BYER_ORDEN + ANDRE_BYER_ORDEN}
    with open(os.path.join(ROD, "seo-kilde", "bysider.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def url_til_fil(u):
    if u == "/tips":
        return os.path.join(ROD, "tips.html")
    return os.path.join(ROD, u.strip("/"), "index.html")


def git_dato(fil, første):
    """Dato for første/seneste commit af filen (bruges kun, første gang en side ses)."""
    try:
        ud = subprocess.run(["git", "log", "--format=%ad", "--date=short", "--follow", "--", fil],
                            cwd=ROD, capture_output=True, text=True, timeout=30).stdout.split()
        if ud:
            return ud[-1] if første else ud[0]
    except Exception:
        pass
    return None


def side_datoer(urls):
    """Rigtige datoer pr. side: 'ændret' flyttes kun, når sidens indhold faktisk ændrer sig.
    Gemmes i seo-kilde/sidedatoer.json. Google stoler kun på lastmod, hvis den er sand."""
    idag = datetime.date.today().isoformat()
    gemt = json.load(open(DATOER, encoding="utf-8")) if os.path.exists(DATOER) else {}
    ny = {}
    for u in urls:
        fil = url_til_fil(u)
        if not os.path.exists(fil):
            continue
        tekst = open(fil, encoding="utf-8").read()
        renset = re.sub(r'"date(Published|Modified)": "[^"]*"', "", tekst)
        h = hashlib.sha1(renset.encode("utf-8")).hexdigest()[:16]
        før = gemt.get(u)
        if før is None:
            rel = os.path.relpath(fil, ROD)
            d = {"udgivet": git_dato(rel, True) or idag, "ændret": git_dato(rel, False) or idag, "hash": h}
        elif før["hash"] != h:
            d = {"udgivet": før["udgivet"], "ændret": idag, "hash": h}
        else:
            d = før
        ny[u] = d
        # Artiklens datoer i JSON-LD skal passe med sitemap.
        ret = tekst.replace(f'"datePublished": "{OPDATERET}"', f'"datePublished": "{d["udgivet"]}"')
        ret = re.sub(r'"datePublished": "[^"]*"', f'"datePublished": "{d["udgivet"]}"', ret)
        ret = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{d["ændret"]}"', ret)
        if ret != tekst:
            with open(fil, "w", encoding="utf-8") as f:
                f.write(ret)
    with open(DATOER, "w", encoding="utf-8") as f:
        json.dump(ny, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    return ny


def byg_sitemap():
    """Sitemap med alle sider Google skal finde: forside, guides, faste bysider og
    statiske profiler (listen skrives af byg_profiler.js til profiler.json).
    Dynamiske bysider (bilpleje/by.html) er noindex og kommer ikke med.
    lastmod er den dag, sidens indhold sidst ændrede sig (se side_datoer)."""
    urls = ["/", "/tips", "/leasing/", "/guide/", "/behandlinger/"]
    urls += [f"/guide/{g['slug']}/" for g in GUIDES]
    urls += [f"/bilpleje/{k}/" for k in FYN_BYER_ORDEN + ANDRE_BYER_ORDEN]
    urls += [ydelse_url(y) for y in YDELSESSIDER if os.path.exists(url_til_fil(ydelse_url(y)))]
    pf = os.path.join(ROD, "seo-kilde", "profiler.json")
    if os.path.exists(pf):
        urls += list(json.load(open(pf, encoding="utf-8")))
    datoer = side_datoer(urls)
    linjer = [f"  <url><loc>{DOMÆNE}{u}</loc>" + (f"<lastmod>{datoer[u]['ændret']}</lastmod>" if u in datoer else "") + "</url>" for u in urls]
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<!-- Genereres af seo-kilde/byg_sider.py. Ret ikke i hånden. -->\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(linjer) + "\n</urlset>\n")
    with open(os.path.join(ROD, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print("skrev sitemap.xml med", len(urls), "adresser")


def byg_llms_txt():
    """llms.txt: en kort, ren tekstudgave af sitet til ChatGPT, Claude, Perplexity og
    anden AI-søgning (se llmstxt.org). Bygges hver nat, så nye bilplejere kommer med."""
    linjer = [
        "# FindBilplejere.dk",
        "",
        "> Gratis dansk oversigt over bilplejere: rengøring af bil indvendigt og udvendigt, bilvask, "
        "polering af bil, keramisk coating, lakforsegling og klargøring af bil. Søg efter by, se hvad den "
        "enkelte bilplejer tilbyder, og kontakt dem direkte. Der er ingen mellemled.",
        "",
        "Hvert firma har sin egen profil med adresse, telefon, hjemmeside, ydelser og eventuelle "
        "bedømmelser fra Trustpilot. Bysiderne viser bilplejerne nærmest byen, sorteret efter afstand.",
        "",
        "## Find bilplejer efter by",
        "",
    ]
    for k in FYN_BYER_ORDEN + ANDRE_BYER_ORDEN:
        b = BYER[k]
        linjer.append(f"- [Bilpleje {i_navn(b)}]({DOMÆNE}/bilpleje/{k}/): bilplejere og rengøring af bil {i_navn(b)} og omegn")
    alle = [s for s in butikker() if s.get("profile_url")]
    if alle:
        linjer += ["", "## Bilplejere", ""]
        for r in sorted(alle, key=lambda s: s["name"].lower()):
            s = basis(r)
            info = [s.get("city") or ""]
            if s.get("services"):
                info.append(", ".join(s["services"]).lower())
            if er_mobil(s):
                info.append("kommer ud til dig")
            linjer.append(f"- [{s['name']}]({DOMÆNE}/{s['profile_url']}): " + "; ".join(x for x in info if x))
    linjer += ["", "## Gode råd og forklaringer", ""]
    for g in GUIDES:
        linjer.append(f"- [{g.get('titel') or g['kort']}]({DOMÆNE}/guide/{g['slug']}/)")
    linjer += ["", "## Kontakt", "", "- Mail: kontakt@findbilplejere.dk",
               f"- Bilplejer? Bliv listet gratis: {DOMÆNE}/#shops", ""]
    with open(os.path.join(ROD, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(linjer))
    print("skrev llms.txt med", len(alle), "bilplejere")


if __name__ == "__main__":
    omdirigeringer()
    for k in FYN_BYER_ORDEN + ANDRE_BYER_ORDEN:
        byg_by(k)
    for g in GUIDES:
        byg_guide(g)
    for y in YDELSESSIDER:
        byg_ydelse(y)
    byg_guide_oversigt()
    byg_behandlinger()
    byg_leasing()
    byg_leasing_tak()
    byg_forside_liste()
    byg_forside_byer()
    skriv_bysider_json()
    byg_sitemap()
    byg_llms_txt()
