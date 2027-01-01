# -*- coding: utf-8 -*-
"""Bysider for byer uden for Fyn, hvor vi har mindst én live bilplejer.
Hver by har sin egen, lokale tekst og bruger de ord, folk selv søger på
("rengøring af bil", "indvendig rengøring", "bilvask", "polering af bil").
Byer uden bilplejer får IKKE egen side (doorway-reglen, se byer.py).
Ingen priser, datoer eller årstider i teksterne."""


def sider(YDELSER, FAQ_GRATIS):
    def faq_std(by):
        return [
            (f"Hvad koster rengøring af bil i {by}?", f"Det afhænger af bilens størrelse, stand og hvad du vil have lavet. En indvendig rengøring eller en bilvask er en mindre opgave end en polering eller en coating. Kontakt bilplejeren direkte og beskriv bilen, så får du den mest præcise pris."),
            (f"Kan jeg få indvendig rengøring af bil i {by}?", f"Ja. Bilplejerne her tilbyder indvendig rengøring af bilen, fx støvsugning, rens af sæder og tæpper og fjernelse af pletter og lugt. Se ydelserne på den enkelte bilplejers profil."),
        ]

    S = {}

    S["aalborg"] = {
        "navn": "Aalborg",
        "titel": "Bilpleje i Aalborg – rengøring af bil, bilvask og polering",
        "beskrivelse": "Find bilpleje og rengøring af bil i Aalborg, Nørresundby og Nordjylland: indvendig rengøring, bilvask, polering og coating. Kontakt dem direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Aalborg",
        "afstand_fra": ["Aalborg", "Nørresundby", "Svenstrup J", "Hals"],
        "intro": "Skal bilen gøres ren indvendigt eller udvendigt, poleres eller klargøres? Her finder du bilplejere i Aalborg og omegn, også hvis du bor i Nørresundby, Svenstrup eller Gistrup. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Rengøring af bil i Aalborg", """      <p>Mange i Aalborg søger på <strong>rengøring af bil</strong> eller <strong>bilvask</strong>, og det er præcis, hvad en bilplejer laver. Du kan få bilen gjort ren indvendigt med støvsugning, sæderens og fjernelse af pletter, og udvendigt med en skånsom vask i hånden, der ikke ridser lakken som børsterne i en vaskehal.</p>
      <p>Flere bilplejere i Nordjylland er mobile og kommer ud til dig, hjemme eller på arbejdspladsen. Det er praktisk, hvis du bor i midtbyen uden egen garage. Se efter "Kommer ud til dig" i listen.</p>"""),
            ("Limfjorden, motorvej og blæst", """      <p>I Aalborg kører mange dagligt over Limfjordsbroen eller gennem tunnelen og videre ad motorvejen. Det giver stenslag og fine ridser i fronten, og vind fra fjorden og Vesterhavet fører salt og sand med sig. En polering af bilen fjerner de fine ridser, og en coating eller voks gør det sværere for snavset at sætte sig fast. <a href="/guide/polering-eller-coating/">Læs forskellen på polering og coating</a>.</p>"""),
            ("Hvad kan en bilplejer i Aalborg hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Aalborg") + [
            ("Er der en bilplejer, der kommer ud til mig i Aalborg?", "Ja, der er mobile bilplejere i Aalborg og Nordjylland, som kommer hjem til dig eller på arbejdspladsen. De er markeret med \"Kommer ud til dig\" i listen."),
            FAQ_GRATIS,
        ],
    }

    S["aabenraa"] = {
        "navn": "Aabenraa",
        "titel": "Bilpleje i Aabenraa – rengøring af bil, polering og coating",
        "beskrivelse": "Find bilpleje i Aabenraa og Sønderjylland: rengøring af bil indvendig og udvendig, bilvask, polering og coating. Kontakt lokale bilplejere direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Aabenraa",
        "afstand_fra": ["Aabenraa", "Rødekro", "Padborg", "Tinglev"],
        "intro": "Find en bilplejer til rengøring af bil, bilvask og polering i Aabenraa og omegn, fx Rødekro, Padborg og Tinglev. Se hvad de tilbyder, og kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Rengøring af bil i Aabenraa", """      <p>Aabenraa ligger ved fjorden med motorvejen mod grænsen og Kolding lige i nærheden. Mange kører langt hver dag, og det kan ses på bilen: insekter og tjære på fronten, vejsnavs på siderne og sand og krummer indeni. En grundig indvendig rengøring og en bilvask i hånden får bilen til at føles som ny igen.</p>
      <p>Skal bilen sælges, er klargøring af bilen en af de billigste måder at gøre den mere attraktiv på. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste før salg</a>.</p>"""),
            ("Hvad kan en bilplejer i Aabenraa hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Aabenraa") + [
            ("Er der flere bilplejere i Sønderjylland?", "Ja. Listen viser bilplejerne nærmest Aabenraa, sorteret efter afstand, også i Haderslev og resten af Sønderjylland."),
            FAQ_GRATIS,
        ],
    }

    S["haderslev"] = {
        "navn": "Haderslev",
        "titel": "Bilpleje i Haderslev – rengøring af bil og keramisk coating",
        "titel_kort": "Bilpleje Haderslev – rengøring og coating",
        "beskrivelse": "Find bilpleje i Haderslev, Vojens og Christiansfeld: rengøring af bil indvendig og udvendig, bilvask, polering og keramisk coating. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Haderslev",
        "afstand_fra": ["Haderslev", "Vojens", "Christiansfeld", "Gram"],
        "intro": "Skal bilen gøres ren, poleres eller beskyttes? Her finder du bilplejere i Haderslev og omegn, også hvis du bor i Vojens, Christiansfeld eller Gram. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Polering af bil og keramisk coating i Haderslev", """      <p>I Haderslev og omegn kører mange på både motorvej og landeveje mellem marker og skov. Det giver fine ridser, mat lak og snavs, der sætter sig hårdt fast. En <strong>polering af bilen</strong> giver lakken glansen tilbage, og en <strong>keramisk coating</strong> bagefter lægger et hårdt, glat lag på lakken. Så preller snavs og vand af, og bilen bliver meget lettere at holde ren. <a href="/guide/hvad-er-keramisk-coating/">Se hvad keramisk coating er</a>.</p>
      <p>Skal bilen bare være ren, så sig det, når du kontakter bilplejeren. En indvendig rengøring og en udvendig vask er en mindre opgave end en fuld behandling.</p>"""),
            ("Hvad kan en bilplejer i Haderslev hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Haderslev") + [
            ("Hvem laver keramisk coating i Haderslev?", "Se listen over bilplejere i Haderslev og omegn ovenfor. Står der coating under ydelserne, kan bilplejeren lægge keramisk coating på bilen. Kontakt dem direkte og spørg, hvilken coating de bruger."),
            ("Hvem laver polering af bil i Haderslev?", "Polering af bil i Haderslev får du hos de bilplejere på listen ovenfor, der har polering under ydelserne. En polering fjerner fine ridser og mat lak, så bilen bliver blank igen. Kontakt bilplejeren direkte og fortæl, hvad lakken trænger til."),
            ("Kan jeg få poleret alufælge i Haderslev?", "Spørg bilplejeren. Mange bilplejere kan rense og polere alufælge, så de bliver blanke igen. Fælge med dybe skader eller buler skal typisk til en fælgreparatør."),
            ("Kan jeg få min bil klargjort i Haderslev?", "Ja. En klargøring af bil er en grundig rengøring indvendigt og udvendigt, ofte før bilen skal sælges eller afleveres. Bilplejerne i Haderslev, der laver både indvendig og udvendig rengøring, kan klargøre bilen."),
            ("Hvor længe holder en coating?", "Typisk fra et til flere år, afhængigt af produktet, og hvordan bilen bliver vasket bagefter. Spørg bilplejeren, hvor længe deres coating holder."),
            FAQ_GRATIS,
        ],
    }

    S["kolding"] = {
        "navn": "Kolding",
        "titel": "Bilpleje i Kolding – rengøring af bil, polering og stenslag",
        "beskrivelse": "Find bilpleje i Kolding og Vonsild: rengøring af bil indvendig og udvendig, bilvask, polering og coating. Kontakt lokale bilplejere direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Kolding",
        "afstand_fra": ["Kolding", "Vamdrup", "Lunderskov", "Christiansfeld"],
        "intro": "Find en bilplejer til rengøring af bil, bilvask og polering i Kolding og omegn, fx Vonsild, Vamdrup og Lunderskov. Se hvad de tilbyder, og kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Rengøring af bil i Kolding", """      <p>Kolding ligger midt i Trekantområdet, hvor motorvejene mødes, og mange pendler mod Vejle, Fredericia og Fyn. Mange kilometer betyder snavs, insekter og stenslag udenpå og sand og krummer indeni. En bilplejer klarer både indvendig rengøring af bilen og en skånsom bilvask i hånden.</p>"""),
            ("Stenslag og fine ridser", """      <p>Kører du meget på motorvejen, får fronten stenslag og fine ridser. Små stenslag kan ofte gøres mindre synlige, og fine ridser omkring dem kan poleres væk. Dybe stenslag, der går gennem lakken, skal typisk pletlakeres. Vil du undgå nye, kan en lakbeskyttelsesfilm på fronten være en løsning. <a href="/guide/hvad-er-ppf/">Se hvad PPF er</a>.</p>"""),
            ("Hvad kan en bilplejer i Kolding hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Kolding") + [
            ("Kan en bilplejer fjerne stenslag?", "Små stenslag kan ofte gøres mindre synlige, og fine ridser omkring dem kan poleres væk. Dybe stenslag skal typisk pletlakeres. Spørg bilplejeren, hvad der kan lade sig gøre på din bil."),
            FAQ_GRATIS,
        ],
    }

    S["allerod"] = {
        "navn": "Allerød",
        "titel": "Bilpleje i Allerød og Lillerød – rengøring af bil, polering og coating",
        "titel_kort": "Bilpleje Allerød og Lillerød – rengøring",
        "beskrivelse": "Find bilpleje i Allerød, Lillerød og Hillerød: rengøring af bil indvendig og udvendig, polering og keramisk coating. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Allerød og Lillerød",
        "afstand_fra": ["Allerød", "Lynge", "Hillerød", "Farum"],
        "intro": "Skal bilen gøres ren, poleres eller coates? Her finder du bilplejere i Allerød og omegn, også hvis du bor i Lillerød, Blovstrød, Lynge eller Hillerød. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Bilpleje i Allerød og Nordsjælland", """      <p>Allerød ligger mellem skov og villaveje, og mange biler holder under træerne. Det giver harpiks, blade og fuglesnavs på lakken, og mange kilometer på Hillerødmotorvejen giver stenslag og insekter på fronten. En bilplejer kan fjerne det skånsomt, polere fine ridser væk og beskytte lakken med keramisk coating eller voks.</p>
      <p>Har du brug for <strong>rengøring af bilen indvendigt</strong>, fx efter børn, hund eller en lang tur i bilen, så kan bilplejeren også klare sæder, tæpper og lugt.</p>"""),
            ("Hvad kan en bilplejer i Allerød hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Allerød") + [
            ("Kan man få keramisk coating i Allerød?", "Ja. Der er bilplejere i Allerød og Nordsjælland, som tilbyder polering og keramisk coating. Se ydelserne på den enkelte bilplejers profil."),
            FAQ_GRATIS,
        ],
    }

    S["farum"] = {
        "navn": "Farum",
        "titel": "Bilpleje i Farum – rengøring af bil, mobil bilvask og indvendig rens",
        "titel_kort": "Bilpleje Farum og Værløse – rengøring",
        "beskrivelse": "Find bilpleje i Farum, Værløse og Stenløse: rengøring af bil indvendig og udvendig, mobil bilpleje der kommer ud til dig. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Farum",
        "afstand_fra": ["Farum", "Værløse", "Stenløse", "Ballerup"],
        "intro": "Find en bilplejer til rengøring af bil, indvendig rengøring og bilvask i Farum og omegn, fx Værløse, Stenløse og Ballerup. Flere kommer ud til dig. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Rengøring af bil, hvor du bor", """      <p>I Farum og Værløse holder mange bilen i indkørslen eller på p-pladsen ved boligen. En mobil bilplejer kan komme ud og gøre bilen ren der, så du ikke selv skal køre nogen steder. Det gælder både <strong>indvendig rengøring af bilen</strong> med støvsugning, damprens og sæderens og en udvendig vask i hånden.</p>
      <p>Spørg bilplejeren, om de har brug for strøm og vand, eller om de selv har det med.</p>"""),
            ("Hvad kan en bilplejer i Farum hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Farum") + [
            ("Kan en bilplejer komme ud til mig i Farum?", "Ja. Der er mobile bilplejere i Farum og Nordsjælland, som kommer hjem til dig. De er markeret med \"Kommer ud til dig\" i listen."),
            FAQ_GRATIS,
        ],
    }

    S["helsingor"] = {
        "navn": "Helsingør",
        "titel": "Bilpleje i Helsingør – rengøring af bil, bilvask og polering",
        "beskrivelse": "Find bilpleje i Helsingør, Espergærde og Humlebæk: rengøring af bil indvendig og udvendig, bilvask, polering og coating. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Helsingør",
        "afstand_fra": ["Helsingør", "Espergærde", "Humlebæk", "Hornbæk"],
        "intro": "Skal bilen gøres ren, vaskes eller poleres? Her finder du bilplejere i Helsingør og omegn, også hvis du bor i Espergærde, Snekkersten, Humlebæk, Hornbæk, Kokkedal eller Rungsted. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Bilvask og rengøring af bil ved Øresund", """      <p>Helsingør ligger helt ud til Øresund, og mange bor tæt på vandet. Den salte luft fra havet sætter sig på lak, fælge og blanke metaldele. En regelmæssig <strong>bilvask</strong> i hånden fjerner saltet, før det gør skade, og en coating eller voks gør det sværere for det at sætte sig fast.</p>
      <p>Flere bilplejere i Nordsjælland er mobile og kommer ud til dig, så du kan få bilen gjort ren både indvendigt og udvendigt uden at køre nogen steder.</p>"""),
            ("Hvad kan en bilplejer i Helsingør hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Helsingør") + [
            ("Skader den salte luft i Helsingør min bil?", "Saltet i luften tæt ved vandet kan sætte sig på lak og metal, ligesom vejsalt. En regelmæssig vask og en beskyttelse som voks eller coating gør det sværere for saltet at sætte sig fast."),
            FAQ_GRATIS,
        ],
    }

    S["brondby"] = {
        "navn": "Brøndby",
        "titel": "Bilpleje i Brøndby – rengøring af bil, Glostrup, Albertslund og Ishøj",
        "beskrivelse": "Find bilpleje i Brøndby, Glostrup, Albertslund, Ishøj og Hvidovre: rengøring af bil indvendig og udvendig, bilvask og polering. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Brøndby og omegn",
        "afstand_fra": ["Brøndby", "Glostrup", "Albertslund", "Ishøj", "Hvidovre"],
        "intro": "Find en bilplejer til rengøring af bil, indvendig rengøring og bilvask i Brøndby og på Vestegnen, fx Glostrup, Albertslund, Ishøj og Hvidovre. Flere kommer ud til dig. Kontakt bilplejeren direkte, gratis.",
        "sektioner": [
            ("Rengøring af bil på Vestegnen", """      <p>På Vestegnen kører mange dagligt på Motorring 3, Køge Bugt-motorvejen og Holbækmotorvejen. Det giver vejsnavs, insekter og tjære på bilen og mange timer i kabinen. En bilplejer kan gøre bilen ren både indvendigt og udvendigt, og flere er mobile og kommer ud til dig, hjemme eller på arbejdspladsen.</p>
      <p>Bor du i lejlighed uden mulighed for at vaske bilen selv, er en mobil bilplejer en nem løsning. Se efter "Kommer ud til dig" i listen.</p>"""),
            ("Hvad kan en bilplejer i Brøndby hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Brøndby") + [
            ("Er der bilpleje i Glostrup, Albertslund og Ishøj?", "Ja. Listen viser bilplejerne nærmest Brøndby, sorteret efter afstand, og flere af dem kører ud i hele Storkøbenhavn."),
            FAQ_GRATIS,
        ],
    }

    S["kobenhavn"] = {
        "navn": "København",
        "titel": "Bilpleje i København – rengøring af bil, mobil bilvask og polering",
        "titel_kort": "Bilpleje i København, Søborg og Lyngby",
        "beskrivelse": "Find bilpleje i København, Søborg, Lyngby, Valby og Gentofte: rengøring af bil indvendig og udvendig, mobil bilvask og polering. Kontakt dem direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i København og Søborg",
        "afstand_fra": ["København", "Valby", "Søborg", "Hellerup"],
        "intro": "Skal bilen gøres ren, men har du ikke selv et sted at vaske den? Her finder du bilplejere i København og omegn, også i Søborg, Lyngby, Valby, Hellerup og Gentofte. Flere kommer ud til dig. Kontakt bilplejeren direkte, gratis.",
        "sektioner": [
            ("Mobil bilvask og rengøring af bil i København", """      <p>I København holder de fleste biler på gaden eller i en p-kælder, og der er sjældent mulighed for selv at vaske bilen. Derfor er <strong>mobil bilpleje</strong> populær: bilplejeren kommer ud, hvor bilen holder, og gør den ren indvendigt og udvendigt. Nogle bruger en vandfri metode, der kan bruges på gaden.</p>
      <p>Biler i byen får mere støv, sod og fuglesnavs end biler i en carport. En coating eller voks gør det lettere at holde lakken ren mellem vaskene.</p>"""),
            ("Hvad kan en bilplejer i København hjælpe med?", YDELSER),
        ],
        "faq": faq_std("København") + [
            ("Kan en bilplejer vaske bilen på gaden i København?", "Ja, nogle mobile bilplejere kommer ud til bilen, hvor den holder, og nogle bruger en vandfri metode. Spørg bilplejeren, hvad de kan på din adresse."),
            FAQ_GRATIS,
        ],
    }

    S["koge"] = {
        "navn": "Køge",
        "titel": "Bilpleje i Køge – rengøring af bil, polering og coating",
        "titel_kort": "Bilpleje Køge og Solrød – rengøring af bil",
        "beskrivelse": "Find bilpleje i Køge, Solrød og Lille Skensved: rengøring af bil indvendig og udvendig, polering og coating. Kontakt lokale bilplejere direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Køge og Solrød",
        "afstand_fra": ["Køge", "Solrød Strand", "Lille Skensved", "Borup"],
        "intro": "Find en bilplejer til rengøring af bil, polering og coating i Køge og omegn, fx Solrød, Lille Skensved og Borup. Se hvad de tilbyder, og kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Rengøring og polering af bil i Køge", """      <p>Køge ligger ved Køge Bugt med motorvejen mod København og Sydsjælland lige ved siden af. Mange pendler, og det giver insekter, tjære og stenslag på fronten og fine ridser i lakken. En bilplejer kan gøre bilen ren indvendigt og udvendigt, polere fine ridser væk og lægge en coating på, så bilen holder sig pæn længere.</p>
      <p>Bor du tæt ved stranden i Solrød eller Køge, sætter salt og sand sig på bilen. En vask i hånden fjerner det skånsomt.</p>"""),
            ("Hvad kan en bilplejer i Køge hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Køge") + [
            ("Er der bilpleje i Solrød?", "Ja. Listen viser bilplejerne nærmest Køge, sorteret efter afstand. Fra Solrød er der kort vej til bilplejerne i Køge."),
            FAQ_GRATIS,
        ],
    }

    S["haslev"] = {
        "navn": "Haslev",
        "titel": "Bilpleje i Haslev – coating, polering og rengøring af bil",
        "beskrivelse": "Find bilpleje i Haslev, Faxe og Ringsted: keramisk coating, polering af bil og rengøring af bil indvendig og udvendig. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Haslev",
        "afstand_fra": ["Haslev", "Faxe", "Ringsted", "Køge"],
        "intro": "Skal bilen coates, poleres eller gøres ren? Her finder du bilplejere i Haslev og omegn, også hvis du bor i Faxe, Ringsted eller Dalby. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Coating og polering af bil i Haslev", """      <p>Omkring Haslev kører mange på landeveje og motorvej mod Køge og København. Det giver snavs og fine ridser i lakken. En <strong>polering af bilen</strong> fjerner de fine ridser og giver lakken glansen tilbage, og en <strong>keramisk coating</strong> bagefter beskytter lakken og gør den lettere at holde ren. <a href="/guide/hvad-er-keramisk-coating/">Se hvad keramisk coating er</a>.</p>"""),
            ("Hvad kan en bilplejer i Haslev hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Haslev") + [
            ("Hvad er forskellen på polering og coating?", "En polering fjerner fine ridser og mat lak, så lakken skinner igen. En coating er et beskyttende lag oven på lakken, der gør bilen lettere at holde ren."),
            FAQ_GRATIS,
        ],
    }

    S["holbek"] = {
        "navn": "Holbæk",
        "titel": "Bilpleje i Holbæk – rengøring af bil indvendig, coating og ozon",
        "titel_kort": "Bilpleje Holbæk – coating og ozonbehandling",
        "beskrivelse": "Find bilpleje i Holbæk og Odsherred: indvendig rengøring af bil, bilvask, polering, keramisk coating og ozonbehandling. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Holbæk",
        "afstand_fra": ["Holbæk", "Tølløse", "Jyderup", "Asnæs"],
        "intro": "Skal bilen gøres ren indvendigt, poleres eller coates? Her finder du bilplejere i Holbæk og omegn, også hvis du bor i Tølløse, Jyderup eller Odsherred. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Indvendig rengøring af bil i Holbæk og Odsherred", """      <p>Mange i Holbæk og Odsherred søger på <strong>rengøring af bil indvendigt</strong>. En bilplejer støvsuger grundigt, renser sæder og tæpper og fjerner pletter. Lugter bilen af røg, hund eller fugt, kan en <strong>ozonbehandling</strong> fjerne lugten helt. <a href="/guide/hvad-er-ozonbehandling/">Se hvad ozonbehandling er</a>.</p>
      <p>Bor du i sommerhusområderne i Odsherred, kommer der sand og jord ind i bilen. Flere bilplejere kører ud, så du ikke selv skal aflevere bilen.</p>"""),
            ("Hvad kan en bilplejer i Holbæk hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Holbæk") + [
            ("Hvem laver keramisk coating i Holbæk?", "Keramisk coating i Holbæk får du hos de bilplejere på listen ovenfor, der har coating under ydelserne. De fleste polerer lakken først, så ridser ikke bliver låst fast under coatingen. Se ydelserne på den enkelte bilplejers profil."),
            ("Hvem laver ozonbehandling i Holbæk?", "Ozonbehandling i Holbæk fjerner lugt fra røg, dyr og mad i bilen, og du får den hos bilplejerne på listen ovenfor med ozonbehandling under ydelserne. Den laves ofte sammen med en indvendig rengøring af bilen."),
            FAQ_GRATIS,
        ],
    }

    S["odder"] = {
        "navn": "Odder",
        "titel": "Bilpleje i Odder – rengøring af bil, polering og folie",
        "beskrivelse": "Find bilpleje i Odder, Malling og Saksild: rengøring af bil indvendig og udvendig, polering, coating og folie. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Odder",
        "afstand_fra": ["Odder", "Malling", "Hundslund"],
        "intro": "Find en bilplejer til rengøring af bil, polering og folie i Odder og omegn, fx Malling, Saksild og Hundslund. Se hvad de tilbyder, og kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Rengøring og polering af bil i Odder", """      <p>Odder ligger syd for Aarhus med kyst mod Kattegat og landbrug rundt om byen. Mange pendler mod Aarhus, og bilen får både motorvejskilometer, markveje og salt luft fra kysten. En bilplejer kan gøre bilen ren indvendigt og udvendigt, polere fine ridser væk og beskytte lakken med coating eller voks.</p>
      <p>Vil du give bilen en ny farve eller beskytte lakken mod stenslag, kan en bilplejer med folie også hjælpe. <a href="/guide/hvad-er-foliering-af-bil/">Se hvad foliering er</a>.</p>"""),
            ("Hvad kan en bilplejer i Odder hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Odder") + [
            ("Er der bilplejere mellem Odder og Aarhus?", "Ja. Listen viser bilplejerne nærmest Odder, sorteret efter afstand, også i Aarhus, Højbjerg og Hasselager."),
            FAQ_GRATIS,
        ],
    }

    S["hovedgard"] = {
        "navn": "Hovedgård",
        "titel": "Bilpleje i Hovedgård – rengøring af bil nær Horsens og Skanderborg",
        "beskrivelse": "Find bilpleje i Hovedgård nær Horsens og Skanderborg: rengøring af bil indvendig og udvendig, polering og coating. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Hovedgård",
        "afstand_fra": ["Hovedgård", "Horsens", "Skanderborg", "Brædstrup"],
        "intro": "Skal bilen gøres ren, poleres eller coates? Her finder du bilplejere i Hovedgård og omegn, også hvis du bor i Horsens, Skanderborg eller Brædstrup. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Mellem Horsens og Skanderborg", """      <p>Hovedgård ligger mellem Horsens og Skanderborg tæt på E45, og mange herfra kører dagligt mod Aarhus eller Horsens. Det giver insekter, tjære og fine ridser på bilen. En bilplejer kan gøre bilen ren indvendigt og udvendigt, polere lakken og lægge en coating på, så den holder sig pæn længere.</p>
      <p>Flere bilplejere i området er mobile og kommer ud til dig. Se efter "Kommer ud til dig" i listen.</p>"""),
            ("Hvad kan en bilplejer i Hovedgård hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Hovedgård") + [
            ("Er der bilpleje tæt på Horsens?", "Ja. Listen viser bilplejerne nærmest Hovedgård, sorteret efter afstand. Fra Horsens er der kort vej."),
            FAQ_GRATIS,
        ],
    }

    S["djursland"] = {
        "navn": "Djursland",
        "praep": "på",
        "origin": "trustrup",
        "titel": "Bilpleje på Djursland – rengøring af bil i Grenaa, Ebeltoft og Rønde",
        "beskrivelse": "Find bilpleje på Djursland: rengøring af bil indvendig og udvendig, mobil bilpleje og klargøring af bil i Grenaa, Ebeltoft, Rønde og Trustrup. Gratis.",
        "h1": "Bilpleje og rengøring af bil på Djursland",
        "afstand_fra": ["Grenaa", "Ebeltoft", "Rønde", "Kolind"],
        "intro": "Skal bilen gøres ren eller klargøres, og bor du i Grenaa, Ebeltoft, Rønde, Kolind eller Trustrup? Her finder du de nærmeste bilplejere. Flere kommer ud til dig. Kontakt bilplejeren direkte, gratis.",
        "sektioner": [
            ("Mobil bilpleje på hele Djursland", """      <p>På Djursland er der langt mellem byerne, og derfor er det praktisk, at en bilplejer kommer ud til dig. En mobil bilplejer kan klare <strong>indvendig rengøring af bilen</strong>, sæderens og en udvendig vask, hjemme i indkørslen eller ved sommerhuset.</p>
      <p>Skal bilen sælges eller afleveres, kan en <strong>klargøring af bilen</strong> gøre en stor forskel. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste før salg</a>.</p>"""),
            ("Hvad kan en bilplejer på Djursland hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Djursland") + [
            ("Kommer en bilplejer ud til mig på Djursland?", "Ja. Der er mobile bilplejere, som kører ud på hele Djursland. De er markeret med \"Kommer ud til dig\" i listen."),
            FAQ_GRATIS,
        ],
    }

    S["vinderup"] = {
        "navn": "Vinderup",
        "titel_kort": "Bilpleje og autoklargøring i Vinderup",
        "titel": "Bilpleje i Vinderup – autoklargøring og rengøring af bil ved Struer og Holstebro",
        "beskrivelse": "Find bilpleje og autoklargøring i Vinderup, Struer, Holstebro og Skive: rengøring af bil, polering og coating. Kontakt bilplejeren direkte. Gratis.",
        "h1": "Bilpleje og autoklargøring i Vinderup",
        "afstand_fra": ["Vinderup", "Struer", "Holstebro", "Skive"],
        "intro": "Skal bilen klargøres, gøres ren eller poleres? Her finder du bilplejere i Vinderup og omegn, også hvis du bor i Struer, Holstebro eller Skive. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Autoklargøring og rengøring af bil i Vinderup", """      <p>Mange i Vestjylland søger på <strong>autoklargøring</strong> eller <strong>klargøring af bil</strong>. Det betyder, at bilen bliver gjort grundigt ren indvendigt og udvendigt, ofte med polering, så den står skarpt, fx før et salg. En bilplejer kan også lave en almindelig rengøring af bilen eller lægge coating på lakken.</p>
      <p>Omkring Vinderup, Struer og Holstebro kører mange på landeveje med grus og jord, og blæst fra Limfjorden og Vesterhavet. En vask i hånden og en beskyttelse af lakken hjælper bilen med at holde sig pæn.</p>"""),
            ("Hvad kan en bilplejer i Vinderup hjælpe med?", YDELSER),
        ],
        "faq": faq_std("Vinderup") + [
            ("Hvad er autoklargøring?", "Autoklargøring er en grundig rengøring af bilen indvendigt og udvendigt, ofte med polering, så bilen står så pænt som muligt, fx før et salg eller en aflevering."),
            FAQ_GRATIS,
        ],
    }

    return S
