# -*- coding: utf-8 -*-
"""Tekster til de faste bysider på Fyn. Hver by har sin egen, lokale tekst,
så siderne ikke ligner hinanden (det straffer Google)."""

# Byer uden for Fyn, hvor vi allerede har en bilplejer og ligger tæt på side 1 i Google.
ANDRE_BYER_ORDEN = ["birkerod", "aabybro"]

# Fyn er delt i bysider (hvor der er bilplejere) og områdesider (hvor der endnu
# er få eller ingen). Google kalder næsten ens sider for hver lille by uden eget
# indhold for "doorway pages" (Search Central, Spam policies, "Doorway abuse"),
# så byer uden bilplejere er lagt sammen i områdesider med 301-omdirigering.
# Når en by får 2-3 bilplejere, kan den få sin egen side igen.
FYN_BYER_ORDEN = ["odense", "svendborg", "ringe", "vestfyn", "nordfyn", "ostfyn"]

# Gamle bysider -> ny side (skrives til _redirects af byg_sider.py)
# Profiler i en by uden egen byside flyttes ind under nærmeste byside, så
# brødkrummen passer med adressen (Martins gennemgang, T9). byg_sider.py skriver
# 301-omdirigeringer for hele den gamle mappe.
PROFIL_FLYT = {
    "bellinge": "odense",
    "arslev": "ringe",
    "hesselager": "svendborg",
    "hasselager": "aarhus",
    "trustrup": "djursland",
}

OMDIRIGERINGER = {
    "faaborg": "svendborg",
    "middelfart": "vestfyn",
    "assens": "vestfyn",
    "bogense": "nordfyn",
    "nyborg": "ostfyn",
    "kerteminde": "ostfyn",
}

YDELSER = """      <p>En bilplejer klarer rengøring af bilen både indvendigt og udvendigt, og gør mere end en vaskehal. Typisk kan du få:</p>
      <ul>
        <li><strong>Bilvask i hånden</strong>, der fjerner snavs og vejsalt uden at ridse lakken.</li>
        <li><strong>Indvendig rengøring af bilen</strong>: støvsugning, rens af sæder, tæpper og plast, også mod lugt og pletter.</li>
        <li><strong>Polering af bilen</strong>, der fjerner fine ridser og mat lak. <a href="/guide/polering-eller-coating/">Læs forskellen på polering og coating</a>.</li>
        <li><strong>Coating og voks</strong>, der beskytter lakken og gør bilen lettere at holde ren.</li>
        <li><strong>Klargøring af bil</strong> før salg eller syn, så bilen ser bedst muligt ud. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste</a>.</li>
      </ul>"""

FAQ_GRATIS = ("Koster det noget at bruge FindBilplejere.dk?",
              "Nej. Det er gratis at søge, og du kontakter bilplejeren direkte på telefon, mail eller hjemmeside. Der er ingen mellemled.")

BYER = {
    "odense": {
        "navn": "Odense",
        "titel": "Bilpleje i Odense – rengøring af bil indvendig og udvendig, polering",
        "beskrivelse": "Find bilpleje og rengøring af bil i Odense og på Fyn: indvendig rengøring, bilvask, polering og klargøring af bil. Se lokale bilplejere og kontakt dem direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Odense",
        "intro": "Skal bilen gøres ren indvendigt eller udvendigt, poleres eller klargøres? Her finder du bilplejere i Odense og omegn, fra Bolbro og Tarup til Hjallese og Odense SØ. Se hvad de tilbyder, og kontakt dem direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Hvad kan en bilplejer i Odense hjælpe med?", YDELSER + """
      <p>Bor du i Odense, er vinteren hård ved bilen. Vejsalt sætter sig på lak, fælge og undervogn, så det kan betale sig at få bilen vasket grundigt og beskyttet, før det for alvor bliver koldt. <a href="/guide/vask-bilen-om-vinteren/">Læs vores guide til vinter-vask</a>.</p>"""),
            ("Rengøring af bil i Odense, indvendig og udvendig", """      <p>Mange søger ikke på "bilpleje", men på <strong>rengøring af bil</strong>. Det er det samme: bilplejerne i Odense klarer både <strong>indvendig rengøring af bil</strong> (støvsugning, sæderens, pletter og lugt) og udvendig rengøring med skånsom håndvask, fælgrens og tørring.</p>
      <p>Skal bilen bare være ren indeni, så sig det, når du kontakter bilplejeren. En indvendig rengøring er en mindre opgave end en fuld behandling med polering. Har bilen pletter, dyrehår eller lugt, så nævn det også, så bilplejeren kan tage det rigtige udstyr med. <a href="/guide/rengoering-af-bil/">Læs vores guide til rengøring af bil</a>.</p>"""),
            ("Polering af bil og coating i Odense", """      <p>Polering og keramisk coating er nogle af de mest efterspurgte ydelser hos bilplejerne i Odense. De to ting hører ofte sammen: først poleres lakken, så fine ridser, swirls og mat lak forsvinder, og bagefter lægges coatingen på som et hårdt, blankt lag, der låser resultatet fast.</p>
      <p>En <strong>polering</strong> giver lakken dybde og glans igen og er et godt valg, hvis bilen er et par år gammel og har fået vaskehals-ridser. En <strong>keramisk coating</strong> beskytter lakken mod vejsalt, fugleklatter og sol i lang tid, og vand og snavs preller af, så bilen er meget lettere at holde ren. Et lettere alternativ er <strong>lakforsegling eller voks</strong>, der beskytter i nogle måneder.</p>
      <p>Spørg bilplejeren, hvor mange trin lakken skal poleres i, hvor længe coatingen holder, og om der følger en garanti med. Så kan du sammenligne tilbuddene på lige fod. <a href="/guide/polering-eller-coating/">Læs mere om polering eller coating</a>.</p>"""),
            ("Billig bilpleje i Odense: sådan får du mest for pengene", """      <p>Bilpleje behøver ikke at være dyrt. Prisen afhænger mest af, hvor meget arbejde bilen kræver, så du kan selv gøre en del for at holde den nede:</p>
      <ul>
        <li><strong>Vælg det, bilen har brug for.</strong> En grundig håndvask og indvendig rens er ofte nok. Polering og coating kan vente, til lakken trænger.</li>
        <li><strong>Tøm bilen først.</strong> Fjern affald, barnestole og ting fra bagagerummet, så bilplejeren kan gå direkte i gang.</li>
        <li><strong>Spørg efter en pakke.</strong> Mange bilplejere i Odense har faste pakker med ud- og indvendig rens, der er billigere end at bestille tingene hver for sig.</li>
        <li><strong>Kom før det bliver slemt.</strong> Vejsalt og pletter er lettere og billigere at fjerne, hvis de ikke har siddet hele vinteren.</li>
        <li><strong>Få en pris fra flere.</strong> Kontakt to eller tre bilplejere og beskriv bilen ens, så du kan sammenligne.</li>
      </ul>
      <p>Billigst er ikke altid bedst. En vaskehal er billig, men børsterne kan give de fine ridser, som du senere skal betale for at få poleret væk.</p>"""),
            ("Bilpleje i hele Odense og på Fyn", """      <p>Odense er Danmarks tredjestørste by, og bilplejerne ligger spredt over hele byen. Nogle har værksted i industriområderne i Odense NV, Odense SØ og Odense S, andre er mobile og kommer ud til dig. Vi viser altid de bilplejere, der ligger tættest på, så du ikke skal krydse hele byen for en vask.</p>
      <p>Vi dækker hele kommunen, også postnumrene 5000 Odense C, 5200 Odense V, 5210 Odense NV, 5220 Odense SØ, 5230 Odense M, 5240 Odense NØ, 5250 Odense SV, 5260 Odense S og 5270 Odense N, og forstæder som Dalum, Bellinge, Fraugde, Højby og Vollsmose.</p>
      <p>Kører du ind til Odense fra resten af Fyn, kan en bilplejer i byen også være et godt valg til rengøring, bilvask eller polering af bilen. Mange har travlt i weekenden, så ring gerne et par dage i forvejen.</p>"""),
            ("Bilpleje før salg eller aflevering af leasingbil", """      <p>Mange bilejere i Odense bruger en bilplejer, lige før bilen skal sælges eller afleveres. En ren bil uden lugt og med skinnende lak ser bedre ud på billederne og ved fremvisningen. Og ved aflevering af en leasingbil kan en polering af små ridser og en grundig indvendig rens spare dig for en ærgerlig regning.</p>
      <p>Se vores guides: <a href="/guide/klargoering-foer-salg/">Klargør bilen før salg</a> og <a href="/guide/aflevering-af-leasingbil/">Aflever leasingbilen uden ekstra regning</a>.</p>"""),
            ("Sådan vælger du den rigtige bilplejer", """      <ul>
        <li>Se hvilke ydelser bilplejeren tilbyder, og om de dækker dit område.</li>
        <li>Kig efter anmeldelser og billeder af tidligere arbejde.</li>
        <li>Beskriv din bil og hvad du ønsker, så du kan få en præcis pris.</li>
        <li>Spørg hvor lang tid det tager, og om du kan vente eller skal aflevere bilen.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvad koster bilpleje i Odense?", "Prisen afhænger af bilens størrelse, stand og hvad du vil have lavet. En udvendig håndvask koster typisk langt mindre end en polering eller en keramisk coating. Kontakt et par bilplejere direkte og beskriv din bil, så får du den mest præcise pris."),
            ("Hvad er forskellen på en vask, en polering og en coating?", "En vask fjerner snavs. En polering fjerner fine ridser og mat lak, så lakken skinner igen. En coating er et beskyttende lag oven på lakken, der gør bilen lettere at holde ren og beskytter mod vejsalt og vejr i måneder eller år."),
            ("Hvor holder keramisk coating i Odense?", "En keramisk coating holder typisk fra et til flere år, afhængigt af produktet, og hvordan bilen bliver vasket bagefter. Spørg bilplejeren, hvor længe deres coating holder, og hvordan du bedst vedligeholder den. Mange anbefaler en blid håndvask uden vaskehal."),
            ("Kan jeg få indvendig rengøring af bil i Odense og på Fyn?", "Ja. Bilplejerne i Odense og på Fyn tilbyder indvendig rengøring af bil, fx støvsugning, rens af sæder og tæpper og fjernelse af lugt. Se ydelserne på den enkelte bilplejers profil, og kontakt dem direkte."),
            ("Hvordan finder jeg billig bilpleje i Odense?", "Vælg kun de ydelser bilen har brug for, tøm bilen inden, og spørg efter en fast pakke. Kontakt gerne et par bilplejere direkte og beskriv bilen ens, så kan du sammenligne priserne. Det koster ikke noget at søge på FindBilplejere.dk."),
            ("Hvor ofte bør jeg få min bil plejet?", "De fleste har godt af en grundig rengøring et par gange om året, især før og efter vinteren, hvor vejsalt slider på lak og undervogn. Kører du meget, eller holder bilen udendørs, kan det betale sig oftere."),
            ("Kan en bilplejer komme ud til mig i Odense?", "Ja, nogle bilplejere tilbyder mobil bilpleje og kommer hjem til dig eller på arbejdspladsen. De er markeret med \"Kommer ud til dig\" i listen. Se på den enkelte bilplejers profil, hvilket område de dækker."),
            ("Hvor lang tid tager bilpleje?", "En udvendig vask tager ofte en til to timer. En grundig indvendig rens eller en polering kan tage det meste af en dag, og en keramisk coating tager typisk en til to dage, fordi lakken skal poleres først. Spørg bilplejeren, når du booker."),
            ("Hvornår skal jeg bestille tid?", "Efterår og forår er travle perioder, fordi mange vil have bilen klar til og fri af vinteren. Bestil gerne en til to uger i forvejen, hvis du har en bestemt dato, fx et bilsalg eller en leasingaflevering."),
            FAQ_GRATIS,
        ],
        "guides": ["vask-bilen-om-vinteren", "polering-eller-coating", "klargoering-foer-salg", "aflevering-af-leasingbil"],
    },
    "svendborg": {
        "navn": "Svendborg",
        "titel": "Bilpleje i Svendborg – rengøring af bil, bilvask og polering på Sydfyn",
        "titel_kort": "Bilpleje Svendborg og Sydfyn – rengøring",
        "beskrivelse": "Find bilpleje i Svendborg, Faaborg og på Sydfyn: rengøring af bil, indvendig rengøring, bilvask og polering. Kontakt lokale bilplejere direkte. Gratis.",
        "h1": "Bilpleje og rengøring af bil i Svendborg og på Sydfyn",
        "afstand_fra": ["Svendborg", "Faaborg", "Kværndrup", "Gudme"],
        "intro": "Find en bilplejer til bilvask, rengøring af bil og polering i Svendborg og på Sydfyn, også hvis du bor i Faaborg, på Tåsinge eller i Ollerup, Skårup eller Vester Skerninge. Se ydelser og kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
        "sektioner": [
            ("Havneby, salt luft og bakker", """      <p>Svendborg ligger helt ned til Svendborgsund, og mange bor tæt på vandet. Den salte luft fra havet og vejsaltet om vinteren er en hård kombination for lak, fælge og undervogn. En grundig vask og et beskyttende lag voks eller coating gør stor forskel for, hvor længe bilen holder sig pæn.</p>
      <p>Om sommeren kommer mange turister og sejlere til byen, og mange lokale bruger bilen til at trække båd eller campingvogn. Har du kørt ned ad en slæbested-rampe med saltvand, så skyl bilen og trailerens hjul godt bagefter. En vaskehal i Svendborg fjerner det groveste, men en bilvask i hånden når også de steder, som børsterne ikke kommer til.</p>"""),
            ("Faaborg: landeveje, mudder og kystluft", """      <p>Omkring Faaborg kører de fleste på landeveje mellem marker, skov og Svanninge Bakker. Det betyder mudder, grus og jord i hjulkasser og på dørkarme, især i efteråret og vinteren. Ved kysten kommer den salte havluft oveni.</p>
      <p>En grundig undervognsvask og en rens af hjulkasserne fjerner det, du ikke selv kan se. Og en god indvendig rens tager det sand og den jord, der bliver båret ind i bilen. Der er endnu ingen bilplejer med adresse i selve Faaborg på FindBilplejere.dk, men der er cirka 20 km til både Svendborg og Årslev, og nogle bilplejere kører ud.</p>"""),
            ("Rengøring og polering af bil på Sydfyn", YDELSER),
            ("Sådan finder du den rigtige bilplejer på Sydfyn", """      <p>På Sydfyn er der længere mellem bilplejerne end i Odense. Derfor viser vi dig altid de nærmeste, sorteret efter afstand. Nogle bilplejere kører ud, så du ikke selv skal aflevere bilen. Se efter mærket "Kommer ud til dig".</p>
      <p>Beskriv din bil og hvad du vil have lavet, når du kontakter bilplejeren. Så får du hurtigst en præcis pris.</p>"""),
        ],
        "faq": [
            ("Hvad koster bilpleje i Svendborg?", "Det afhænger af bilen, dens stand og hvad du vil have lavet. En håndvask koster langt mindre end en polering eller en keramisk coating. Kontakt bilplejeren direkte og beskriv din bil for at få en præcis pris."),
            ("Skader den salte havluft i Svendborg min bil?", "Saltet i luften tæt ved vandet kan sætte sig på lak og metal, ligesom vejsalt. En regelmæssig vask og en beskyttelse som voks eller coating gør det sværere for saltet at sætte sig fast."),
            ("Hvordan får jeg mudder og jord ud af bilen?", "Støvsug grundigt og lad mudder tørre, før du børster det væk. Sidder det fast i tæpper og måtter, kan en bilplejer dybderense dem med en tæpperenser."),
            ("Er der bilplejere, der kommer ud til mig på Sydfyn?", "Ja, nogle bilplejere tilbyder mobil bilpleje. De er markeret med \"Kommer ud til dig\" i listen. Spørg dem, om de dækker din adresse."),
            FAQ_GRATIS,
        ],
    },
    "ringe": {
        "navn": "Ringe",
        "titel": "Bilpleje i Ringe – rengøring og polering af bil på Midtfyn",
        "beskrivelse": "Find bilpleje i Ringe og på Midtfyn: rengøring af bil indvendig og udvendig, bilvask, polering og klargøring. Kontakt bilplejeren direkte, gratis.",
        "h1": "Bilpleje og rengøring af bil i Ringe og på Midtfyn",
        "afstand_fra": ["Ringe", "Årslev", "Kværndrup", "Ryslinge"],
        "intro": "Find en bilplejer til rengøring af bil, bilvask og polering i Ringe og på Midtfyn, fx Kværndrup, Ryslinge, Årslev og Nr. Lyndelse. Se ydelser og kontakt bilplejeren direkte. Gratis og uden mellemled.",
        "sektioner": [
            ("Midt på Fyn, midt mellem det hele", """      <p>Ringe ligger midt på Fyn ved motorvejen mellem Odense og Svendborg, og mange herfra pendler i begge retninger. Det betyder mange kilometer, og både motorvej og landeveje sætter deres spor på lakken.</p>
      <p>Fra Ringe er der kort vej til bilplejere både i byen, i Årslev og i Odense. Vi viser dem sorteret efter afstand, så du kan vælge den, der passer dig bedst.</p>"""),
            ("Rengøring og polering af bil i Ringe", YDELSER),
            ("Sådan vælger du bilplejer", """      <ul>
        <li>Se hvilke ydelser bilplejeren tilbyder, og om de dækker dit område.</li>
        <li>Kig efter anmeldelser og billeder af tidligere arbejde.</li>
        <li>Beskriv din bil og hvad du ønsker, så du kan få en præcis pris.</li>
      </ul>"""),
        ],
        "faq": [
            ("Hvad koster bilpleje i Ringe?", "Det afhænger af bilen og hvad du vil have lavet. Kontakt bilplejeren direkte og beskriv bilen, så får du den mest præcise pris."),
            ("Hvad er en polering?", "En polering fjerner et meget tyndt lag af lakken, så fine ridser og swirls forsvinder, og lakken skinner igen. Den kan laves i flere trin, alt efter hvor slidt lakken er."),
            ("Er der bilplejere, der kører ud på Midtfyn?", "Ja, nogle tilbyder mobil bilpleje. De er markeret med \"Kommer ud til dig\" i listen."),
            FAQ_GRATIS,
        ],
    },
}

BYER["birkerod"] = {
    "navn": "Birkerød",
    "titel": "Bilpleje i Birkerød – rengøring af bil, polering og coating",
    "beskrivelse": "Find bilpleje i Birkerød og Nordsjælland: rengøring af bil indvendig og udvendig, polering og coating. Kontakt lokale bilplejere direkte. Gratis.",
    "h1": "Bilpleje og rengøring af bil i Birkerød",
    "intro": "Find en bilplejer til rengøring af bil, polering og coating i Birkerød og omegn, også hvis du bor i Bistrup, Høje Sandbjerg, Kajerød eller Bregnerød. Se hvad de tilbyder, og kontakt bilplejeren direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
    "sektioner": [
        ("Bilpleje i Birkerød og Nordsjælland", """      <p>Birkerød ligger midt i Nordsjælland mellem skov og sø, med Hillerødmotorvejen og Kongevejen lige ved siden af. Mange pendler ind mod København hver dag, og bilen holder ofte under træerne i villakvartererne. Det giver harpiks, blade og fuglesnavs på lakken om sommeren og vejsalt om vinteren.</p>
      <p>En bilplejer kan fjerne harpiks og pletter skånsomt, polere fine ridser væk og beskytte lakken med voks eller keramisk coating, så den holder sig pæn længere. Vi viser også bilplejere i nabobyerne, fx Farum, Allerød, Hørsholm og Lyngby, sorteret efter afstand.</p>"""),
        ("Rengøring og polering af bil i Birkerød", YDELSER),
        ("Sådan vælger du den rigtige bilplejer", """      <ul>
        <li>Se hvilke ydelser bilplejeren tilbyder, og om de dækker dit område.</li>
        <li>Kig efter anmeldelser og billeder af tidligere arbejde.</li>
        <li>Beskriv din bil og hvad du ønsker, så du kan få en præcis pris.</li>
        <li>Spørg om bilplejeren kan komme ud til dig, eller om du skal aflevere bilen.</li>
      </ul>"""),
    ],
    "faq": [
        ("Hvad koster bilpleje i Birkerød?", "Prisen afhænger af bilens størrelse, stand og hvad du vil have lavet. En håndvask koster langt mindre end en polering eller en keramisk coating. Kontakt bilplejeren direkte og beskriv din bil, så får du den mest præcise pris."),
        ("Kan man få keramisk coating i Birkerød?", "Ja. Flere bilplejere i Birkerød og Nordsjælland tilbyder polering og keramisk coating. Se ydelserne på den enkelte bilplejers profil i listen ovenfor."),
        ("Hvordan får jeg harpiks og fuglesnavs af lakken?", "Fjern det hurtigt, da det kan ætse sig ned i lakken. Brug ikke en hård svamp. En bilplejer kan fjerne det skånsomt og polere eventuelle mærker væk bagefter, og en coating gør det lettere at fjerne næste gang."),
        FAQ_GRATIS,
    ],
    "guides": ["polering-eller-coating", "vask-bilen-om-vinteren", "klargoering-foer-salg", "aflevering-af-leasingbil"],
    "naboer": [("farum", "Farum"), ("helsingor", "Helsingør"), ("lyngby", "Lyngby"), ("hillerod", "Hillerød")],
}

BYER["aabybro"] = {
    "navn": "Aabybro",
    "titel": "Bilpleje i Aabybro – polering af bil, coating og rengøring",
    "titel_kort": "Bilpleje Aabybro – polering og coating",
    "beskrivelse": "Find bilpleje i Aabybro og Jammerbugt: polering, keramisk coating og indvendig rengøring af bil. Kontakt lokale bilplejere direkte, gratis.",
    "h1": "Bilpleje, polering og keramisk coating i Aabybro",
    "intro": "Find en bilplejer til polering, keramisk coating og rengøring af bil i Aabybro og omegn, fx Biersted, Gjøl, Brovst og Nørresundby. Se hvad de tilbyder, og kontakt bilplejeren direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
    "sektioner": [
        ("Bilpleje i Aabybro og Jammerbugt", """      <p>Aabybro ligger i Jammerbugt Kommune, tæt på Limfjorden og ikke langt fra Vesterhavet. Vind fra havet, sand og vejsalt om vinteren slider på lak, fælge og undervogn, og mange kører dagligt ad landevejen eller motorvejen ind mod Aalborg.</p>
      <p>En bilplejer kan vaske salt og sand grundigt af, polere fine ridser væk og beskytte lakken med keramisk coating eller voks, så snavset ikke sætter sig så hårdt fast. Vi viser også bilplejere i Nordjylland omkring Aabybro, sorteret efter afstand.</p>"""),
        ("Rengøring og polering af bil i Aabybro", YDELSER),
        ("Keramisk coating i Aabybro", """      <p>Keramisk coating er et hårdt, blankt lag oven på lakken. Det beskytter mod vejsalt, sand og fugleklatter og gør bilen langt lettere at holde ren, fordi vand og snavs preller af. Inden coatingen lægges på, bliver lakken som regel poleret, så den er helt ren og uden fine ridser.</p>
      <p>Spørg bilplejeren, hvor længe coatingen holder, hvor mange trin lakken poleres i, og hvordan du bedst vasker bilen bagefter. <a href="/guide/polering-eller-coating/">Læs mere om polering eller coating</a>.</p>"""),
    ],
    "faq": [
        ("Hvad koster bilpleje i Aabybro?", "Det afhænger af bilen, dens stand og hvad du vil have lavet. En håndvask koster langt mindre end en polering eller en keramisk coating. Kontakt bilplejeren direkte og beskriv din bil for at få en præcis pris."),
        ("Hvor længe holder keramisk coating?", "Typisk fra et til flere år, afhængigt af produktet, og hvordan bilen bliver vasket bagefter. Spørg bilplejeren, hvor længe deres coating holder, og om der følger en garanti med."),
        ("Er der bilpleje tæt på Aabybro, hvis jeg bor i Nørresundby eller Brovst?", "Ja. Listen ovenfor viser bilplejerne tættest på Aabybro, sorteret efter afstand, så du kan se hvem der ligger nærmest dig."),
        FAQ_GRATIS,
    ],
    "guides": ["polering-eller-coating", "vask-bilen-om-vinteren", "klargoering-foer-salg", "aflevering-af-leasingbil"],
    "naboer": [("aalborg", "Aalborg"), ("norresundby", "Nørresundby"), ("brovst", "Brovst"), ("fjerritslev", "Fjerritslev")],
}


# ---------- Områdesider (erstatter bysider uden egne bilplejere) ----------
# "praep" = "på" giver "Bilpleje på Vestfyn". "origin" er den by, listen
# sorteres efter afstand fra. "afstand_fra" giver tabellen med nærmeste
# bilplejer fra hver by, beregnet ved byg (byg_sider.py henter bilplejerne).

BYER["vestfyn"] = {
    "navn": "Vestfyn",
    "praep": "på",
    "origin": "aarup",
    "titel_kort": "Bilpleje i Middelfart, Assens og Aarup",
    "titel": "Bilpleje på Vestfyn – rengøring af bil i Middelfart, Assens og Aarup",
    "beskrivelse": "Bilpleje, rengøring og polering af bil på Vestfyn: Middelfart, Strib, Assens, Aarup, Glamsbjerg og Vissenbjerg. Se afstand til nærmeste bilplejer. Gratis.",
    "h1": "Bilpleje og rengøring af bil på Vestfyn",
    "afstand_fra": ["Middelfart", "Assens", "Aarup", "Glamsbjerg", "Vissenbjerg", "Haarby"],
    "intro": "Skal bilen gøres ren eller poleres, og bor du i Middelfart, Strib, Assens, Aarup, Glamsbjerg, Vissenbjerg eller Haarby? Her finder du de nærmeste bilplejere og hvor langt der er til dem. Kontakt bilplejeren direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
    "sektioner": [
        ("Ærligt svar: få bilplejere på Vestfyn endnu", """      <p>Der er endnu ingen bilplejer med adresse på Vestfyn på FindBilplejere.dk. Derfor har vi samlet Middelfart, Assens og oplandet på én side i stedet for at lave en tom side for hver by. Tabellen ovenfor viser de nærmeste bilplejere fra din by, så du kan se, om turen er værd at tage, eller om du skal vælge en, der kommer ud til dig.</p>
      <p>Fra det meste af Vestfyn er der 20 til 40 km til bilplejerne i Odense og Årslev. Mange afleverer bilen om morgenen på vej til arbejde og henter den igen om eftermiddagen.</p>"""),
        ("Middelfart og Strib: pendlerbil over Lillebælt", """      <p>Mange i Middelfart og Strib kører dagligt over Lillebæltsbroen til Fredericia, Kolding og Vejle. Det giver mange kilometer på motorvejen, og det kan ses på lakken: stenslag, insekter, tjære og vejsalt. En professionel vask og en beskyttelse af lakken holder bilen pæn, også når den bliver brugt meget. <a href="/guide/polering-eller-coating/">Læs om forskellen på voks og coating</a>.</p>
      <p>Arbejder du i Trekantområdet, kan en bilplejer i Jylland også ligge tæt på din arbejdsplads. Søg på din arbejdsby på forsiden.</p>"""),
        ("Assens og oplandet: kystluft og markveje", """      <p>Assens ligger ud til Lillebælt med havn og lystbådehavn, og oplandet omkring Glamsbjerg, Haarby og Aarup er præget af landbrug. Bilerne kører både i salt kystluft og på veje med jord og grus fra markerne. Det kan betale sig at få bilen vasket grundigt et par gange om året og få lakken beskyttet med voks eller coating, så snavset ikke sidder så hårdt fast.</p>"""),
        ("Hvad kan en bilplejer hjælpe med?", YDELSER),
    ],
    "faq": [
        ("Er der en bilplejer i Middelfart eller Assens?", "Der er endnu ingen bilplejer med adresse i Middelfart eller Assens på FindBilplejere.dk. Se de nærmeste i tabellen på siden. Er du selv bilplejer på Vestfyn, kan du blive listet gratis."),
        ("Kan jeg få bilen plejet, mens jeg er på arbejde?", "Mange bilplejere tilbyder, at du afleverer bilen om morgenen og henter den efter arbejde. Nogle kommer også ud til dig. Spørg bilplejeren, hvad der passer bedst."),
        ("Kan en bilplejer rense hundehår ud af bilen?", "Ja, de fleste bilplejere tilbyder indvendig rens, og mange har særligt udstyr til at få hundehår ud af tæpper og sæder."),
        ("Hvornår skal jeg have lagt coating på?", "Det bedste tidspunkt er før vinteren, så lakken er beskyttet mod vejsalt. Coating kan dog lægges på hele året, så længe bilen kan stå tørt og varmt, mens den hærder."),
        FAQ_GRATIS,
    ],
}

BYER["nordfyn"] = {
    "navn": "Nordfyn",
    "praep": "på",
    "origin": "otterup",
    "titel_kort": "Bilpleje i Bogense, Otterup og Søndersø",
    "titel": "Bilpleje på Nordfyn – rengøring af bil i Bogense, Otterup og Søndersø",
    "beskrivelse": "Bilpleje, rengøring og polering af bil på Nordfyn: Bogense, Otterup og Søndersø. Se afstand til nærmeste bilplejer, og kontakt dem direkte. Gratis.",
    "h1": "Bilpleje og rengøring af bil på Nordfyn",
    "afstand_fra": ["Bogense", "Otterup", "Søndersø", "Morud"],
    "intro": "Skal bilen gøres ren eller poleres, og bor du i Bogense, Otterup, Søndersø eller Morud? Her finder du de nærmeste bilplejere og hvor langt der er til dem. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
    "sektioner": [
        ("Ærligt svar: ingen bilplejer på Nordfyn endnu", """      <p>Der er endnu ingen bilplejer med adresse på Nordfyn på FindBilplejere.dk. Derfor har vi én side for hele Nordfyn i stedet for en tom side pr. by. Fra Otterup og Søndersø er der kun omkring 20 km til bilplejerne i Odense N og Odense NV, og fra Bogense knap 30 km.</p>
      <p>Mange på Nordfyn arbejder i Odense. Så er det nemt at aflevere bilen hos en bilplejer i den nordlige del af byen om morgenen og hente den efter arbejde.</p>"""),
        ("Landeveje, landbrug og havneby", """      <p>Bogense er en havneby, og oplandet består af landsbyer og landbrug. Mange kører langt på landeveje, og det giver snavs, grus og vejsalt på bilen og mange kilometer på sæderne. En grundig udvendig vask og en dybderens indvendigt får bilen til at føles som ny igen. Det er også en god idé, hvis bilen snart skal sælges. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste før salg</a>.</p>"""),
        ("Hvad kan en bilplejer hjælpe med?", YDELSER),
    ],
    "faq": [
        ("Er der en bilplejer i Bogense?", "Der er endnu ingen bilplejer med adresse i Bogense på FindBilplejere.dk. De nærmeste ligger i Odense, knap 30 km væk. Se tabellen på siden. Er du selv bilplejer på Nordfyn, kan du blive listet gratis."),
        ("Kan en bilplejer fjerne lugt fra bilen?", "Ja. En grundig indvendig rens af sæder, tæpper og loft fjerner det meste lugt. Nogle bilplejere tilbyder også ozonbehandling mod fx røg- eller dyrelugt."),
        ("Hvor lang tid tager en indvendig rens?", "Typisk nogle timer, afhængigt af bilens størrelse og stand. Er sæderne meget snavsede, skal de også tørre, før du kan få bilen igen."),
        FAQ_GRATIS,
    ],
}

BYER["ostfyn"] = {
    "navn": "Østfyn",
    "praep": "på",
    "origin": "langeskov",
    "titel_kort": "Bilpleje Nyborg og Kerteminde – polering",
    "titel": "Bilpleje på Østfyn – rengøring og polering af bil i Nyborg og Kerteminde",
    "beskrivelse": "Bilpleje, rengøring af bil og polering af bil på Østfyn: Nyborg, Kerteminde, Munkebo, Langeskov og Ullerslev. Se nærmeste bilplejer. Gratis.",
    "h1": "Bilpleje og polering af bil i Nyborg og på Østfyn",
    "afstand_fra": ["Nyborg", "Kerteminde", "Munkebo", "Langeskov", "Ullerslev"],
    "intro": "Skal bilen gøres ren eller poleres, og bor du i Nyborg, Kerteminde, Munkebo, Langeskov eller Ullerslev? Her finder du de nærmeste bilplejere og hvor langt der er til dem. Kontakt bilplejeren direkte. Det er gratis, og der er ingen mellemled.",
    "sektioner": [
        ("Ærligt svar: ingen bilplejer på Østfyn endnu", """      <p>Der er endnu ingen bilplejer med adresse i Nyborg eller Kerteminde på FindBilplejere.dk. Derfor har vi én side for Østfyn i stedet for en tom side pr. by. Fra Munkebo og Langeskov er der under 15 km til bilplejerne i Odense, og fra Nyborg og Kerteminde 25 til 30 km.</p>"""),
        ("Rengøring og polering af bil i Nyborg", """      <p>Mange i Nyborg pendler over Storebæltsbroen eller ad E20 mod Odense og Jylland. Mange kilometer på motorvejen betyder stenslag og fine ridser i fronten, insekter om sommeren og et tykt lag salt om vinteren. En bilplejer kan stå for rengøring af bilen indvendigt og udvendigt, rense fronten for insekter og tjære, polere fine ridser væk og lægge en coating eller voks på, så bilen er nemmere at vaske selv mellem besøgene.</p>"""),
        ("Bilrengøring i Kerteminde: salt havluft", """      <p>Kerteminde ligger ved fjorden og Storebælt, og mange bor tæt på vandet. Havluften indeholder salt, som sætter sig på lak og blanke metaldele, og om vinteren kommer vejsaltet oveni. En regelmæssig vask fjerner saltet, før det gør skade. <a href="/guide/vask-bilen-om-vinteren/">Se vores guide til vinter-vask</a>.</p>"""),
        ("Hvad kan en bilplejer hjælpe med?", YDELSER),
    ],
    "faq": [
        ("Er der en bilplejer i Nyborg eller Kerteminde?", "Der er endnu ingen bilplejer med adresse i Nyborg eller Kerteminde på FindBilplejere.dk. Se de nærmeste i tabellen på siden. Er du selv bilplejer på Østfyn, kan du blive listet gratis."),
        ("Kan en bilplejer fjerne stenslag?", "Små stenslag kan ofte gøres mindre synlige, og fine ridser omkring dem kan poleres væk. Dybe stenslag, der går gennem lakken, skal typisk pletlakeres. Spørg bilplejeren, hvad der kan lade sig gøre på din bil."),
        ("Hvor ofte skal jeg vaske bilen, når jeg bor ved vandet?", "Bor du tæt ved kysten, eller kører du dagligt på saltede veje, er en vask hver anden til tredje uge en god tommelfingerregel om vinteren, gerne med skyl af undervogn og hjulkasser."),
        FAQ_GRATIS,
    ],
}

# ---------- Byer uden for Fyn med flere bilplejere ----------
ANDRE_BYER_ORDEN += ["aarhus", "herning"]

BYER["aarhus"] = {
    "navn": "Aarhus",
    "titel_kort": "Bilpleje i Aarhus – rengøring og polering",
    "titel": "Bilpleje i Aarhus – rengøring af bil, polering og klargøring",
    "titel_kort": "Bilpleje Aarhus – polering og coating",
    "beskrivelse": "Find bilpleje i Aarhus (Århus): polering af bil, keramisk coating, rengøring af bil og klargøring i Brabrand, Højbjerg og Risskov. Gratis.",
    "h1": "Bilpleje og rengøring af bil i Aarhus",
    "afstand_fra": ["Aarhus", "Brabrand", "Højbjerg", "Åbyhøj", "Risskov", "Tilst"],
    "intro": "Søger du bilpleje, autopleje, polering eller keramisk coating i Aarhus (Århus)? Her finder du bilplejere i Aarhus og omegn, fra Brabrand og Tilst i vest til Højbjerg i syd og Risskov i nord. Se hvad de tilbyder, og kontakt bilplejeren direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
    "sektioner": [
        ("Bilpleje i hele Aarhus", """      <p>Aarhus er Danmarks næststørste by, og bilplejerne ligger spredt fra centrum til forstæderne. Nogle har værksted i erhvervsområderne i Brabrand og Højbjerg, andre er mobile og kommer ud til dig hjemme eller på arbejdspladsen. Vi viser altid de bilplejere, der ligger tættest på, så du ikke skal krydse byen.</p>
      <p>Bor du i midtbyen uden egen garage, kan en mobil bilplejer være en god løsning. De er markeret med "Kommer ud til dig" i listen.</p>"""),
        ("Ringvej, motorvej og bymiljø", """      <p>Mange aarhusianere kører dagligt på Ringvejen, Søftenvej og E45. Det giver stenslag og fine ridser i fronten, tjære og insekter. Biler, der holder på gaden i byen, får også mere støv, sod og fugleklatter end biler i en carport.</p>
      <p>En bilplejer kan rense lakken skånsomt, polere fine ridser væk og lægge en keramisk coating eller voks på, så snavs og fugleklatter ikke ætser sig fast. <a href="/guide/polering-eller-coating/">Læs forskellen på polering og coating</a>.</p>"""),
        ("Rengøring, polering og klargøring af bil i Aarhus", YDELSER),
        ("Sådan vælger du den rigtige bilplejer", """      <ul>
        <li>Se hvilke ydelser bilplejeren tilbyder, og om de dækker din bydel.</li>
        <li>Kig efter anmeldelser og billeder af tidligere arbejde.</li>
        <li>Beskriv din bil og hvad du ønsker, så du kan få en præcis pris.</li>
        <li>Spørg om du kan aflevere bilen om morgenen og hente den efter arbejde.</li>
      </ul>"""),
    ],
    "faq": [
        ("Hvad koster bilpleje i Aarhus?", "Det afhænger af bilens størrelse, stand og hvad du vil have lavet. En håndvask er en mindre opgave end en polering eller en keramisk coating. Kontakt et par bilplejere direkte og beskriv din bil, så får du den mest præcise pris."),
        ("Er der bilplejere i Aarhus, der kommer ud til mig?", "Ja, nogle bilplejere i Aarhus tilbyder mobil bilpleje og kommer hjem til dig eller på arbejdspladsen. De er markeret med \"Kommer ud til dig\" i listen."),
        ("Kan man få keramisk coating i Aarhus?", "Ja. Flere bilplejere i Aarhus og omegn tilbyder polering og keramisk coating. Se ydelserne på den enkelte bilplejers profil."),
        ("Hvordan får jeg fugleklatter og harpiks af lakken?", "Fjern det hurtigt, da det kan ætse sig ned i lakken, og brug ikke en hård svamp. En bilplejer kan fjerne det skånsomt og polere eventuelle mærker væk bagefter."),
        FAQ_GRATIS,
    ],
    "guides": ["polering-eller-coating", "klargoering-foer-salg", "aflevering-af-leasingbil", "vask-bilen-om-vinteren"],
    "naboer": [("odder", "Odder"), ("hovedgard", "Hovedgård")],
}

BYER["herning"] = {
    "navn": "Herning",
    "titel": "Bilpleje i Herning – rengøring af bil, polering og klargøring",
    "beskrivelse": "Find bilpleje i Herning og omegn: rengøring af bil indvendig og udvendig, polering og klargøring af bil. Kontakt lokale bilplejere direkte. Gratis.",
    "h1": "Bilpleje og rengøring af bil i Herning",
    "afstand_fra": ["Herning", "Ikast", "Sunds", "Vinderup", "Holstebro"],
    "intro": "Find en bilplejer i Herning og omegn, fx Ikast, Sunds og Gjellerup. Se hvad de tilbyder, og kontakt bilplejeren direkte på telefon, mail eller hjemmeside. Det er gratis, og der er ingen mellemled.",
    "sektioner": [
        ("Bilpleje i Herning og Midtjylland", """      <p>I og omkring Herning kører mange langt, både på motorvejene mod Aarhus og Vejle og på landeveje gennem hede og landbrugsland. Det giver snavs, grus og jord på bilen og mange kilometer på sæderne. En grundig udvendig vask, en rens af hjulkasserne og en dybderens indvendigt gør bilen pæn igen.</p>
      <p>Skal bilen sælges, eller er den en leasingbil, der snart skal afleveres, kan en polering og en grundig indvendig rens gøre en stor forskel. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste før salg</a>.</p>"""),
        ("Rengøring og polering af bil i Herning", YDELSER),
        ("Find den nærmeste bilplejer", """      <p>Listen viser bilplejerne sorteret efter afstand fra Herning. Bor du i Holstebro- eller Skive-området, kan du også se bilplejere længere mod nord og vest, og nogle kører ud til dig.</p>"""),
    ],
    "faq": [
        ("Hvad koster bilpleje i Herning?", "Det afhænger af bilens størrelse, stand og hvad du vil have lavet. Kontakt bilplejeren direkte og beskriv bilen, så får du den mest præcise pris."),
        ("Kan en bilplejer fjerne lugt fra bilen?", "Ja. En grundig indvendig rens af sæder, tæpper og loft fjerner det meste lugt. Nogle bilplejere tilbyder også ozonbehandling mod fx røg- eller dyrelugt."),
        ("Hvor længe holder keramisk coating?", "Typisk fra et til flere år, afhængigt af produktet, og hvordan bilen bliver vasket bagefter. Spørg bilplejeren, hvor længe deres coating holder."),
        FAQ_GRATIS,
    ],
    "guides": ["polering-eller-coating", "klargoering-foer-salg", "aflevering-af-leasingbil", "vask-bilen-om-vinteren"],
    "naboer": [("vinderup", "Vinderup"), ("aarhus", "Aarhus")],
}

# ---------- Byer med mindst én live bilplejer (egen tekst i byer_flere.py) ----------
from byer_flere import sider as _flere
for _k, _b in _flere(YDELSER, FAQ_GRATIS).items():
    BYER[_k] = _b
    ANDRE_BYER_ORDEN.append(_k)
