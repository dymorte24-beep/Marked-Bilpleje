# -*- coding: utf-8 -*-
"""Guide-artikler under /guide/. Ingen kroner-beløb (vi viser ikke priser).

"type": "forklaring" = "Hvad er X?"-side med animerede tegninger (<!--FIG:navn--> se figurer.py)."""

from figurer import trin

GUIDES = [
    {
        "slug": "rengoering-af-bil",
        "kort": "Rengøring af bil: ind- og udvendigt",
        "titel": "Rengøring af bil: indvendig og udvendig rengøring trin for trin | FindBilplejere.dk",
        "beskrivelse": "Sådan gør du bilen ren indvendigt og udvendigt, og hvornår det kan betale sig at få en professionel bilplejer til rengøring af bilen.",
        "h1": "Rengøring af bil: sådan bliver den ren indeni og udenpå",
        "intro": "En grundig rengøring af bilen handler om mere end en tur i vaskehallen. Her er en enkel plan for indvendig og udvendig rengøring, og hvornår det er klogt at lade en professionel bilplejer gøre det.",
        "brødtekst": """      <h2>Indvendig rengøring af bil</h2>
      <ul>
        <li><strong>Tøm bilen helt.</strong> Tag måtter, barnestole og løse ting ud, så du kan komme til overalt.</li>
        <li><strong>Støvsug oppefra og ned.</strong> Start med loft og sæder, og slut med gulvet. Brug et smalt mundstykke mellem sæderne og i sidelommerne.</li>
        <li><strong>Rens plast og instrumentbord.</strong> Brug en mild rens og en mikrofiberklud. Undgå blanke midler på rattet og pedalerne, de bliver glatte.</li>
        <li><strong>Pletter i sæder og tæpper.</strong> Dup med en tekstilrens, og tør godt efter. Er pletterne gamle, eller lugter bilen, kræver det en dybderens med tæpperenser.</li>
        <li><strong>Ruder til sidst.</strong> Rens ruderne indvendigt med en ren klud, så du ikke smører støv ud på glasset.</li>
      </ul>

      <h2>Udvendig rengøring af bil</h2>
      <ul>
        <li><strong>Skyl først.</strong> Fjern det grove snavs med vand eller skum, før noget rører lakken.</li>
        <li><strong>Håndvask med to spande.</strong> Én med sæbevand og én med rent vand til at skylle vaskehandsken. Så slæber du ikke grus rundt på lakken.</li>
        <li><strong>Fælge og hjulkasser for sig.</strong> Brug en separat børste, så bremsestøv ikke kommer op på lakken.</li>
        <li><strong>Tør med mikrofiber.</strong> Så undgår du kalkpletter.</li>
      </ul>

      <h2>Hvornår kan det betale sig at få en bilplejer?</h2>
      <p>Rengøring af bilen kan sagtens klares selv. Men en bilplejer har udstyr, du sjældent har derhjemme: tæpperenser, damprens, ozon mod lugt og maskiner til polering. Det giver mening, hvis bilen skal sælges eller afleveres, hvis der er dyrehår, røg- eller madlugt, eller hvis du bare vil have den helt ren uden at bruge en weekend på det. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste før salg</a>.</p>

      <h2>Hvad skal du spørge om, når du bestiller?</h2>
      <ul>
        <li>Er det kun indvendig, kun udvendig, eller begge dele?</li>
        <li>Bliver sæderne dybderenset, eller kun støvsuget?</li>
        <li>Hvor lang tid tager det, og kan bilplejeren komme ud til dig?</li>
      </ul>""",
        "faq": [
            ("Hvor lang tid tager en indvendig rengøring af bil?", "En almindelig indvendig rengøring tager typisk et par timer. En dybderens af sæder og tæpper tager længere, fordi stoffet skal tørre bagefter."),
            ("Kan en bilplejer fjerne lugt fra bilen?", "Ja. En grundig indvendig rens fjerner det meste. Ved røg- eller dyrelugt bruger mange bilplejere ozonbehandling."),
            ("Er vaskehal nok til rengøring af bilen udvendigt?", "En vaskehal fjerner det meste snavs, men børsterne kan give fine ridser. En håndvask hos en bilplejer er mere skånsom og kommer ind alle steder."),
        ],
        "cta": "Find en bilplejer tæt på dig, der kan klare både indvendig og udvendig rengøring af bilen.",
    },
    {
        "slug": "vask-bilen-om-vinteren",
        "kort": "Bilvask om vinteren",
        "titel": "Bilvask om vinteren: sådan beskytter du bilen mod vejsalt | FindBilplejere.dk",
        "beskrivelse": "Hvor ofte skal bilen vaskes om vinteren, og hvordan undgår du rust og ridser fra vejsalt? En enkel guide til bilvask og vask af bilen om vinteren.",
        "h1": "Bilvask om vinteren: sådan beskytter du bilen mod vejsalt",
        "intro": "Mange lader bilen være beskidt hele vinteren, fordi det alligevel bliver snavset igen. Men det er netop om vinteren, vasken gør mest gavn. Her er hvorfor, og hvordan du gør det rigtigt.",
        "brødtekst": """      <h2>Hvorfor er vejsalt så slemt?</h2>
      <p>Vejsalt blandet med vand og snavs bliver til en saltlage, der sætter sig i alle sprækker, på undervognen, i hjulkasserne og på bremserne. Salt får metal til at ruste hurtigere, og en lille skade i lakken, fx et stenslag, kan blive til en rustplet, hvis saltet får lov at sidde.</p>
      <p>Saltet slider også på lakken. Den mister glansen, og snavset sætter sig hårdere fast, så bilen bliver sværere at få ren.</p>

      <h2>Hvor ofte skal bilen vaskes om vinteren?</h2>
      <p>En god tommelfingerregel er en vask hver anden til tredje uge, når der saltes på vejene. Kører du meget, eller bor du ved kysten, kan det betale sig oftere. Det vigtigste er at få saltet af, efter en periode med meget salt og slud.</p>

      <h2>Sådan vasker du bilen rigtigt om vinteren</h2>
      <ul>
        <li><strong>Start med at skylle.</strong> Brug højtryk eller skum til at fjerne det grove snavs og saltet, før noget rører lakken. Grus og salt virker som sandpapir.</li>
        <li><strong>Husk undervognen og hjulkasserne.</strong> Det er her, saltet samler sig, og her rusten starter. Vælg et program med undervognsskyl i vaskehallen, eller skyl grundigt selv.</li>
        <li><strong>Vask ikke i frostvejr, hvis du kan undgå det.</strong> Vand kan fryse i låse og gummilister. Vælg en dag lige over frysepunktet, og tør dørkarme og lister af bagefter.</li>
        <li><strong>Tør bilen.</strong> Brug et blødt mikrofiberhåndklæde, så du undgår kalkpletter og frosne dørlister.</li>
        <li><strong>Glem ikke indersiden.</strong> Salt fra skoene giver hvide skjolder i tæpperne. Brug gummimåtter om vinteren, og rens dem jævnligt.</li>
      </ul>

      <h2>Vaskehal eller håndvask?</h2>
      <p>En vaskehal er hurtig og fjerner det meste salt, især hvis du vælger undervognsskyl. Men børsterne kan give fine ridser, som ses tydeligt i solen til foråret. En håndvask hos en bilplejer er mere skånsom og kommer ind alle de steder, en maskine ikke når.</p>

      <h2>Beskyt lakken, før vinteren for alvor sætter ind</h2>
      <p>Det bedste, du kan gøre, er at beskytte lakken, før saltet kommer. En voks, en sealant eller en keramisk coating lægger et lag mellem lakken og saltet. Snavset hænger dårligere fast, og bilen bliver meget nemmere at vaske. <a href="/guide/polering-eller-coating/">Læs forskellen på voks, polering og coating</a>.</p>""",
        "faq": [
            ("Er det skidt at vaske bilen i frostvejr?", "Det er ikke farligt for lakken, men vand kan fryse i låse, dørlister og bremser. Vask helst, når det er lige over frysepunktet, og tør dørkarme og lister af bagefter."),
            ("Skal undervognen vaskes om vinteren?", "Ja. Det er under bilen, vejsaltet samler sig, og her rusten oftest starter. Vælg et vaskeprogram med undervognsskyl, eller skyl selv grundigt i hjulkasserne."),
            ("Kan det betale sig at få bilen coatet før vinteren?", "En coating beskytter lakken mod vejsalt og gør bilen meget lettere at vaske. Den holder typisk i flere år, så den beskytter mange vintre frem."),
        ],
        "cta": "En bilplejer kan vaske bilen grundigt, rense undervognen og lægge en beskyttelse på, så den er klar til vinteren.",
    },
    {
        "slug": "polering-eller-coating",
        "kort": "Polering eller coating?",
        "titel": "Polering af bil, voks eller coating: hvad er forskellen? | FindBilplejere.dk",
        "beskrivelse": "Hvad er forskellen på polering af bil, voks og keramisk coating, og hvad skal du vælge til din bil? Forklaret enkelt.",
        "h1": "Polering af bil, voks eller coating: hvad er forskellen?",
        "intro": "Polering, voks, sealant og keramisk coating bliver ofte blandet sammen. De gør noget helt forskelligt. Her er den korte forklaring, så du ved, hvad du skal spørge efter hos bilplejeren.",
        "brødtekst": """      <h2>Polering: fjerner ridser og giver glansen tilbage</h2>
      <p>En polering fjerner et meget tyndt lag af lakken med en poleremaskine og polermiddel. Det tager fine ridser, swirls (de runde ridser, du ser i solen) og mat, oxideret lak væk. Bagefter skinner lakken som ny.</p>
      <p>Polering kan laves i et eller flere trin. Et trin giver mere glans og fjerner de letteste ridser. Flere trin fjerner dybere ridser, men tager længere tid. Dybe ridser, der går helt gennem lakken, kan ikke poleres væk.</p>

      <h2>Voks: hurtig glans og kort beskyttelse</h2>
      <p>Voks lægges oven på lakken og giver dyb glans og et lag, der får vandet til at perle af. Den er nem at lægge på, men holder typisk kun nogle uger til få måneder. Voks fjerner ikke ridser, den skjuler kun de allermindste.</p>

      <h2>Sealant: voks, der holder længere</h2>
      <p>En sealant er en syntetisk lakforsegling. Den virker som voks, men holder længere, ofte flere måneder. Et godt valg, hvis du vil have beskyttelse uden at gå hele vejen til coating.</p>

      <h2>Keramisk coating: den lange beskyttelse</h2>
      <p>En keramisk coating er en flydende beskyttelse, der hærder til et hårdt, glat lag oven på lakken. Den holder typisk i flere år, beskytter mod vejsalt, fugleklatter og UV-lys og gør bilen markant lettere at vaske.</p>
      <p>Coating forsegler lakken, som den er. Derfor bliver bilen næsten altid poleret først, så ridserne ikke bliver "låst inde" under coatingen. Det er derfor, en coating tager længere tid og koster mere end en voks.</p>

      <h2>Hvad skal jeg vælge?</h2>
      <ul>
        <li><strong>Lakken er mat eller fuld af fine ridser:</strong> start med en polering.</li>
        <li><strong>Du vil bare have glans til sommeren:</strong> en vask og en voks er nok.</li>
        <li><strong>Du vil have beskyttelse i et halvt år:</strong> vælg en sealant.</li>
        <li><strong>Du har en ny eller nyere bil og vil holde den pæn i mange år:</strong> polering plus keramisk coating.</li>
        <li><strong>Du skal sælge bilen:</strong> en polering giver mest for pengene. <a href="/guide/klargoering-foer-salg/">Se vores tjekliste før salg</a>.</li>
      </ul>
      <p>Spørg bilplejeren, hvad de anbefaler til netop din bil. En god bilplejer kigger på lakken først og fortæller ærligt, hvad der kan betale sig.</p>""",
        "faq": [
            ("Hvor længe holder en keramisk coating?", "Det afhænger af produktet og hvordan bilen bliver vasket, men typisk fra et til flere år. Spørg bilplejeren, hvilken coating de bruger, og hvordan du skal vaske bilen bagefter."),
            ("Kan polering skade lakken?", "En polering fjerner et meget tyndt lag lak. Udført af en professionel er det sikkert, men lakken kan ikke poleres uendeligt mange gange. Derfor bør man ikke polere oftere end nødvendigt."),
            ("Kan man lægge voks oven på coating?", "Det er ikke nødvendigt. Mange coatings har en vedligeholdelses-spray, som bilplejeren kan anbefale, og som holder coatingen frisk."),
        ],
        "cta": "En professionel bilplejer kan se på din lak og anbefale den behandling, der passer til bilen og dit budget.",
    },
    {
        "slug": "klargoering-foer-salg",
        "kort": "Klargøring af bil før salg",
        "titel": "Klargøring af bil før salg: tjekliste der gør den lettere at sælge | FindBilplejere.dk",
        "beskrivelse": "Skal du sælge din bil? Med klargøring af bilen, en grundig rengøring, polering og gode billeder ser bilen bedre ud for køberne. Her er tjeklisten.",
        "h1": "Klargøring af bil før salg: tjekliste der gør den lettere at sælge",
        "intro": "Købere bedømmer en brugt bil på få sekunder ud fra billederne. En ren, duftfri bil med skinnende lak ser bedre vedligeholdt ud og vækker tillid. Her er, hvad du skal gøre, før bilen sættes til salg.",
        "brødtekst": """      <h2>1. Gør bilen ren indvendig</h2>
      <p>Det indvendige betyder ofte mest. Støvsug alt, også under sæderne og i bagagerummet. Rens plast, rat og gearknop, og fjern pletter fra sæder og loft. Fjern alle personlige ting, så køberen kan se sig selv i bilen.</p>

      <h2>2. Få lugten væk</h2>
      <p>Røg, hund og gammel mad er det, købere hurtigst lægger mærke til. En duftfrisker skjuler kun lugten. En dybderens af tæpper og sæder fjerner den, og nogle bilplejere tilbyder ozonbehandling mod hårdnakket lugt.</p>

      <h2>3. Vask og poler lakken</h2>
      <p>En grundig håndvask og en let polering fjerner fine ridser og mat lak, så bilen skinner på billederne. Det er ofte den behandling, der gør den største synlige forskel. <a href="/guide/polering-eller-coating/">Læs om polering</a>.</p>

      <h2>4. Fælge, dæk og lygter</h2>
      <ul>
        <li>Rens fælgene for bremsestøv, og giv dækkene en mat dækpleje.</li>
        <li>Gullige, matte forlygter får bilen til at se ældre ud. De kan ofte poleres klare igen.</li>
        <li>Rens ruderne indvendigt og udvendigt, så de ikke giver genskin på billederne.</li>
      </ul>

      <h2>5. Motorrum og papirer</h2>
      <p>Et rent motorrum giver et godt indtryk, når køberen åbner motorhjelmen. Find servicebogen, synsrapporter og kvitteringer frem. Dokumentation for vedligehold er lige så vigtig som en ren bil.</p>

      <h2>6. Tag gode billeder</h2>
      <ul>
        <li>Fotografér i dagslys, gerne på en overskyet dag, så der ikke er skarpe skygger.</li>
        <li>Vælg en rolig baggrund uden andre biler og skraldespande.</li>
        <li>Tag billeder forfra skråt, bagfra skråt, fra siden, af instrumentbrættet, forsæder, bagsæder og bagagerum.</li>
        <li>Vis også eventuelle skader ærligt. Det giver tillid og færre overraskelser ved fremvisningen.</li>
      </ul>

      <h2>Selv eller bilplejer?</h2>
      <p>Du kan selv nå langt med en støvsuger og en god vask. En bilplejer har udstyr til dybderens, polering og lugtfjernelse, som er svært at gøre derhjemme, og kan typisk klargøre bilen på en dag.</p>""",
        "faq": [
            ("Kan det betale sig at klargøre bilen før salg?", "En ren og pæn bil virker bedre vedligeholdt og er ofte lettere at sælge. Hvor meget det betyder for prisen, afhænger af bilen, men det første indtryk på billederne betyder meget for, hvor mange der henvender sig."),
            ("Hvor lang tid før salget skal jeg have bilen klargjort?", "Gerne et par dage før, du tager billederne, så du har billeder af den rene bil fra start. Hold den ren, til den er solgt."),
        ],
        "cta": "En bilplejer kan klargøre bilen indvendigt og udvendigt, så den står skarpt på billederne og ved fremvisningen.",
    },
    {
        "slug": "aflevering-af-leasingbil",
        "kort": "Aflever leasingbilen",
        "titel": "Aflever leasingbilen uden ekstra regning: tjekliste | FindBilplejere.dk",
        "beskrivelse": "Skal din leasingbil afleveres? Se hvad leasingselskabet kigger efter, og hvordan rengøring og polering kan hjælpe dig undgå en regning for skader.",
        "h1": "Aflever leasingbilen uden ekstra regning: tjekliste",
        "intro": "Når en leasingbil afleveres, bliver den gennemgået for skader og slid. Det, der regnes for mere end normalt slid, kan du få en regning for. Med lidt forberedelse kan du undgå mange af de typiske punkter.",
        "brødtekst": """      <p><strong>Vil du have det hele samlet?</strong> Se vores <a href="/leasing/">side om aflevering af leasingbil</a> med 4 trin, en tjekliste du kan krydse af, og bilplejere nær dig.</p>

      <h2>Hvad kigger leasingselskabet efter?</h2>
      <p>Ved afleveringen bliver bilen typisk gennemgået af en uvildig taksator eller af leasingselskabet selv. De kigger efter ridser, buler, stenslag, skader på fælge, flænger og pletter i interiøret, lugt og manglende udstyr. Mange leasingselskaber har en vejledning om, hvad der regnes som normalt slid. Find den i din kontrakt eller spørg dit leasingselskab.</p>

      <h2>Tjekliste før aflevering</h2>
      <ul>
        <li><strong>Gå bilen igennem i dagslys.</strong> Find ridser, stenslag og skader på fælge, før taksatoren gør det.</li>
        <li><strong>Få fine ridser poleret væk.</strong> Overfladeridser og swirls kan ofte fjernes med en polering. Dybe ridser og buler kræver et værksted.</li>
        <li><strong>Rens kabinen grundigt.</strong> Pletter på sæder og tæpper, hundehår og lugt kan give fradrag. En dybderens kan ofte fjerne det.</li>
        <li><strong>Rens fælgene.</strong> Fastbrændt bremsestøv kan ligne skader.</li>
        <li><strong>Find alt udstyr frem.</strong> Ekstra nøgle, servicebog, ladekabel, bagagerumsdækken og hjulsæt, hvis de hørte til bilen.</li>
        <li><strong>Tag dine egne billeder.</strong> Fotografér bilen grundigt på afleveringsdagen, så du har dokumentation for, hvordan den så ud.</li>
      </ul>

      <h2>Hvornår skal jeg have bilen klargjort?</h2>
      <p>Book bilplejeren en til to uger før afleveringen. Så er der tid til at få lavet en pletlakering hos et værksted, hvis polering ikke er nok.</p>

      <h2>Kan det betale sig?</h2>
      <p>Det afhænger af bilens stand og af, hvad dit leasingselskab tager for de enkelte skader. Spørg en bilplejer, om de kan se på bilen og vurdere, hvad der kan fjernes med polering og rens. Så kan du selv sammenligne med, hvad du risikerer at betale.</p>""",
        "faq": [
            ("Kan polering fjerne ridser på en leasingbil?", "Fine ridser i lakkens overflade kan ofte poleres væk. Ridser, du kan mærke med neglen, går typisk for dybt og kræver pletlakering."),
            ("Skal leasingbilen være vasket ved aflevering?", "Det er en god idé. En beskidt bil kan skjule skader, og nogle leasingselskaber opkræver et gebyr for rengøring. En ren bil giver også en mere retvisende gennemgang."),
        ],
        "cta": "En bilplejer kan polere fine ridser væk og rense bilen indvendigt, så den er klar til afleveringen.",
    },
    {
        "slug": "hvad-er-keramisk-coating",
        "type": "forklaring",
        "kort": "Hvad er keramisk coating?",
        "titel": "Hvad er keramisk coating? Sådan virker det på bilen | FindBilplejere.dk",
        "beskrivelse": "Hvad er keramisk coating, hvordan virker det, og hvor længe holder det? Forklaret enkelt, så du ved, hvad du får, når en bilplejer coater din bil.",
        "h1": "Hvad er keramisk coating?",
        "intro": "Keramisk coating er en flydende lakbeskyttelse, der hærder til et hårdt, glat og glasagtigt lag oven på bilens lak. Det giver dyb glans, får vand og snavs til at glide af og beskytter lakken i flere år. Her er den enkle forklaring på, hvad det er, og hvad du skal vide, før du får det lavet.",
        "brødtekst": """      <h2>Keramisk coating kort fortalt</h2>
      <ul>
        <li><strong>Hvad:</strong> en væske med keramiske stoffer (typisk siliciumdioxid, SiO2), der binder sig til lakken.</li>
        <li><strong>Hvad gør den:</strong> lægger et tyndt, hårdt lag, der beskytter mod vejsalt, fugleklatter, UV-lys og snavs.</li>
        <li><strong>Hvor længe holder den:</strong> typisk fra et til flere år, afhængigt af produktet og hvordan bilen bliver vasket.</li>
        <li><strong>Hvem laver den:</strong> de fleste professionelle bilplejere. Det kræver et rent, tørt lokale og en grundig forbehandling af lakken.</li>
      </ul>

      <h2>Hvordan virker keramisk coating?</h2>
      <p>Coatingen lægges på lakken som en tynd væske, panel for panel. Når den hærder, binder den sig til lakkens overflade og danner et lag, der er hårdere og glattere end lakken selv. Laget er så tyndt, at du ikke kan se det, men du kan mærke det: lakken føles glat som glas.</p>
      <p>Fordi overfladen er så glat, får snavs og vand svært ved at hænge fast. Vandet perler af og tager meget af snavset med sig. Det kaldes en hydrofob effekt, og det er grunden til, at en coatet bil er langt nemmere at vaske.</p>

      <!--FIG:coating-lag-->

      <h2>Sådan foregår en keramisk coating hos en bilplejer</h2>
      """ + trin([
            ("Grundig vask.", "Bilen bliver håndvasket, også fælge, dørkarme og sprækker."),
            ("Lakrens.", "Med lakrens (ler) og rensemidler fjernes flyverust, tjære og andet, der sidder fast i lakken."),
            ("Polering.", "Coatingen forsegler lakken, som den er. Derfor bliver ridser og swirls poleret væk først, så de ikke bliver låst inde."),
            ("Affedtning.", "Alle rester af polermiddel og fedt fjernes, så coatingen kan binde ordentligt til lakken."),
            ("Påføring.", "Coatingen lægges på panel for panel og poleres af med mikrofiber."),
            ("Hærdning.", "Bilen står tørt, mens coatingen hærder. Nogle bilplejere bruger varmelamper."),
        ]) + """
      <p>Derfor tager en keramisk coating typisk fra en hel dag til et par dage hos bilplejeren. Det meste af tiden går med forarbejdet, ikke med selve coatingen.</p>

      <!--FIG:coating-virkning-->

      <h2>Fordele ved keramisk coating</h2>
      <ul>
        <li><strong>Lettere at vaske.</strong> Snavs og insekter sidder løsere, og bilen bliver hurtigere ren.</li>
        <li><strong>Beskytter mod vejsalt og fugleklatter.</strong> Laget tager imod, så lakken ikke bliver angrebet så hurtigt. <a href="/guide/vask-bilen-om-vinteren/">Læs om vinter og vejsalt</a>.</li>
        <li><strong>Holder glansen.</strong> Lakken bliver ikke så hurtigt mat og falmet af sol og vejr.</li>
        <li><strong>Holder længe.</strong> Hvor en voks holder uger til få måneder, holder en coating typisk i år.</li>
      </ul>

      <h2>Hvad keramisk coating ikke kan</h2>
      <ul>
        <li><strong>Den gør ikke bilen ridsefri.</strong> Den gør lakken mere modstandsdygtig over for fine vaskeridser, men nøgleridser og dybe ridser kan den ikke stoppe.</li>
        <li><strong>Den stopper ikke stenslag.</strong> Vil du beskytte fronten mod stenslag, er det en lakbeskyttelsesfilm (PPF), du skal spørge efter.</li>
        <li><strong>Bilen skal stadig vaskes.</strong> Den bliver bare meget nemmere at vaske, og den skal helst vaskes skånsomt.</li>
      </ul>

      <h2>Sådan passer du på en coatet bil</h2>
      <ul>
        <li>Lad coatingen hærde. Vask ikke bilen med sæbe den første tid efter behandlingen. Spørg bilplejeren, hvor længe.</li>
        <li>Håndvask med en mild, pH-neutral bilshampoo. Undgå vaskehaller med børster, de slider på laget.</li>
        <li>Få den efterset. Mange coatings holder bedst, hvis bilplejeren ser bilen igen og fornyer toplaget. Ved nogle produkter er det et krav for, at garantien gælder.</li>
      </ul>

      <h2>Er keramisk coating noget for min bil?</h2>
      <p>Coating giver mest mening, hvis bilen er ny eller nyere, eller hvis du gerne vil holde den pæn i flere år uden at vokse den hele tiden. Er lakken mat eller fuld af ridser, starter man med en polering, og så kan coatingen holde resultatet. Skal bilen bare skinne til et salg, er en polering og en voks ofte nok. <a href="/guide/polering-eller-coating/">Se forskellen på polering, voks og coating</a>.</p>
      <p>Spørg bilplejeren, hvilket produkt de bruger, hvor længe det holder, og hvad der er med i forarbejdet. En god bilplejer kigger på lakken først og fortæller ærligt, hvad der kan betale sig.</p>""",
        "faq": [
            ("Hvor længe holder keramisk coating?", "Typisk fra et til flere år. Det afhænger af produktet, af hvor meget bilen kører, og af hvordan den bliver vasket. Håndvask og jævnlige eftersyn får den til at holde længst."),
            ("Kan man selv lægge keramisk coating på bilen?", "Der findes coatings til gør-det-selv, men resultatet står og falder med forarbejdet: vask, lakrens, polering og affedtning. Uden poleremaskine og et tørt lokale bliver det sjældent lige så godt, og ridser bliver låst inde under laget."),
            ("Kan man køre bilen i vaskehal efter keramisk coating?", "Det kan man godt, men børstevask slider på laget og giver fine ridser. En håndvask med mild bilshampoo holder coatingen pæn længst."),
            ("Hvad er forskellen på keramisk coating og lakforsegling?", "Begge beskytter lakken. En keramisk coating er hårdere og holder typisk i år. En lakforsegling (sealant) er lettere at lægge på og holder typisk i måneder."),
        ],
        "cta": "Find en bilplejer tæt på dig, der kan se på din lak og lave en keramisk coating, der holder.",
    },
    {
        "slug": "hvad-er-lakforsegling",
        "type": "forklaring",
        "kort": "Hvad er lakforsegling?",
        "titel": "Hvad er lakforsegling? Sådan beskytter det bilens lak | FindBilplejere.dk",
        "beskrivelse": "Hvad er lakforsegling, hvordan virker det, og hvad er forskellen på lakforsegling, voks og keramisk coating? Forklaret enkelt med tegninger.",
        "h1": "Hvad er lakforsegling?",
        "intro": "Lakforsegling er et tyndt, glat lag af kunststof, der lægges oven på bilens lak. Det giver glans, får vandet til at perle af og beskytter lakken mod snavs og vejsalt i flere måneder. Her er den enkle forklaring.",
        "brødtekst": """      <h2>Lakforsegling kort fortalt</h2>
      <ul>
        <li><strong>Hvad:</strong> en syntetisk beskyttelse (på engelsk kaldet sealant), der binder sig til lakken.</li>
        <li><strong>Hvad gør den:</strong> beskytter mod vejsalt, snavs og sol og gør bilen lettere at vaske.</li>
        <li><strong>Hvor længe holder den:</strong> typisk nogle måneder, længere end voks, men kortere end keramisk coating.</li>
        <li><strong>Godt at vide:</strong> nogle bruger ordet lakforsegling om en keramisk coating. Spørg derfor altid, hvilket produkt bilplejeren bruger.</li>
      </ul>

      <!--FIG:forsegling-lag-->

      <h2>Sådan lægger en bilplejer lakforsegling</h2>
      """ + trin([
            ("Vask.", "Bilen bliver håndvasket grundigt, så der ikke sidder snavs, der kan ridse."),
            ("Lakrens.", "Fastsiddende flyverust og tjære fjernes, så lakken er helt glat."),
            ("Eventuel polering.", "Er lakken mat eller ridset, poleres den først, så forseglingen ikke dækker over ridserne."),
            ("Påføring.", "Forseglingen lægges på i et tyndt lag og tørres af med en ren mikrofiberklud."),
            ("Hærdning.", "Forseglingen får lov at sætte sig, før bilen bliver vasket igen."),
        ]) + """

      <!--FIG:forsegling-holdbarhed-->

      <h2>Hvornår er lakforsegling et godt valg?</h2>
      <ul>
        <li><strong>Før vinteren:</strong> når du vil beskytte lakken mod vejsalt, uden at gå hele vejen til coating. <a href="/guide/vask-bilen-om-vinteren/">Læs om vask om vinteren</a>.</li>
        <li><strong>Hvis du vil have glans, der holder:</strong> den holder længere end voks, så du slipper for at gentage det så tit.</li>
        <li><strong>Hvis bilen er ældre:</strong> det er en enkel måde at holde lakken pæn på.</li>
      </ul>
      <p>Vil du have den længste beskyttelse, så læs om <a href="/guide/hvad-er-keramisk-coating/">keramisk coating</a>. Og er du i tvivl, så se <a href="/guide/polering-eller-coating/">forskellen på polering, voks og coating</a>.</p>""",
        "faq": [
            ("Hvor længe holder en lakforsegling?", "Typisk nogle måneder. Det afhænger af produktet, af vejret og af, hvor ofte og hvordan bilen bliver vasket."),
            ("Er lakforsegling det samme som keramisk coating?", "Nej, ikke helt. Begge beskytter lakken, men en keramisk coating er hårdere og holder typisk i år. Nogle bruger dog ordet lakforsegling om en coating, så spørg, hvilket produkt det er."),
            ("Kan jeg køre i vaskehal med lakforsegling?", "Ja, men børstevask slider hurtigere på laget. En håndvask med mild bilshampoo får forseglingen til at holde længst."),
        ],
        "cta": "Find en bilplejer tæt på dig, der kan lægge en lakforsegling, så bilen er beskyttet.",
    },
    {
        "slug": "hvad-er-polering-af-bil",
        "type": "forklaring",
        "kort": "Hvad er polering af bil?",
        "titel": "Hvad er polering af bil? Sådan fjerner det ridser | FindBilplejere.dk",
        "beskrivelse": "Hvad sker der, når en bil bliver poleret? Se med enkle tegninger, hvordan polering fjerner ridser og giver lakken glansen tilbage.",
        "h1": "Hvad er polering af bil?",
        "intro": "Polering af bil betyder, at en bilplejer med en poleremaskine sliber en meget lille smule af den øverste klarlak væk. Så forsvinder fine ridser, swirls og mat lak, og bilen får glansen tilbage. Her kan du se, hvordan det foregår.",
        "brødtekst": """      <h2>Polering kort fortalt</h2>
      <ul>
        <li><strong>Hvad:</strong> en maskinel behandling, der jævner lakkens overflade med polermiddel og en rondel.</li>
        <li><strong>Hvad fjerner den:</strong> fine ridser, swirls (de runde ridser, du ser i solen), vaskehalsridser og mat, falmet lak.</li>
        <li><strong>Hvad fjerner den ikke:</strong> dybe ridser, der går gennem klarlakken. De kræver pletlakering.</li>
        <li><strong>Hvad gør den ikke:</strong> polering beskytter ikke i sig selv. Derfor afslutter man med voks, lakforsegling eller coating.</li>
      </ul>

      <!--FIG:polering-lag-->

      <h2>Et trin eller flere trin?</h2>
      <p>Bilplejere taler ofte om antal trin. En polering i ét trin giver mere glans og fjerner de letteste ridser. En polering i flere trin starter med et groft polermiddel, der fjerner dybere ridser, og slutter med et fint, der giver den høje glans. Flere trin tager længere tid, men giver et bedre resultat på en ridset bil.</p>

      <h2>Sådan foregår en polering hos en bilplejer</h2>
      """ + trin([
            ("Vask og lakrens.", "Lakken skal være helt ren og glat, før maskinen rører den."),
            ("Tjek af lakken.", "Bilplejeren ser på ridserne i godt lys og måler ofte, hvor tyk lakken er."),
            ("Afdækning.", "Lister, plast og gummi tapes af, så de ikke bliver skadet."),
            ("Polering.", "Lakken bliver poleret panel for panel, i et eller flere trin."),
            ("Beskyttelse.", "Til sidst lægges voks, lakforsegling eller coating, så glansen holder."),
        ]) + """

      <!--FIG:polering-lys-->

      <h2>Hvornår giver polering mening?</h2>
      <ul>
        <li><strong>Når lakken er mat eller fuld af swirls</strong>, typisk efter mange år i vaskehal.</li>
        <li><strong>Før salg</strong>, fordi en skinnende bil ser bedre vedligeholdt ud. <a href="/guide/klargoering-foer-salg/">Se tjeklisten før salg</a>.</li>
        <li><strong>Før aflevering af leasingbil</strong>, hvor fine ridser ellers kan koste. <a href="/guide/aflevering-af-leasingbil/">Læs om aflevering</a>.</li>
        <li><strong>Før en coating</strong>, så ridserne ikke bliver låst inde under laget. <a href="/guide/hvad-er-keramisk-coating/">Hvad er keramisk coating?</a></li>
      </ul>""",
        "faq": [
            ("Kan polering skade lakken?", "Udført af en professionel er det sikkert. Men polering fjerner en lille smule klarlak hver gang, så lakken kan ikke poleres uendeligt mange gange. Derfor bør man ikke polere oftere end nødvendigt."),
            ("Kan alle ridser poleres væk?", "Nej. En god tommelfingerregel er, at kan du mærke ridsen med neglen, går den for dybt til at blive helt væk. Den kan dog ofte gøres meget mindre synlig."),
            ("Hvor lang tid tager en polering?", "Det afhænger af bilens størrelse, lakkens stand og antal trin. En let polering kan klares på en dag, mens en polering i flere trin kan tage længere."),
        ],
        "cta": "Find en bilplejer tæt på dig, der kan se på din lak og polere bilen, så den skinner igen.",
    },
    {
        "slug": "hvad-er-ppf",
        "type": "forklaring",
        "kort": "Hvad er PPF (lakbeskyttelsesfilm)?",
        "titel": "Hvad er PPF? Lakbeskyttelsesfilm mod stenslag forklaret | FindBilplejere.dk",
        "beskrivelse": "Hvad er PPF (paint protection film), og hvordan beskytter den bilen mod stenslag og ridser? Forklaret enkelt med tegninger.",
        "h1": "Hvad er PPF (lakbeskyttelsesfilm)?",
        "intro": "PPF står for paint protection film, på dansk lakbeskyttelsesfilm. Det er en klar, tyk og sej plastfilm, der lægges på lakken og tager imod stenslag og ridser, så lakken under forbliver uskadt. Her er den enkle forklaring.",
        "brødtekst": """      <h2>PPF kort fortalt</h2>
      <ul>
        <li><strong>Hvad:</strong> en klar film af polyuretan, der limes på lakken. Den findes også i mat.</li>
        <li><strong>Hvad gør den:</strong> tager imod stenslag, ridser, fugleklatter og insekter.</li>
        <li><strong>Hvor sidder den:</strong> oftest på fronten: kofanger, motorhjelm, forskærme og spejle. Nogle får hele bilen dækket.</li>
        <li><strong>Hvor længe holder den:</strong> en god film holder typisk mange år og kan tages af igen uden at skade lakken.</li>
      </ul>

      <!--FIG:ppf-lag-->

      <h2>Sådan monterer en bilplejer PPF</h2>
      """ + trin([
            ("Vask og lakrens.", "Lakken skal være helt ren, ellers kan man se snavs under filmen."),
            ("Polering.", "Ridser og swirls fjernes, så lakken er pæn, før den bliver dækket."),
            ("Tilskæring.", "Filmen skæres til efter bilens model, ofte med en maskine, der skærer præcist."),
            ("Montering.", "Filmen lægges på med en glidevæske og presses på plads, så der ikke er bobler."),
            ("Kanter og hærdning.", "Kanterne foldes rundt, og filmen får tid til at sætte sig."),
        ]) + """

      <!--FIG:ppf-stenslag-->

      <h2>PPF eller keramisk coating?</h2>
      <p>De bliver ofte blandet sammen, men de gør noget forskelligt. En <a href="/guide/hvad-er-keramisk-coating/">keramisk coating</a> er et meget tyndt, hårdt lag, der giver glans og gør bilen nem at vaske, men den stopper ikke stenslag. PPF er tyk og sej og tager imod slagene. Mange vælger begge dele: PPF på fronten og coating på resten, eller coating oven på filmen.</p>

      <h2>Hvem har gavn af PPF?</h2>
      <ul>
        <li>Dig med en ny bil, der gerne vil holde fronten fri for stenslag.</li>
        <li>Dig, der kører meget på motorvej, hvor stenslag er hyppige.</li>
        <li>Dig med leasingbil, der vil undgå skader ved aflevering. <a href="/guide/aflevering-af-leasingbil/">Læs om aflevering af leasingbil</a>.</li>
      </ul>""",
        "faq": [
            ("Kan man se PPF på bilen?", "En god klar film monteret af en professionel er næsten usynlig. Kigger man meget tæt, kan man se kanterne, men de fleste opdager den ikke."),
            ("Hvad betyder selvhelende film?", "Mange film retter sig selv ud, når de bliver varme. Fine ridser og mærker i filmen forsvinder så af sig selv i solen eller med varmt vand."),
            ("Kan PPF tages af igen?", "Ja. En god film kan tages af uden at skade den originale lak, som har været beskyttet under den."),
        ],
        "cta": "Find en bilplejer tæt på dig, der monterer lakbeskyttelsesfilm og kan rådgive om, hvor den gør mest gavn.",
    },
    {
        "slug": "hvad-er-foliering-af-bil",
        "type": "forklaring",
        "kort": "Hvad er foliering af bil?",
        "titel": "Hvad er foliering af bil? Ny farve uden at male | FindBilplejere.dk",
        "beskrivelse": "Hvad er foliering af bil, og hvordan kan bilen skifte farve uden at blive malet? Forklaret enkelt med animerede tegninger.",
        "h1": "Hvad er foliering af bil?",
        "intro": "Foliering betyder, at bilen bliver dækket med en tynd vinylfolie. Folien kan give bilen en helt ny farve, en mat eller blank finish eller et firmalogo, uden at bilen bliver malet. Lakken under er beskyttet og kommer frem igen, når folien tages af.",
        "brødtekst": """      <h2>Foliering kort fortalt</h2>
      <ul>
        <li><strong>Hvad:</strong> en tynd vinylfolie med lim på bagsiden, der lægges på bilens lak.</li>
        <li><strong>Hvad kan den:</strong> skifte farve, give mat, blank eller metallic finish, sorte detaljer eller reklame for et firma.</li>
        <li><strong>Hvad er fordelen:</strong> det kan laves om. Folien kan tages af igen, og lakken under er beskyttet imens.</li>
        <li><strong>Hvor længe holder den:</strong> en god folie holder typisk flere år, alt efter kvalitet og hvordan bilen bliver passet.</li>
      </ul>

      <!--FIG:folie-lag-->

      <h2>Sådan folierer en bilplejer en bil</h2>
      """ + trin([
            ("Grundig rens.", "Bilen bliver vasket og lakrenset, så folien kan sidde ordentligt fast."),
            ("Afmontering.", "Ofte tages håndtag, lygter og lister af, så folien kan foldes pænt rundt om kanterne."),
            ("Påsætning.", "Folien lægges på panel for panel og strækkes med varme, så den følger bilens former."),
            ("Kanter og hjørner.", "Kanterne bliver skåret og foldet, så de ikke løfter sig."),
            ("Eftervarme.", "Folien varmes op til sidst, så den husker sin nye form og bliver siddende."),
        ]) + """

      <!--FIG:folie-skift-->

      <h2>Foliering eller lakering?</h2>
      <p>En lakering er permanent. Foliering kan laves om, og den beskytter den originale lak, som kan være vigtig for bilens værdi ved salg eller ved aflevering af en leasingbil. Til gengæld skal lakken under være i god stand, for folien kan ikke skjule store skader, rust eller afskallet lak.</p>

      <h2>Sådan passer du på en folieret bil</h2>
      <ul>
        <li>Håndvask med mild bilshampoo. Undgå børstevask og højtryk tæt på kanterne.</li>
        <li>Mat folie må ikke poleres eller vokses med almindelig voks. Brug produkter til mat finish.</li>
        <li>Fjern fugleklatter hurtigt, så de ikke sætter mærker i folien.</li>
      </ul>""",
        "faq": [
            ("Skader folie bilens lak?", "Nej, ikke når lakken er original og i god stand, og folien bliver sat på og taget af af en professionel. Lakken under er tværtimod beskyttet mod sol og småridser."),
            ("Kan man folie en leasingbil?", "Mange gør det, fordi folien kan tages af igen før aflevering. Spørg dit leasingselskab først, om de har regler for det."),
            ("Hvad er forskellen på folie og PPF?", "Folie er tynd og bruges mest til at ændre bilens udseende. PPF er en tyk, klar film, der bruges til at beskytte mod stenslag."),
        ],
        "cta": "Find en bilplejer tæt på dig, der folierer biler og kan vise dig farver og finish.",
    },
    {
        "slug": "hvad-er-lakrens",
        "type": "forklaring",
        "kort": "Hvad er lakrens (ler)?",
        "titel": "Hvad er lakrens? Sådan fjerner ler flyverust og tjære | FindBilplejere.dk",
        "beskrivelse": "Hvad er lakrens med ler (clay), og hvorfor er det vigtigt før polering og coating? Forklaret enkelt med en animeret tegning.",
        "h1": "Hvad er lakrens?",
        "intro": "Lakrens er en dyb rengøring af lakken, der fjerner de små partikler, en almindelig vask ikke kan få af. Det gøres med et særligt ler (på engelsk clay) og rensemidler. Bagefter føles lakken glat som glas, og den er klar til polering, voks eller coating.",
        "brødtekst": """      <h2>Lakrens kort fortalt</h2>
      <ul>
        <li><strong>Hvad fjerner det:</strong> flyverust, tjærepletter, harpiks fra træer og fint vejstøv, der har bidt sig fast i lakken.</li>
        <li><strong>Hvordan:</strong> med en lerklods eller en lerhandske, der glider over den våde lak, og evt. en jernfjerner, der opløser flyverust.</li>
        <li><strong>Hvorfor:</strong> så lakken er helt ren, før den bliver poleret eller beskyttet.</li>
      </ul>

      <!--FIG:lakrens-lag-->

      <h2>Sådan kan du mærke, om lakken trænger</h2>
      <p>Vask bilen, og læg en tynd plastikpose over hånden. Kør den let hen over lakken, fx på motorhjelmen. Føles lakken ru eller sandet gennem posen, sidder der partikler fast, og så trænger den til en lakrens. Lyse biler kan også have små brune prikker, som er flyverust.</p>

      <h2>Sådan foregår en lakrens hos en bilplejer</h2>
      """ + trin([
            ("Vask.", "Det løse snavs skal af først, så det ikke bliver gnedet rundt."),
            ("Jernfjerner.", "En væske opløser flyverust. Den skifter ofte farve til lilla, når den virker."),
            ("Tjærefjerner.", "Tjære- og harpikspletter opløses med et særligt middel."),
            ("Ler.", "Leret glides over lakken med glidevæske og samler de sidste partikler op."),
            ("Skyl og beskyt.", "Bilen skylles og tørres, og lakken er klar til polering eller beskyttelse."),
        ]) + """

      <h2>Hvorfor er lakrens vigtigt før polering og coating?</h2>
      <p>Bliver en bil poleret med partikler i lakken, kan de rives med rundt og lave nye ridser. Og en <a href="/guide/hvad-er-keramisk-coating/">keramisk coating</a> eller <a href="/guide/hvad-er-lakforsegling/">lakforsegling</a> binder bedst til en lak, der er helt ren. Derfor er lakrens næsten altid første skridt, når en bilplejer skal give lakken en grundig behandling. <a href="/guide/hvad-er-polering-af-bil/">Læs om polering</a>.</p>""",
        "faq": [
            ("Hvor tit skal bilen lakrenses?", "Det afhænger af, hvor bilen kører og står. For mange er en eller to gange om året nok, typisk før en polering eller en ny beskyttelse."),
            ("Kan lakrens ridse lakken?", "Udført rigtigt med rigeligt glidevæske er risikoen lille. Leret kan dog give meget fine mærker på blød lak, og derfor bliver lakken ofte poleret let bagefter."),
            ("Hvad er flyverust?", "Små jernpartikler, fx fra bremser og jernbaner, der lander på lakken og ruster. De ses som små brune prikker, især på lyse biler."),
        ],
        "cta": "Find en bilplejer tæt på dig, der kan lakrense bilen og gøre lakken glat igen.",
    },
    {
        "slug": "hvad-er-ozonbehandling",
        "type": "forklaring",
        "kort": "Hvad er ozonbehandling af bil?",
        "titel": "Hvad er ozonbehandling af bil? Sådan fjernes lugt | FindBilplejere.dk",
        "beskrivelse": "Hvad er ozonbehandling, og hvordan fjerner det røglugt, dyrelugt og mug i bilen? Forklaret enkelt med en animeret tegning.",
        "h1": "Hvad er ozonbehandling af bil?",
        "intro": "Ozonbehandling er en måde at fjerne dårlig lugt i bilen på. En ozonmaskine fylder den lukkede bil med ozon, der nedbryder lugten i luften, i stoffet og i ventilationen. Det bruges mod røg, dyr, mad, mug og andre lugte, der ikke går væk med en almindelig rengøring.",
        "brødtekst": """      <h2>Ozonbehandling kort fortalt</h2>
      <ul>
        <li><strong>Hvad er ozon:</strong> en særlig form for ilt (O3), som reagerer med de stoffer, der lugter, og nedbryder dem.</li>
        <li><strong>Hvad fjerner det:</strong> røglugt, dyrelugt, madlugt, mug og indelukket lugt. Det dræber også mange bakterier og skimmel.</li>
        <li><strong>Vigtigt:</strong> ozon er ikke sundt at indånde i høje mængder. Derfor må ingen være i bilen under behandlingen, og den bliver luftet grundigt ud bagefter.</li>
      </ul>

      <!--FIG:ozon-bil-->

      <h2>Sådan foregår en ozonbehandling hos en bilplejer</h2>
      """ + trin([
            ("Rengøring først.", "Kilden til lugten skal væk: bilen støvsuges, og sæder og tæpper renses."),
            ("Maskinen sættes ind.", "Ozonmaskinen placeres i bilen, og dørene lukkes."),
            ("Ventilationen kører.", "Ofte kører blæseren rundt, så ozonen også når ind i kanalerne."),
            ("Behandling.", "Maskinen kører i en periode, alt efter hvor slem lugten er."),
            ("Udluftning.", "Bilen luftes grundigt ud, før den er klar til at blive kørt i igen."),
        ]) + """

      <h2>Hvorfor ikke bare bruge en duftfrisker?</h2>
      <p>En duftfrisker dækker kun lugten. Ozon nedbryder de stoffer, der lugter, så lugten forsvinder i stedet for at blive skjult. Men ozon kan ikke fjerne selve kilden: sidder der gammel mad under sædet eller fugt i bunden, kommer lugten igen. Derfor starter en god bilplejer altid med en grundig <a href="/guide/rengoering-af-bil/">indvendig rengøring</a>.</p>

      <h2>Hvornår giver ozonbehandling mening?</h2>
      <ul>
        <li>Når du har købt en brugt bil, der lugter af røg eller dyr.</li>
        <li>Før salg, hvor en lugt kan skræmme købere væk. <a href="/guide/klargoering-foer-salg/">Se tjeklisten før salg</a>.</li>
        <li>Efter vandskade eller mug, når fugten er fjernet.</li>
        <li>Hvis aircondition eller blæser lugter muggent.</li>
      </ul>""",
        "faq": [
            ("Er ozonbehandling farligt?", "Ozon er ikke sundt at indånde i høje mængder, så ingen mennesker eller dyr må være i bilen under behandlingen. Når bilen er luftet ud, forsvinder ozonen, og bilen er sikker at køre i."),
            ("Kan ozon fjerne røglugt helt?", "Ozon fjerner det meste røglugt. Ved meget kraftig røglugt kan det kræve en grundig rens af loft, sæder og ventilation sammen med ozonen."),
            ("Hvor lang tid tager en ozonbehandling?", "Selve behandlingen tager typisk fra under en time til nogle timer, plus tid til udluftning. Rengøringen før tager ofte længere end selve ozonen."),
        ],
        "cta": "Find en bilplejer tæt på dig, der kan rense bilen indvendigt og fjerne lugten med ozon.",
    },
    {
        "slug": "hvad-er-solfilm",
        "type": "forklaring",
        "kort": "Hvad er solfilm til bil?",
        "titel": "Hvad er solfilm til bil? Sådan virker tonede ruder | FindBilplejere.dk",
        "beskrivelse": "Hvad er solfilm til bilen, hvordan holder den varme og UV-lys ude, og hvilke ruder må tones? Forklaret enkelt med tegninger.",
        "h1": "Hvad er solfilm til bil?",
        "intro": "Solfilm er en tynd, tonet film, der lægges på indersiden af bilens ruder. Den holder varme, blænding og UV-lys ude, gør bilen mere privat og beskytter sæder og plast mod at falme. Her er den enkle forklaring.",
        "brødtekst": """      <h2>Solfilm kort fortalt</h2>
      <ul>
        <li><strong>Hvad:</strong> en tynd film med lim, der monteres på indersiden af ruden.</li>
        <li><strong>Hvad gør den:</strong> holder en stor del af solens varme ude, fjerner næsten alt UV-lys og mindsker blænding.</li>
        <li><strong>Privatliv:</strong> det er sværere at se ind i bilen, så tasker og ting på bagsædet er mindre synlige.</li>
        <li><strong>Ekstra sikkerhed:</strong> går ruden i stykker, holder filmen ofte på glasskårene.</li>
      </ul>

      <!--FIG:solfilm-lag-->

      <h2>Hvilke ruder må tones?</h2>
      <p>Der er regler for, hvor mørke bilens ruder må være. Forruden og de forreste sideruder skal være lyse, så føreren kan se godt ud, og derfor lægges mørk solfilm typisk kun på bagruden og de bageste sideruder. En seriøs bilplejer kender reglerne og bruger godkendt film, så bilen kommer gennem synet.</p>

      <h2>Sådan monterer en bilplejer solfilm</h2>
      """ + trin([
            ("Rens af ruden.", "Ruden bliver gjort helt ren, så der ikke kommer støv eller fnug under filmen."),
            ("Tilskæring.", "Filmen skæres præcist til efter rudens form."),
            ("Formning.", "Filmen formes med varme, så den passer til buede ruder."),
            ("Montering.", "Filmen lægges på indersiden med en glidevæske og presses fri for vand og bobler."),
            ("Tørring.", "Filmen skal tørre et stykke tid. Imens skal ruderne helst ikke rulles ned."),
        ]) + """

      <!--FIG:solfilm-sol-->

      <h2>Hvorfor få solfilm på bilen?</h2>
      <ul>
        <li>Bilen bliver ikke så varm, når den holder i solen om sommeren.</li>
        <li>Børn på bagsædet får mindre sol og blænding.</li>
        <li>Sæder, læder og plast falmer og revner langsommere.</li>
        <li>Bilen ser mere stilren ud med ensartede, tonede ruder.</li>
      </ul>""",
        "faq": [
            ("Må jeg få solfilm på alle ruder?", "Nej. Forruden og de forreste sideruder skal være lyse af hensyn til udsynet. Mørk solfilm lægges typisk kun på bagruden og de bageste sideruder. Spørg bilplejeren, hvad der er lovligt på din bil."),
            ("Kan man se ud gennem solfilm om natten?", "Ja, fra indersiden kan man stadig se ud, men jo mørkere filmen er, jo mørkere ser det ud om aftenen. Derfor er det vigtigt at vælge en styrke, der passer til dig."),
            ("Kan solfilm tages af igen?", "Ja. En bilplejer kan fjerne filmen og limen igen uden at skade ruden. Vær forsigtig med bagruder med varmetråde, så det bør gøres af en professionel."),
        ],
        "cta": "Find en bilplejer tæt på dig, der monterer solfilm og kan rådgive om, hvad der er lovligt på din bil.",
    },
]
