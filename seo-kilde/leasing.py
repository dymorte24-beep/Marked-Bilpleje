# -*- coding: utf-8 -*-
"""Indhold til /leasing/ (aflevering af leasing-, abonnements- og lejebil).
Bygges af byg_sider.py -> byg_leasing(). Ingen priser/beløb og ingen datoer."""

FAQ = [
    ("Gælder det også for bilabonnement og lejebiler?",
     "Ja. Leasing, bilabonnement og langtidsleje fungerer på samme måde ved afleveringen: bilen bliver gennemgået for skader og slid. Tjek din egen aftale for, hvad der regnes som normalt slid."),
    ("Kan en bilplejer fjerne ridser før afleveringen?",
     "Fine ridser i lakkens overflade kan ofte poleres væk. Ridser, du kan mærke med neglen, og buler kræver typisk et værksted."),
    ("Skal bilen være rengjort, når den afleveres?",
     "Det er en god idé. En beskidt bil kan skjule skader, og mange udlejere forventer, at bilen afleveres ren. En ren bil giver også en mere retvisende gennemgang."),
    ("Hvad er normalt slid på en leasingbil?",
     "Det står i din leasingaftale eller i leasingselskabets vejledning. Typisk regnes små brugsspor som normalt slid, mens ridser gennem lakken, buler, flænger og lugt ofte ikke gør."),
    ("Hvornår skal leasingbilen klargøres?",
     "Book bilplejeren gerne en til to uger før afleveringen. Så er der tid til at få et værksted til at se på bilen, hvis noget ikke kan klares med polering og rens."),
    ("Kan stenslag fjernes før afleveringen?",
     "Stenslag, der går gennem lakken, kræver typisk et værksted eller en lakreparation. En bilplejer kan rense og polere området, så det ser pænere ud, og fortælle dig, om det er værd at få repareret."),
    ("Hvilken løsning skal jeg vælge?",
     "Er bilen i god stand, er den billige løsning ofte nok. Har bilen fine ridser eller pletter, så vælg det almindelige tjek. Har bilen været hårdt brugt, eller vil du være helt sikker, så vælg den grundige løsning. Bilplejeren kan også se på bilen og give dig et råd."),
]

# Små streg-ikoner (samme stil som forsiden)
def ikon(sti):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + sti + '</svg>')

IKON_SOEG = ikon('<circle cx="10" cy="10" r="6"/><path d="M20 20l-5.5-5.5"/>')
IKON_LISTE = ikon('<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2"/>')
IKON_SPRAY = ikon('<path d="M4 20h10l2-9H6z"/><path d="M9 11V7h4v4"/><path d="M13 5h3M18 4l2-1M18 7h3M18 10l2 1"/>')
IKON_KAMERA = ikon('<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>')
IKON_TJEK = ikon('<path d="M5 12l5 5L20 7"/>')
IKON_SKRUE = ikon('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.5-.5-.5-2.5z"/>')

TRIN = [
    (IKON_LISTE, "Tjek bilen", "I god tid før",
     "Gå bilen igennem i dagslys med listen nedenfor. Læs også din aftale om normalt slid."),
    (IKON_SOEG, "Vælg løsning", "Når du kender bilens stand",
     "Vælg mellem den billige løsning, det almindelige tjek eller så grundigt som muligt."),
    (IKON_SPRAY, "Book en bilplejer", "Gerne 1-2 uger før",
     "Find en bilplejer nær dig. Så er der tid til et værksted, hvis der er brug for det."),
    (IKON_KAMERA, "Aflever bilen", "På afleveringsdagen",
     "Tag dine egne billeder af bilen, og husk nøgler, kabler og udstyr."),
]

LØSNINGER = [
    {
        "navn": "Den billige løsning",
        "niveau": "kr",
        "billede": "/img/leasing/garage-vask.jpg",
        "passer": "Bilen er i god stand og skal bare stå pænt.",
        "punkter": ["Grundig udvendig vask", "Rens af fælge", "Støvsugning af kabinen", "Aftørring af ruder og plastik"],
        "fremhævet": False,
    },
    {
        "navn": "Det almindelige tjek",
        "niveau": "kr kr",
        "billede": "/img/leasing/interioer.jpg",
        "passer": "Bilen har fine ridser, pletter eller er brugt i hverdagen med børn eller hund.",
        "punkter": ["Alt fra den billige løsning", "Let polering af fine ridser", "Indvendig rens af sæder og tæpper",
                    "Fjernelse af hundehår", "Gennemgang af lak og fælge"],
        "fremhævet": True,
    },
    {
        "navn": "Så grundigt som muligt",
        "niveau": "kr kr kr",
        "billede": "/img/leasing/polering.jpg",
        "passer": "Bilen har været hårdt brugt, eller du vil være helt sikker på en god gennemgang.",
        "punkter": ["Alt fra det almindelige tjek", "Polering i flere trin", "Dybderensning af hele kabinen",
                    "Fjernelse af lugt og pletter", "Rens af motorrum og dørkarme"],
        "fremhævet": False,
    },
]

TJEKLISTE = [
    ("Udvendigt", [
        ("Ridser og swirls i lakken", "Polering"),
        ("Stenslag på front og motorhjelm", "Værksted"),
        ("Buler i døre og skærme", "Værksted"),
        ("Snavs, fugleklatter og harpiks", "Vask"),
    ]),
    ("Fælge og dæk", [
        ("Fastbrændt bremsestøv", "Fælgrens"),
        ("Kantskader på fælgene", "Værksted"),
        ("Slidte eller skadede dæk", "Dækforhandler"),
    ]),
    ("Indvendigt", [
        ("Pletter på sæder og tæpper", "Rens"),
        ("Hundehår og sand", "Rens"),
        ("Lugt af røg, dyr eller mad", "Lugtfjerning"),
        ("Flænger eller huller i sæder", "Værksted"),
    ]),
    ("Udstyr", [
        ("Ekstra nøgle", "Find frem"),
        ("Ladekabel og bagagerumsdækken", "Find frem"),
        ("Servicebog og papirer", "Find frem"),
    ]),
]

KAN_KLARES = ["Fine ridser og swirls i lakken", "Mat og kedelig lak", "Pletter på sæder og tæpper",
              "Hundehår, sand og snavs", "Lugt i kabinen", "Fastbrændt bremsestøv på fælge"]
VÆRKSTED = ["Ridser du kan mærke med neglen", "Buler", "Stenslag gennem lakken", "Kantskader på fælge",
            "Flænger i sæder", "Skader på ruder og lygter"]

SEO_TEKST = """      <p>En <strong>klargøring af leasingbilen</strong> før aflevering handler om at give bilen den bedst mulige gennemgang. Når bilen er vasket, poleret og renset indvendigt, kan taksatoren se den, som den virkelig er, og mange små brugsspor er væk.</p>
      <p>Det gælder også, hvis du skal <strong>aflevere en abonnementsbil</strong> eller en <strong>lejebil</strong>, som du har haft i flere måneder. Gennemgangen foregår på samme måde, og det er de samme ting, der bliver kigget efter: lak, fælge, kabine og udstyr.</p>
      <p>På FindBilplejere.dk kan du finde bilplejere i <a href="/bilpleje/odense/">Odense</a>, <a href="/bilpleje/svendborg/">Svendborg</a> og resten af Fyn, og i flere byer i resten af Danmark. Se hvad hver bilplejer tilbyder, hvor de ligger, og kontakt dem direkte.</p>"""
