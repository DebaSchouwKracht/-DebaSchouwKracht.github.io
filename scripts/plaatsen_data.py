# -*- coding: utf-8 -*-
"""Unique Dutch copy for city landing pages. Plain text only."""

PROVINCE_BLURBS = {
    "Noord-Brabant": "Dit is de provincie waar Deba Schouwkracht vandaan komt. Eindhoven is de standplaats. De andere Brabantse pagina's gaan over steden waar we ook veegbeurten doen, van Bergen op Zoom tot Oss.",
    "Limburg": "Venlo, Roermond, Weert, Sittard-Geleen en Maastricht hebben elk een pagina. Kleinere dorpen langs de Maas of in de Mijnstreek vraagt u aan met uw postcode. Er is geen Limburgse vestiging.",
    "Gelderland": "Nijmegen, Arnhem en de Veluwe-plaatsen Apeldoorn, Ede en Nijkerk. De rit vertrekt vanuit Eindhoven. Hoe het bedrag uitvalt, hoort u voordat u een dag vastlegt.",
    "Utrecht": "De stad Utrecht en Amersfoort. Omliggende dorpen staan niet allemaal apart; die noemt u in hetzelfde WhatsApp-bericht als de postcode.",
    "Zuid-Holland": "Rotterdam, Den Haag en Dordrecht. In deze steden heeft lang niet elke woning een eigen rookkanaal. Op de pagina's leest u wanneer een afspraak wel zin heeft.",
    "Noord-Holland": "Amsterdam en Haarlem. Oude wijken hebben vaak schoorstenen. Veel nieuwere flats niet. Dat verschil staat op de pagina, zodat u niet voor niets een aanvraag doet.",
    "Overijssel": "Zwolle is de Overijsselse pagina. Dorpen langs de IJssel vraagt u aan met plaatsnaam en postcode. Ook dan reizen wij vanuit Eindhoven.",
    "Groningen": "De stad Groningen ligt een flink eind van Eindhoven. Daarom bevestigen wij het bedrag altijd eerst. Een lokaal kantoor is er niet.",
    "Friesland": "Leeuwarden is de Friese pagina. De reis vanuit Brabant is lang. U krijgt het tarief te horen voordat er een moment in de agenda staat.",
}

CITIES = []


def add(**kwargs):
    CITIES.append(kwargs)


add(
    slug="eindhoven",
    name="Eindhoven",
    province="Noord-Brabant",
    photo="rvs",
    meta="Schoorsteenveger in Eindhoven, de standplaats van Deba Schouwkracht. Veegbeurten in de wijken en dorpen eromheen, met veegbewijs. Het bedrag bevestigen wij vooraf via WhatsApp.",
    near=["veldhoven", "best", "geldrop", "helmond"],
    lead="Eindhoven is de standplaats. Vanuit deze stad vertrekken de veegbeurten, ook als uw adres een dorp verderop ligt. U komt niet naar een kantoor: u stuurt postcode en huisnummer, en u hoort terug welk bedrag en welk moment mogelijk zijn.",
    sections=[
        ("Wijken met oude kanalen en nieuwe kachels", [
            "De stad groeide hard in de twintigste eeuw. In Stratum, Gestel en delen van Strijp en Tongelre staan veel huizen uit het interbellum en de vroege wederopbouw. Daar komen nog gemetselde schoorstenen voor, soms bij een open haard die opnieuw wordt gestookt. Meerhoven en stukken van Woensel zijn jonger. Daar ziet u vaker een houtkachel of een rvs pijp. Een galerijflat zonder eigen kanaal heeft geen veegbeurt nodig. Een tussenwoning met kachel wel. Zet daarom in uw bericht wat voor toestel u heeft.",
        ]),
        ("Ook de dorpen om de stad", [
            "Veldhoven, Waalre, Geldrop, Nuenen, Son en Breugel en Best liggen tegen Eindhoven aan. Een deel heeft een eigen pagina. Kleinere namen, zoals Aalst of Nederwetten, niet. Die vraagt u gewoon aan met de plaatsnaam erbij. Er is nergens een tweede werkplaats. Iedere rit begint in Eindhoven, ook als het kanaal om de hoek zit.",
        ]),
        ("Bewijs voor de verzekering, geen keuring", [
            "Na het vegen ontvangt u een veegbewijs. Verzekeraars vragen dat vaak, omdat een jaarlijkse veegbeurt in veel polissen voorkomt. Het papier toont dat het kanaal geveegd is. Het keurt de haard of de kachel niet, en het belooft niet dat de hele installatie veilig is. Ligt een adres verder van de standplaats, dan kan het tarief € 110 per rookkanaal worden. Wij leggen dat niet per wijk vast. U leest het bedrag in het gesprek, voordat u ja zegt.",
        ]),
        ("Camera erbij, of alleen vegen", [
            "Rook in de kamer, of twijfel over de binnenkant van het kanaal, is een reden om een camera-inspectie apart te vragen. Het vegen zelf blijft de gewone afspraak. Bellen kan op 06 59 01 25 04. Op de homepage staat ook een woningcheck: die toont een luchtfoto en openbare gegevens van het gebouw. Die check zegt niets over roet of scheuren in het kanaal.",
        ]),
    ],
    faqs=[
        ("Hoe vraag ik een veegbeurt in Eindhoven aan?", "Stuur postcode, huisnummer en het type toestel via WhatsApp of bel 06 59 01 25 04. U krijgt een bedrag en een mogelijk moment terug. Pas daarna staat de afspraak."),
        ("Is een veegbewijs hetzelfde als een keuring?", "Nee. Het bewijs hoort bij de uitgevoerde veegbeurt. Verzekeraars vragen zo'n bewijs vaak bij een jaarlijkse beurt. De installatie zelf wordt er niet mee goedgekeurd."),
        ("Doen jullie ook Nuenen en Waalre?", "Ja. Die dorpen hebben hier geen eigen pagina. Zet de plaatsnaam bij uw postcode, dan kunnen wij de rit beoordelen."),
        ("Heeft een woning in Meerhoven altijd een rookkanaal?", "Nee. Nieuwere huizen en appartementen hebben er lang niet altijd een. Alleen een bestaand kanaal vegen wij."),
    ],
    near_intro="Deze vier plaatsen liggen zo dicht bij de standplaats dat aanvragen vaak uit dezelfde hoek komen.",
)

from plaatsen_extra import EXTRA as EXTRA_A
from plaatsen_extra2 import EXTRA as EXTRA_B
from plaatsen_extra3 import EXTRA as EXTRA_C

CITIES.extend(EXTRA_A)
CITIES.extend(EXTRA_B)
CITIES.extend(EXTRA_C)

from plaatsen_polish import polish

polish(CITIES)
