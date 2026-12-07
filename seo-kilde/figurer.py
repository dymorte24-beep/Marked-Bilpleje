# -*- coding: utf-8 -*-
"""Animerede forklaringstegninger (SVG + CSS i /css/forklaring.css) til "Hvad er X?"-siderne.

I guides.py skrives <!--FIG:navn--> i brødteksten, og byg_sider.py sætter tegningen ind.
Animationerne er ren CSS/SVG (intet JavaScript) og står stille ved "reducer bevægelse".
"""

import zlib

NAVY = "#101828"
GULD = "#B89048"
W = 400

# Lakkens lag, nedefra og op: (navn, farve, højde, tekstfarve)
METAL = ("Karrosseri (metal)", "#8E98A5", 32, "#fff")
GRUND = ("Grundmaling", "#C9CED6", 22, NAVY)
FARVE = ("Farvelak", "#2B4C7E", 26, "#fff")
KLAR = ("Klarlak", "#D6E8F5", 24, NAVY)
LAK = [METAL, GRUND, FARVE, KLAR]


def fig(kicker, titel, indhold, tekst, label=None):
    return (
        f'      <figure class="fx" role="img" aria-label="{label or titel}">\n'
        f'        <p class="fx-kicker">{kicker}</p>\n'
        f'        <p class="fx-titel">{titel}</p>\n'
        f"        {indhold}\n"
        f"        <figcaption>{tekst}</figcaption>\n"
        f"      </figure>"
    )


def svg(h, indre, w=W):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{indre}</svg>'


def lagsnit(lag, nyt=None, top=70, top_svg="", efter_svg=""):
    """Tværsnit af lakken. `nyt` = lag (navn, farve, h, tekstfarve) der glider på plads øverst."""
    alle = list(lag) + ([nyt] if nyt else [])
    h = top + sum(x[2] for x in alle) + 4
    ud = [f'<clipPath id="k{zlib.crc32(str(alle).encode()) % 99999}"><rect x="0" y="{top}" width="{W}" height="{h - top - 4}" rx="10"/></clipPath>']
    y = h - 4
    rækker = []
    for i, (navn, farve, lh, tf) in enumerate(alle):
        y -= lh
        er_ny = nyt is not None and i == len(alle) - 1
        rect = f'<rect x="0" y="{y}" width="{W}" height="{lh}" fill="{farve}"/>'
        tekst = f'<text x="12" y="{y + lh / 2 + 4.5}" class="t" fill="{tf}">{navn}</text>'
        if er_ny:
            rækker.append(f'<g class="fx-nyt">{rect}</g><g class="fx-nyt-tekst">{tekst}</g>')
        else:
            rækker.append(rect + tekst)
    ud.append(f'<g clip-path="url(#{ud[0].split(chr(34))[1]})">' + "".join(rækker) + "</g>")
    return svg(h, "".join(ud) + top_svg + efter_svg), h


def trin(punkter):
    """Trin-for-trin-liste, hvor trinene lyser op på skift (maks 6 trin)."""
    li = "".join(
        f'<li style="--i:{i}"><strong>{fed}</strong> {tekst}</li>' for i, (fed, tekst) in enumerate(punkter[:6])
    )
    return f'<ol class="fx-trin">{li}</ol>'


def panel(x, titel, indre, bund1, bund2, w=192, h=230):
    return (
        f'<g transform="translate({x},0)">'
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="12" fill="#F6F3EC"/>'
        f'<text x="{w / 2}" y="26" text-anchor="middle" class="th">{titel}</text>'
        f"{indre}"
        f'<text x="{w / 2}" y="{h - 28}" text-anchor="middle" class="ts" fill="#475467">{bund1}</text>'
        f'<text x="{w / 2}" y="{h - 12}" text-anchor="middle" class="ts" fill="#475467">{bund2}</text>'
        f"</g>"
    )


def overflade(y=160, w=192, beskyttelse=None, beskyttelse_h=6):
    s = f'<rect x="0" y="{y}" width="{w}" height="26" fill="#2B4C7E"/><rect x="0" y="{y}" width="{w}" height="6" fill="#D6E8F5"/>'
    if beskyttelse:
        s += f'<rect x="0" y="{y - beskyttelse_h}" width="{w}" height="{beskyttelse_h}" fill="{beskyttelse}"/>'
    return s


def to_paneler(venstre, højre, h=230):
    return svg(h, venstre + højre.replace("translate(0,0)", "translate(208,0)", 1), w=W)


# ---------------------------------------------------------------- tegninger pr. side

def _draaber_paa(y, farve="#9CC9EA"):
    return "".join(
        f'<circle cx="{cx}" cy="{y - r}" r="{r}" fill="{farve}" stroke="#5B9BD0" stroke-width="1"/>'
        f'<circle cx="{cx - r / 3}" cy="{y - r - r / 3}" r="{r / 4}" fill="#fff" opacity=".8"/>'
        for cx, r in [(250, 8), (285, 6), (318, 9), (352, 5)]
    )


def _vand_paneler(beskyttelse_navn, beskyttelse_farve):
    uden = panel(
        0, "Uden beskyttelse",
        overflade()
        + '<g class="fx-snavs">' + "".join(f'<circle cx="{x}" cy="157" r="1.8" fill="#8A6A3A"/>' for x in (70, 82, 96, 110, 122)) + "</g>"
        + '<circle class="fx-draabe-flad" cx="96" cy="148" r="12" fill="#9CC9EA" stroke="#5B9BD0" stroke-width="1"/>',
        "Vandet lægger sig fladt", "og efterlader kalk og snavs",
    )
    med = panel(
        0, f"Med {beskyttelse_navn}",
        overflade(beskyttelse=beskyttelse_farve)
        + '<circle class="fx-draabe-rul" cx="50" cy="142" r="12" fill="#9CC9EA" stroke="#5B9BD0" stroke-width="1"/>',
        "Vandet perler af", "og tager snavset med",
    )
    return to_paneler(uden, med)


def coating_lag():
    s, h = lagsnit(LAK, nyt=("Keramisk coating", GULD, 20, "#fff"), top=46,
                   efter_svg='<g class="fx-nyt-tekst">' + _draaber_paa(46) + "</g>")
    return fig("Opbygning", "Sådan ligger coatingen på bilen",
               s, "Bilens lak består af flere lag. Coatingen lægger sig som et tyndt, hårdt og glat lag øverst, oven på klarlakken, og tager imod vejsalt, snavs og sol.")


def coating_virkning():
    return fig("Virkning", "Det sker, når det regner", _vand_paneler("coating", GULD),
               "På en coatet bil kan vandet ikke lægge sig fladt. Det trækker sig sammen til runde perler, der ruller af og tager snavset med. Derfor bliver bilen ikke så hurtigt beskidt og er nemmere at vaske.")


def forsegling_lag():
    s, h = lagsnit(LAK, nyt=("Lakforsegling", "#C9A866", 16, NAVY), top=44,
                   efter_svg='<g class="fx-nyt-tekst">' + _draaber_paa(44) + "</g>")
    return fig("Opbygning", "Sådan ligger lakforseglingen på bilen", s,
               "En lakforsegling er et tyndt, glat lag af kunststof oven på klarlakken. Det er tyndere og blødere end en keramisk coating, men lægger sig på samme måde og beskytter lakken.")


def forsegling_holdbarhed():
    rækker = [
        ("Voks", 70, "uger til få måneder", "#D9C9A6", "b1"),
        ("Lakforsegling", 165, "måneder", "#C9A866", "b2"),
        ("Keramisk coating", 290, "et til flere år", GULD, "b3"),
    ]
    indre = ""
    for i, (navn, bredde, tekst, farve, kl) in enumerate(rækker):
        y = 22 + i * 58
        indre += (f'<text x="0" y="{y}" class="t" fill="{NAVY}">{navn}</text>'
                  f'<rect x="0" y="{y + 8}" width="{W}" height="22" rx="6" fill="#F1EEE6"/>'
                  f'<rect class="fx-soejle {kl}" x="0" y="{y + 8}" width="{bredde}" height="22" rx="6" fill="{farve}"/>'
                  f'<text x="{bredde + 8}" y="{y + 23.5}" class="ts" fill="#475467">{tekst}</text>')
    return fig("Holdbarhed", "Hvor længe holder beskyttelsen?", svg(186, indre),
               "Lakforsegling ligger midt imellem: den holder længere end voks, men ikke så længe som en keramisk coating. Hvor længe præcis afhænger af produktet, og af hvor meget og hvordan bilen bliver vasket.")


def polering_lag():
    s, h = lagsnit(LAK, top=60)
    klar_top = h - 4 - sum(x[2] for x in LAK)
    ridser = "".join(
        f'<path class="fx-ridse r{i + 1}" d="M{x - 6},{klar_top} L{x},{klar_top + 8} L{x + 6},{klar_top}" fill="{NAVY}" opacity=".9"/>'
        for i, x in enumerate((110, 160, 210, 260, 310))
    )
    rondel = (f'<g class="fx-rondel"><rect x="28" y="{klar_top - 34}" width="56" height="30" rx="8" fill="{GULD}"/>'
              f'<rect x="48" y="{klar_top - 52}" width="16" height="18" rx="3" fill="{NAVY}"/>'
              f'<text x="56" y="{klar_top - 14}" text-anchor="middle" class="ts" fill="#fff">rondel</text></g>')
    s = s.replace("</svg>", ridser + rondel + "</svg>")
    return fig("Processen", "Sådan fjerner polering ridserne", s,
               "Ridserne sidder i klarlakken, det øverste og klare lag. Poleremaskinen sliber en meget lille smule af klarlakken væk, så overfladen bliver jævn igen, og ridserne forsvinder. Klarlakken er tyndere end et stykke papir, så det kræver erfaring.")


def polering_lys():
    zigzag = "M0,160 " + " ".join(f"L{x},{160 if i % 2 else 154}" for i, x in enumerate(range(12, 193, 12)))
    før = panel(
        0, "Før: ridset lak",
        '<rect x="0" y="160" width="192" height="26" fill="#2B4C7E"/>'
        f'<path d="{zigzag} L192,186 L0,186 Z" fill="#D6E8F5"/>'
        '<circle cx="24" cy="52" r="12" fill="#F5C451"/>'
        '<line class="fx-straale" x1="34" y1="62" x2="96" y2="154" stroke="#F5C451" stroke-width="3"/>'
        '<line class="fx-straale s2" x1="96" y1="154" x2="40" y2="110" stroke="#F5C451" stroke-width="2"/>'
        '<line class="fx-straale s3" x1="96" y1="154" x2="110" y2="70" stroke="#F5C451" stroke-width="2"/>'
        '<line class="fx-straale s4" x1="96" y1="154" x2="170" y2="118" stroke="#F5C451" stroke-width="2"/>',
        "Lyset spredes i alle retninger.", "Lakken ser mat og ridset ud",
    )
    efter = panel(
        0, "Efter polering",
        overflade()
        + '<circle cx="24" cy="52" r="12" fill="#F5C451"/>'
        + '<line class="fx-straale" x1="34" y1="62" x2="96" y2="160" stroke="#F5C451" stroke-width="3"/>'
        + '<line class="fx-straale s2" x1="96" y1="160" x2="158" y2="62" stroke="#F5C451" stroke-width="3"/>',
        "Lyset kastes pænt tilbage.", "Lakken skinner og har dybde",
    )
    return fig("Virkning", "Derfor skinner lakken bagefter", to_paneler(før, efter),
               "En ridset overflade spreder lyset i alle retninger, og så ser lakken mat ud. Når overfladen er glat igen, kaster den lyset pænt tilbage, og farven får sin glans og dybde tilbage.")


def ppf_lag():
    s, h = lagsnit(LAK, nyt=("Lakbeskyttelsesfilm (PPF)", "#BFDCEB", 30, NAVY), top=20)
    return fig("Opbygning", "Sådan ligger filmen på bilen", s,
               "PPF er en klar, tyk og sej plastfilm, der limes oven på lakken. Den er mange gange tykkere end en coating, og det er netop tykkelsen, der gør, at den kan tage imod stenslag.")


def ppf_stenslag():
    sten = '<path d="M-7,-5 L3,-8 L8,0 L2,7 L-6,5 Z" fill="#6B7280"/>'
    uden = panel(
        0, "Uden film",
        overflade()
        + f'<g transform="translate(110,152)"><g class="fx-sten-ind">{sten}</g></g>'
        + '<path class="fx-skade" d="M102,160 L106,172 L114,174 L118,160 Z" fill="#8E98A5"/>',
        "Stenen slår et hak i lakken.", "Skaden bliver siddende",
    )
    med = panel(
        0, "Med PPF",
        overflade(beskyttelse="#BFDCEB", beskyttelse_h=12)
        + f'<g transform="translate(110,140)"><g class="fx-sten-preller">{sten}</g></g>'
        + '<path class="fx-hel" d="M102,148 Q110,154 118,148" stroke="#5B7A90" stroke-width="2" fill="none"/>',
        "Filmen tager slaget.", "Små mærker retter sig ud igen",
    )
    return fig("Virkning", "Det sker ved et stenslag", to_paneler(uden, med),
               "Uden film slår en sten et hak helt ned gennem lakken. Med PPF tager filmen imod slaget, og lakken under er uskadt. Mange film er selvhelende: fine mærker forsvinder igen med varme fra solen.")


def _bil(fill, klasse=""):
    krop = ("M30,150 L30,124 Q32,110 52,106 L112,98 L154,70 Q164,63 180,63 L262,63 Q278,63 290,74 L322,98 "
            "L354,104 Q370,108 370,124 L370,150 Z")
    return f'<path d="{krop}" fill="{fill}"{klasse}/>'


def _bil_detaljer():
    vinduer = ('<path d="M124,98 L160,72 Q166,68 176,68 L212,68 L212,98 Z" fill="#DCE6F0"/>'
               '<path d="M220,68 L260,68 Q272,68 282,77 L304,98 L220,98 Z" fill="#DCE6F0"/>')
    hjul = "".join(f'<circle cx="{x}" cy="150" r="22" fill="#1F2937"/><circle cx="{x}" cy="150" r="9" fill="#9CA3AF"/>' for x in (104, 300))
    return vinduer + hjul


def folie_lag():
    s, h = lagsnit(LAK, nyt=("Folie (vinyl)", "#4A4F57", 26, "#fff"), top=20)
    return fig("Opbygning", "Sådan ligger folien på bilen", s,
               "Folien er en tynd vinylfilm med lim på bagsiden. Den lægges oven på den originale lak, som bliver liggende urørt nedenunder.")


def folie_skift():
    indre = (
        '<clipPath id="folieklip"><rect x="30" y="60" width="0" height="100">'
        '<animate attributeName="width" values="0;0;340;340;0;0" keyTimes="0;.08;.38;.6;.9;1" dur="8s" repeatCount="indefinite"/>'
        "</rect></clipPath>"
        + _bil("#2B4C7E")
        + '<g clip-path="url(#folieklip)">' + _bil("#4A4F57") + "</g>"
        + _bil_detaljer()
        + f'<text x="200" y="30" text-anchor="middle" class="th fx-folie-tekst-paa">Folie på: ny farve</text>'
        + f'<text x="200" y="30" text-anchor="middle" class="th fx-folie-tekst-af">Folie af: lakken er som før</text>'
    )
    return fig("Virkning", "Ny farve, uden at male bilen", svg(184, indre),
               "Med folie kan bilen skifte farve eller få et mat eller blankt udtryk, uden at den bliver malet. Når folien en dag tages af, er den originale lak under den beskyttet og som før.")


def lakrens_lag():
    s, h = lagsnit(LAK, top=60)
    klar_top = h - 4 - sum(x[2] for x in LAK)
    snavs = "".join(
        f'<circle class="fx-ridse r{i + 1}" cx="{x}" cy="{klar_top}" r="4" fill="#A0522D"/>'
        for i, x in enumerate((120, 165, 215, 255, 305))
    )
    ler = (f'<g class="fx-ler"><rect x="22" y="{klar_top - 30}" width="62" height="28" rx="10" fill="#D8C7A3"/>'
           f'<text x="53" y="{klar_top - 12}" text-anchor="middle" class="ts" fill="{NAVY}">ler</text>'
           + "".join(f'<circle class="fx-ler-snavs" cx="{x}" cy="{klar_top - 3}" r="2.6" fill="#A0522D"/>' for x in (36, 48, 60, 72))
           + "</g>")
    s = s.replace("</svg>", snavs + ler + "</svg>")
    return fig("Processen", "Sådan virker lakrens", s,
               "Små partikler af flyverust, tjære og vejstøv bider sig fast i klarlakken. De sidder for fast til en almindelig vask. Leret glider hen over den våde lak og trækker partiklerne ud, så lakken bliver glat som glas.")


def ozon_bil():
    lugt = "".join(
        f'<g class="fx-lugt l{i % 5 + 1}"><circle cx="{x}" cy="{y}" r="4" fill="#7C8B5A"/><circle cx="{x + 6}" cy="{y - 3}" r="3" fill="#97A56E"/><circle cx="{x + 3}" cy="{y + 5}" r="3" fill="#7C8B5A"/></g>'
        for i, (x, y) in enumerate([(150, 92), (190, 84), (235, 90), (270, 84), (210, 118), (165, 122), (255, 120)])
    )
    ozon = "".join(
        f'<g class="fx-ozon"><circle cx="{x}" cy="{y}" r="4" fill="#3B82C4"/><circle cx="{x + 7}" cy="{y}" r="4" fill="#3B82C4"/><circle cx="{x + 3.5}" cy="{y - 6}" r="4" fill="#3B82C4"/></g>'
        for x, y in [(160, 110), (200, 96), (240, 112), (280, 100), (185, 128)]
    )
    frisk = "".join(
        f'<path class="fx-frisk" d="M{x},{y} l22,0 m-7,-6 l7,6 l-7,6" stroke="#3B82C4" stroke-width="2.5" fill="none"/>'
        for x, y in [(318, 86), (318, 108)]
    )
    indre = (
        _bil("#EEF2F6").replace('fill="#EEF2F6"', 'fill="#EEF2F6" stroke="#9CA3AF" stroke-width="2"')
        + '<circle cx="104" cy="150" r="22" fill="#1F2937"/><circle cx="300" cy="150" r="22" fill="#1F2937"/>'
        + '<rect x="58" y="112" width="40" height="26" rx="5" fill="#101828"/><text x="78" y="129" text-anchor="middle" class="ts" fill="#fff">ozon</text>'
        + lugt + ozon + frisk
        + '<text x="200" y="30" text-anchor="middle" class="th fx-fase f1">1. Lugten sidder i luft og stof</text>'
        + '<text x="200" y="30" text-anchor="middle" class="th fx-fase f2">2. Ozon bryder lugten ned</text>'
        + '<text x="200" y="30" text-anchor="middle" class="th fx-fase f3">3. Bilen luftes ud</text>'
    )
    return fig("Processen", "Sådan fjerner ozon lugten", svg(184, indre),
               "En ozonmaskine laver ozon inde i den lukkede bil. Ozonen når ind overalt, også i sæder, loft og ventilation, og nedbryder de små stoffer, der lugter. Bagefter bliver bilen luftet grundigt ud, før nogen sætter sig ind i den.")


def solfilm_lag():
    lag = [("Ude: glasset i ruden", "#CFE5F2", 34, NAVY), ("Lim", "#EDE7D6", 14, NAVY)]
    s, h = lagsnit(lag, nyt=("Solfilm", "#3A3F47", 24, "#fff"), top=26,
                   top_svg=f'<text x="12" y="18" class="ts" fill="#475467">Inde i bilen</text>')
    return fig("Opbygning", "Sådan sidder solfilmen på ruden", s,
               "Solfilmen er en tynd film, der lægges på indersiden af ruden. Den sidder beskyttet mod vejr, vask og skrabere og tones i den styrke, du vælger.")


def solfilm_sol():
    def rude(film):
        s = '<rect x="92" y="40" width="10" height="132" fill="#CFE5F2" stroke="#9DBFD6"/>'
        if film:
            s += '<rect x="102" y="40" width="5" height="132" fill="#3A3F47"/>'
        s += '<circle cx="28" cy="64" r="14" fill="#F5C451"/>'
        s += '<text x="46" y="168" text-anchor="middle" class="ts" fill="#475467">ude</text><text x="150" y="168" text-anchor="middle" class="ts" fill="#475467">inde</text>'
        return s
    uden = panel(
        0, "Uden solfilm",
        rude(False)
        + "".join(f'<line class="fx-straale s{i + 1}" x1="40" y1="{70 + i * 14}" x2="180" y2="{96 + i * 30}" stroke="#F59E0B" stroke-width="3"/>' for i in range(3)),
        "Solen varmer bilen op", "og blænder",
    )
    med = panel(
        0, "Med solfilm",
        rude(True)
        + "".join(f'<polyline class="fx-straale s{i + 1}" points="40,{70 + i * 14} 100,{82 + i * 20} 50,{110 + i * 24}" stroke="#F59E0B" stroke-width="3" fill="none"/>' for i in range(3))
        + '<line class="fx-straale s4" x1="107" y1="104" x2="180" y2="124" stroke="#F59E0B" stroke-width="1.2" opacity=".7"/>',
        "Det meste af varmen og", "UV-lyset holdes ude",
    )
    return fig("Virkning", "Det sker, når solen skinner", to_paneler(uden, med),
               "Solfilmen kaster en stor del af solens varme og næsten alt UV-lys tilbage. Bilen bliver køligere i solen, blænder mindre, og sæder og plast falmer ikke så hurtigt.")


FIGURER = {
    "coating-lag": coating_lag,
    "coating-virkning": coating_virkning,
    "forsegling-lag": forsegling_lag,
    "forsegling-holdbarhed": forsegling_holdbarhed,
    "polering-lag": polering_lag,
    "polering-lys": polering_lys,
    "ppf-lag": ppf_lag,
    "ppf-stenslag": ppf_stenslag,
    "folie-lag": folie_lag,
    "folie-skift": folie_skift,
    "lakrens-lag": lakrens_lag,
    "ozon-bil": ozon_bil,
    "solfilm-lag": solfilm_lag,
    "solfilm-sol": solfilm_sol,
}


def indsæt(tekst):
    import re
    return re.sub(r"<!--FIG:([a-z\-]+)-->", lambda m: FIGURER[m.group(1)](), tekst)
