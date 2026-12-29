# -*- coding: utf-8 -*-
"""Sider til én købs-søgning: én ydelse i ét område, fx "rengøring af bil Fyn".
Listen viser KUN bilplejere i området, der selv har ydelsen på deres profil, og en
tabel viser hvem der laver hvad. Det er ægte, lokalt indhold, så siden ikke er en
tynd kopi af bysiden (Google: "doorway pages").
Ingen priser og ingen datoer i teksterne (Daniels regel)."""

# Kolonner i "hvem laver hvad"-tabellen: (overskrift, ord der skal stå i en af ydelserne)
KOLONNER_LAK = [
    ("Polering", ["polering"]),
    ("Keramisk coating", ["coating"]),
    ("Voks / lakforsegling", ["voks", "lakforsegling"]),
    ("Kommer ud til dig", ["mobil"]),
]

KOLONNER_ALT = [
    ("Indvendig", ["indvendig"]),
    ("Polering", ["polering"]),
    ("Coating", ["coating"]),
    ("Kommer ud til dig", ["mobil"]),
]

FAQ_GRATIS = ("Koster det noget at bruge FindBilplejere.dk?",
              "Nej. Det er gratis at søge, og du kontakter bilplejeren direkte på telefon, mail eller hjemmeside. Der er ingen mellemled.")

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
        "titel": "Rengøring og klargøring af bil på Fyn",
        "beskrivelse": "Find rengøring og klargøring af bil på Fyn: indvendig rengøring, udvendig vask og sæderens. Se hvem i Odense, Svendborg og på Midtfyn der laver hvad. Gratis.",
        "h1": "Rengøring og klargøring af bil på Fyn",
        "intro": "Skal bilen gøres ren indvendigt, udvendigt eller begge dele? Her er bilplejerne på Fyn, der laver rengøring af bil, og hvad hver af dem tilbyder. Du kontakter dem direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Indvendig eller udvendig rengøring af bilen?", """      <p><strong>Indvendig rengøring af bil</strong> er støvsugning, rens af plast, ruder og måtter, og ofte rens af sæder og tæpper. Det er det, de fleste søger efter, når bilen er blevet beskidt indeni efter børn, hund eller arbejde.</p>
      <p><strong>Udvendig rengøring</strong> er en skånsom håndvask af lak, fælge og ruder, så snavs og vejsalt kommer af uden ridser. Mange bilplejere kan lægge voks eller lakforsegling på bagefter, så bilen holder sig ren længere.</p>
      <p>Vil du have begge dele, så sig det, når du kontakter bilplejeren. <a href="/guide/rengoering-af-bil/">Læs vores guide til rengøring af bil</a>.</p>"""),
            ("Klargøring af bil før salg eller aflevering", """      <p>En <strong>klargøring af bil</strong> er en grundig rengøring indvendigt og udvendigt, så bilen står så pænt som muligt. Mange får bilen klargjort, før den skal sælges, eller før en leasingbil skal afleveres. Bilplejerne herover, der laver både indvendig og udvendig rengøring, kan klargøre bilen. Sig, hvad bilen skal bruges til, når du kontakter dem. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste til klargøring før salg</a>.</p>"""),
            ("Det skal du fortælle, når du kontakter en bilplejer", """      <ul>
        <li>Hvilken bil det er, og om det er en lille bil, en stationcar eller en SUV.</li>
        <li>Om det er indvendig, udvendig eller begge dele.</li>
        <li>Om der er pletter, dyrehår eller lugt. Så kan bilplejeren tage det rigtige udstyr med.</li>
        <li>Om du helst vil aflevere bilen, eller om bilplejeren skal komme ud til dig.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvem laver indvendig rengøring af bil på Fyn?",
             "{har:indvendig} laver indvendig rengøring af bil på Fyn."),
            ("Kan en bilplejer komme ud til mig på Fyn?",
             "{mobil}"),
            ("Hvad er forskellen på en bilvask og rengøring hos en bilplejer?",
             "En vaskehal vasker kun bilen udvendigt med børster. En bilplejer vasker i hånden, så lakken ikke ridses, og gør også bilen ren indvendigt: støvsugning, sæder, plast, ruder og lugt."),
            FAQ_GRATIS,
        ],
        "guides": ["rengoering-af-bil", "vask-bilen-om-vinteren", "klargoering-foer-salg"],
    },

    {
        "slug": "polering-af-bil",
        "omraade": "fyn",
        "omraade_navn": "Fyn",
        "praep": "på",
        "kort": "Polering af bil",
        "kraever": ["polering"],
        "kolonner": KOLONNER_LAK,
        "titel": "Bilpolering på Fyn – polering af bil",
        "beskrivelse": "Find bilpolering og polering af bil på Fyn. Se hvilke bilplejere i Odense og på Sydfyn der polerer bilen, fjerner ridser og mat lak og lægger coating på. Kontakt dem direkte. Gratis.",
        "h1": "Bilpolering og polering af bil på Fyn",
        "intro": "Er lakken blevet mat, eller har bilen fine ridser og swirls? En bilpolering kan give den glansen tilbage. Her er bilplejerne på Fyn, der polerer biler, og hvad de ellers tilbyder. Du kontakter dem direkte, og det er gratis.",
        "sektioner": [
            ("Hvad gør en polering ved bilen?", """      <p>Ved en <strong>polering af bil</strong> sliber bilplejeren et meget tyndt lag af lakken med en maskine og poleringsmiddel. Så forsvinder fine ridser, swirls og mat lak, og farven bliver dyb og blank igen.</p>
      <p>Mange vælger at få lagt <strong>keramisk coating</strong> eller lakforsegling på bagefter. Det låser glansen fast og gør bilen lettere at holde ren. <a href="/guide/polering-eller-coating/">Læs forskellen på polering og coating</a>.</p>"""),
            ("Det skal du fortælle, når du kontakter en bilplejer", """      <ul>
        <li>Hvilken bil det er, og hvilken farve den har.</li>
        <li>Om du vil have fjernet ridser, eller bare have glansen tilbage.</li>
        <li>Om du også vil have coating eller voks bagefter.</li>
        <li>Om du helst vil aflevere bilen, eller om bilplejeren skal komme ud til dig.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvem laver polering af bil på Fyn?", "{har:polering} laver polering af bil på Fyn."),
            ("Kan polering fjerne ridser i lakken?", "Fine ridser og swirls i det øverste lag kan som regel poleres væk. Dybe ridser, hvor du kan mærke dem med neglen, kræver ofte en lakering. Bilplejeren kan se på bilen og sige, hvad der kan lade sig gøre."),
            ("Hvem kan lægge keramisk coating på efter poleringen?", "{har:coating} laver keramisk coating på Fyn."),
            FAQ_GRATIS,
        ],
        "guides": ["polering-eller-coating", "hvad-er-polering-af-bil", "klargoering-foer-salg"],
    },
    {
        "slug": "keramisk-coating",
        "omraade": "fyn",
        "omraade_navn": "Fyn",
        "praep": "på",
        "kort": "Keramisk coating",
        "kraever": ["coating"],
        "kolonner": KOLONNER_LAK,
        "titel": "Keramisk coating og lakforsegling på Fyn",
        "beskrivelse": "Find keramisk coating og lakforsegling af bil på Fyn, i Svendborg, Ringe og Odense. Se hvilke bilplejere der lægger coating på, og kontakt dem direkte. Gratis.",
        "h1": "Keramisk coating på Fyn",
        "intro": "Keramisk coating er et hårdt, blankt lag, der beskytter lakken og gør bilen meget lettere at holde ren. Her er bilplejerne på Fyn, der lægger coating på bilen. Du kontakter dem direkte, og det er gratis.",
        "sektioner": [
            ("Hvad er keramisk coating?", """      <p><strong>Keramisk coating</strong> er en væske, som bilplejeren lægger på lakken, hvor den hærder op til et tyndt, hårdt lag. Vand og snavs har svært ved at sidde fast, så bilen bliver lettere at vaske og holder glansen længere end med voks.</p>
      <p>Før coatingen bliver lakken som regel renset og poleret, så ridser og mat lak ikke bliver låst fast under laget. <a href="/guide/hvad-er-keramisk-coating/">Læs mere om keramisk coating</a>.</p>"""),
            ("Det skal du fortælle, når du kontakter en bilplejer", """      <ul>
        <li>Hvilken bil det er, og om den er ny eller brugt.</li>
        <li>Om lakken har ridser eller er mat, så den skal poleres først.</li>
        <li>Om fælge og ruder også skal have coating.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvem laver keramisk coating på Fyn?", "{har:coating} laver keramisk coating på Fyn."),
            ("Skal bilen poleres før coating?", "Som regel ja. Coatingen låser lakken fast, som den er, så ridser og mat lak bør poleres væk først. Bilplejeren ser på lakken og siger, om det er nødvendigt."),
            ("Hvem laver lakforsegling af bil på Fyn?", "{har:lakforsegling} laver lakforsegling eller voks på Fyn."),
            ("Hvad er forskellen på coating og voks?", "Voks ligger oven på lakken og skal lægges på igen jævnligt. Keramisk coating hærder til et hårdere lag, der holder meget længere og beskytter bedre mod snavs og vejsalt."),
            FAQ_GRATIS,
        ],
        "guides": ["hvad-er-keramisk-coating", "polering-eller-coating", "hvad-er-lakforsegling"],
    },
    {
        "slug": "rengoering-af-bil",
        "omraade": "fyn",
        "by": "odense",
        "omraade_navn": "Odense",
        "praep": "i",
        "kort": "Rengøring af bil",
        "kraever": ["indvendig", "udvendig", "sæde", "rens"],
        "kolonner": KOLONNER_RENGOERING,
        "titel": "Indvendig rengøring af bil i Odense",
        "beskrivelse": "Find rengøring af bil i Odense: indvendig rengøring, udvendig håndvask og sæderens. Se hvilke bilplejere i Odense der laver hvad, og kontakt dem direkte. Gratis.",
        "h1": "Rengøring af bil i Odense",
        "intro": "Skal bilen gøres ren indvendigt, udvendigt eller begge dele? Her er bilplejerne i Odense, der laver rengøring af bil, og hvad hver af dem tilbyder. Du kontakter dem direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Indvendig rengøring af bil i Odense", """      <p>Den mest søgte opgave i Odense er <strong>indvendig rengøring af bil</strong>: støvsugning, rens af sæder, tæpper, plast og ruder, og fjernelse af pletter, dyrehår og lugt. Skriv gerne, hvad bilen trænger til, når du kontakter bilplejeren, så de kan tage det rigtige udstyr med.</p>
      <p>Vil du også have bilen vasket udvendigt, så sig det. En udvendig håndvask fjerner snavs og vejsalt uden at ridse lakken. <a href="/guide/rengoering-af-bil/">Læs vores guide til rengøring af bil</a>.</p>"""),
        ],
        "faq": [
            ("Hvem laver indvendig rengøring af bil i Odense?", "{har:indvendig} laver indvendig rengøring af bil i Odense."),
            ("Hvem laver sæderens i Odense?", "{har:sæde} laver rens af sæder i Odense."),
            ("Kan en bilplejer komme ud til mig i Odense?", "{mobil}"),
            FAQ_GRATIS,
        ],
        "guides": ["rengoering-af-bil", "vask-bilen-om-vinteren", "klargoering-foer-salg"],
    },
    {
        "slug": "polering-af-bil",
        "omraade": "fyn",
        "by": "odense",
        "omraade_navn": "Odense",
        "praep": "i",
        "kort": "Polering af bil",
        "kraever": ["polering"],
        "kolonner": KOLONNER_LAK,
        "titel": "Polering af bil i Odense – bilpolering",
        "beskrivelse": "Find polering af bil i Odense. Se hvilke bilplejere i Odense der polerer bilen, fjerner fine ridser og mat lak og lægger coating på. Kontakt dem direkte. Gratis.",
        "h1": "Polering af bil i Odense",
        "intro": "Er lakken blevet mat, eller har bilen fine ridser og swirls? En bilpolering kan give den glansen tilbage. Her er bilplejerne i Odense, der polerer biler, og hvad de ellers tilbyder. Du kontakter dem direkte, og det er gratis.",
        "sektioner": [
            ("Bilpolering i Odense: hvad sker der?", """      <p>Ved en <strong>polering af bil</strong> sliber bilplejeren et meget tyndt lag af lakken med en maskine og poleringsmiddel. Så forsvinder fine ridser, swirls og mat lak, og farven bliver dyb og blank igen.</p>
      <p>Mange i Odense vælger at få lagt <strong>keramisk coating</strong> eller lakforsegling på bagefter, så glansen holder længere. <a href="/guide/polering-eller-coating/">Læs forskellen på polering og coating</a>.</p>"""),
            ("Det skal du fortælle, når du kontakter en bilplejer", """      <ul>
        <li>Hvilken bil det er, og hvilken farve den har.</li>
        <li>Om du vil have fjernet ridser, eller bare have glansen tilbage.</li>
        <li>Om du også vil have coating eller voks bagefter.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvem laver polering af bil i Odense?", "{har:polering} laver polering af bil i Odense."),
            ("Kan polering fjerne ridser i lakken?", "Fine ridser og swirls i det øverste lag kan som regel poleres væk. Dybe ridser, hvor du kan mærke dem med neglen, kræver ofte en lakering. Bilplejeren kan se på bilen og sige, hvad der kan lade sig gøre."),
            ("Kan en bilplejer komme ud til mig i Odense?", "{mobil}"),
            FAQ_GRATIS,
        ],
        "guides": ["polering-eller-coating", "hvad-er-polering-af-bil", "klargoering-foer-salg"],
    },
    {
        "slug": "keramisk-coating",
        "omraade": "fyn",
        "by": "odense",
        "omraade_navn": "Odense",
        "praep": "i",
        "kort": "Keramisk coating",
        "kraever": ["coating"],
        "kolonner": KOLONNER_LAK,
        "titel": "Keramisk coating i Odense – coating af bil",
        "beskrivelse": "Find keramisk coating i Odense. Se hvilke bilplejere i Odense der lægger coating på bilen, og hvad de ellers tilbyder. Kontakt dem direkte. Gratis.",
        "h1": "Keramisk coating i Odense",
        "intro": "Keramisk coating er et hårdt, blankt lag, der beskytter lakken og gør bilen meget lettere at holde ren. Her er bilplejerne i Odense, der lægger coating på bilen. Du kontakter dem direkte, og det er gratis.",
        "sektioner": [
            ("Coating af bil i Odense", """      <p><strong>Keramisk coating</strong> er en væske, som bilplejeren lægger på lakken, hvor den hærder op til et tyndt, hårdt lag. Vand og snavs har svært ved at sidde fast, så bilen bliver lettere at vaske og holder glansen længere end med voks.</p>
      <p>Før coatingen bliver lakken som regel renset og poleret, så ridser og mat lak ikke bliver låst fast under laget. <a href="/guide/hvad-er-keramisk-coating/">Læs mere om keramisk coating</a>.</p>"""),
            ("Det skal du fortælle, når du kontakter en bilplejer", """      <ul>
        <li>Hvilken bil det er, og om den er ny eller brugt.</li>
        <li>Om lakken har ridser eller er mat, så den skal poleres først.</li>
        <li>Om fælge og ruder også skal have coating.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvem laver keramisk coating i Odense?", "{har:coating} laver keramisk coating i Odense."),
            ("Skal bilen poleres før coating?", "Som regel ja. Coatingen låser lakken fast, som den er, så ridser og mat lak bør poleres væk først. Bilplejeren ser på lakken og siger, om det er nødvendigt."),
            ("Hvad er forskellen på coating og voks?", "Voks ligger oven på lakken og skal lægges på igen jævnligt. Keramisk coating hærder til et hårdere lag, der holder meget længere og beskytter bedre mod snavs og vejsalt."),
            FAQ_GRATIS,
        ],
        "guides": ["hvad-er-keramisk-coating", "polering-eller-coating", "hvad-er-lakforsegling"],
    },
    {
        "slug": "bilpleje",
        "omraade": "fyn",
        "omraade_navn": "Fyn",
        "praep": "på",
        "kort": "Bilpleje",
        "kraever": [],
        "kolonner": KOLONNER_ALT,
        "titel": "Bilpleje på Fyn – alle bilplejere samlet",
        "beskrivelse": "Find bilpleje på Fyn: rengøring af bil, polering og keramisk coating. Se alle bilplejere i Odense, Svendborg og på Midtfyn, og hvad hver af dem laver. Kontakt dem direkte. Gratis.",
        "h1": "Bilpleje på Fyn",
        "intro": "Her er alle bilplejere på Fyn på FindBilplejere.dk samlet ét sted, med hvad hver af dem laver. Du kontakter dem direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Hvad kan en bilplejer på Fyn hjælpe med?", """      <p>En bilplejer gør mere end en vaskehal. De fleste på Fyn laver <strong>indvendig og udvendig rengøring af bil</strong>, og flere af dem polerer også lakken og lægger <strong>keramisk coating</strong> på. Brug tabellen ovenfor til at se, hvem der laver hvad, eller gå direkte til en af siderne herunder.</p>"""),
        ],
        "faq": [
            ("Hvem laver rengøring af bil på Fyn?", "{har:indvendig} laver indvendig rengøring af bil på Fyn."),
            ("Hvem polerer biler på Fyn?", "{har:polering} laver polering af bil på Fyn."),
            ("Kan en bilplejer komme ud til mig på Fyn?", "{mobil}"),
            FAQ_GRATIS,
        ],
        "guides": ["rengoering-af-bil", "polering-eller-coating", "vask-bilen-om-vinteren"],
    },
]
