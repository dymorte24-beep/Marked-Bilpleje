# -*- coding: utf-8 -*-
"""Sider til én købs-søgning: én ydelse i ét område, fx "rengøring af bil Fyn".
Listen viser KUN bilplejere i området, der selv har ydelsen på deres profil, og en
tabel viser hvem der laver hvad. Det er ægte, lokalt indhold, så siden ikke er en
tynd kopi af bysiden (Google: "doorway pages").
Ingen priser og ingen datoer i teksterne (Daniels regel)."""

# Kolonner i "hvem laver hvad"-tabellen: (overskrift, ord der skal stå i en af ydelserne)
KOLONNER_RENGOERING = [
    ("Indvendig", ["indvendig"]),
    ("Udvendig", ["udvendig"]),
    ("Sæderens", ["sæde"]),
    ("Kommer ud til dig", ["mobil"]),
]

YDELSESSIDER = [
    {
        "slug": "rengoering-af-bil",
        "omraade": "fyn",
        "omraade_navn": "Fyn",
        "praep": "på",
        "kort": "Rengøring af bil",
        # Bilplejeren skal have mindst én af disse i sine ydelser for at komme med.
        "kraever": ["indvendig", "udvendig", "sæde", "rens"],
        "kolonner": KOLONNER_RENGOERING,
        "titel": "Rengøring af bil på Fyn – find en bilplejer",
        "beskrivelse": "Find rengøring af bil på Fyn: indvendig rengøring, udvendig vask og sæderens. Se hvilke bilplejere i Odense, Svendborg og på Midtfyn der laver hvad, og kontakt dem direkte. Gratis.",
        "h1": "Rengøring af bil på Fyn",
        "intro": "Skal bilen gøres ren indvendigt, udvendigt eller begge dele? Her er bilplejerne på Fyn, der laver rengøring af bil, og hvad hver af dem tilbyder. Du kontakter dem direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Indvendig eller udvendig rengøring af bilen?", """      <p><strong>Indvendig rengøring af bil</strong> er støvsugning, rens af plast, ruder og måtter, og ofte rens af sæder og tæpper. Det er det, de fleste søger efter, når bilen er blevet beskidt indeni efter børn, hund eller arbejde.</p>
      <p><strong>Udvendig rengøring</strong> er en skånsom håndvask af lak, fælge og ruder, så snavs og vejsalt kommer af uden ridser. Mange bilplejere kan lægge voks eller lakforsegling på bagefter, så bilen holder sig ren længere.</p>
      <p>Vil du have begge dele, så sig det, når du kontakter bilplejeren. <a href="/guide/rengoering-af-bil/">Læs vores guide til rengøring af bil</a>.</p>"""),
            ("Det skal du fortælle, når du kontakter en bilplejer", """      <ul>
        <li>Hvilken bil det er, og om det er en lille bil, en stationcar eller en SUV.</li>
        <li>Om det er indvendig, udvendig eller begge dele.</li>
        <li>Om der er pletter, dyrehår eller lugt. Så kan bilplejeren tage det rigtige udstyr med.</li>
        <li>Om du helst vil aflevere bilen, eller om bilplejeren skal komme ud til dig.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvem laver indvendig rengøring af bil på Fyn?",
             "{indvendig}"),
            ("Kan en bilplejer komme ud til mig på Fyn?",
             "{mobil}"),
            ("Hvad er forskellen på en bilvask og rengøring hos en bilplejer?",
             "En vaskehal vasker kun bilen udvendigt med børster. En bilplejer vasker i hånden, så lakken ikke ridses, og gør også bilen ren indvendigt: støvsugning, sæder, plast, ruder og lugt."),
            ("Koster det noget at bruge FindBilplejere.dk?",
             "Nej. Det er gratis at søge, og du kontakter bilplejeren direkte på telefon, mail eller hjemmeside. Der er ingen mellemled."),
        ],
        "guides": ["rengoering-af-bil", "vask-bilen-om-vinteren", "klargoering-foer-salg"],
    },
]
