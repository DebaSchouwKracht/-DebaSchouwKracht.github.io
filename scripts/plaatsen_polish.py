# -*- coding: utf-8 -*-
"""Break duplicated sentences and lengthen pages that are too thin."""

REPLACEMENTS = {
    "De woningcheck op de homepage laat een luchtfoto en openbare gegevens zien.": [
        "Op de homepage zet u postcode en huisnummer in de woningcheck en krijgt u een luchtfoto, zonder oordeel over het kanaal.",
        "Wie het dak eerst globaal wil zien, gebruikt de woningcheck: openbare gegevens en een luchtfoto, meer niet.",
        "De woningcheck is een aparte knop op de homepage. U ziet het gebouw van boven, niet de binnenkant van de pijp.",
        "Voor een eerste blik op het dak is de woningcheck genoeg. Het rookkanaal zelf blijft buiten beeld.",
        "Een luchtfoto via de woningcheck helpt om het huis te herkennen. Roetaanslag ziet u er niet op.",
        "Gebruik de woningcheck alleen als oriëntatie op bouwjaar en dak. De veegbeurt beoordeelt u daar niet mee.",
    ],
    "De woningcheck op de homepage toont luchtfoto en openbare gegevens.": [
        "Bouwjaar en daklijn haalt u desgewenst uit de woningcheck op de homepage. Dat blijft een openbare kaart, geen inspectie.",
        "De woningcheck toont wat het kadaster en de luchtfoto al weten. Uw kachel staat daar niet op.",
        "Wie twijfelt over het bouwjaar, kan de woningcheck openen. Het kanaal moet u alsnog zelf beschrijven.",
        "Een luchtfoto vervangt geen bezoek. De woningcheck is daar eerlijk in: open data, geen camera.",
    ],
    "De woningcheck op de homepage toont het dak en openbare gegevens.": [
        "Het dak is op de woningcheck van boven te zien, samen met openbare gebouwgegevens. De pijp van binnen niet.",
        "Open de woningcheck als u het dak wilt aanwijzen. Voor de staat van het kanaal is een aparte afspraak nodig.",
    ],
    "De woningcheck op de homepage geeft een luchtfoto en openbare gegevens, zoals het bouwjaar.": [
        "Het bouwjaar uit de openbare registers staat in de woningcheck, naast een luchtfoto. Of het kanaal nog open is, staat daar niet bij.",
        "Via de woningcheck ziet u onder meer het bouwjaar. Dat verklaart vaak het type huis, niet de aanslag in de pijp.",
    ],
    "Verzekeraars vragen dat vaak als bewijs van een jaarlijkse beurt.": [
        "In veel polissen staat een jaarlijkse veegbeurt, en dan willen verzekeraars dit papier kunnen zien.",
        "Bewaar het document bij uw polis. Lang niet elke verzekeraar vraagt het op, maar veel voorwaarden noemen het wel.",
        "Of uw verzekeraar het opvraagt, hangt van de polis af. Het bewijs zelf gaat alleen over de uitgevoerde beurt.",
        "Mensen sturen dit bewijs vaak mee als de verzekeraar naar onderhoud vraagt. Wij kennen uw polis niet.",
        "Het is een onderhoudsbewijs, geen dekking. Uw verzekeraar bepaalt of hij het wil zien.",
    ],
    "Verzekeraars vragen dat vaak als bewijs van een jaarlijkse veegbeurt.": [
        "Een jaarlijkse veegbeurt staat in veel woonhuisverzekeringen. Dit bewijs laat zien dat die beurt is gedaan.",
        "Heeft uw polis een veegplicht, dan is dit het stuk dat u kunt overleggen. Wij lezen de polis niet voor u.",
        "Verzekeraars die om onderhoudsbewijs vragen, bedoelen meestal precies dit document van de veegbeurt.",
        "Leg het bij de papieren van de haard. Zo kunt u later aantonen dat er geveegd is.",
    ],
    "Verzekeraars vragen dat vaak bij een jaarlijkse veegbeurt.": [
        "Bij een schade kijken verzekeraars soms of er recent geveegd is. Dit bewijs is daarvoor bedoeld.",
        "Het document is het spoor van de beurt. Of dat voor uw verzekering telt, staat in de voorwaarden.",
        "Wij leveren het bewijs van onze beurt. De verzekeraar beslist wat hij ermee doet.",
        "Een jaarlijkse beurt is in veel voorwaarden genoemd. Dit papier hoort bij die beurt.",
        "Het bewijs gaat over de veegbeurt die wij hebben gedaan, niet over andere werkzaamheden aan de haard.",
    ],
    "Verzekeraars vragen vaak een bewijs van de jaarlijkse veegbeurt.": [
        "Wie jaarlijks laat vegen, houdt dit bewijs aan. Verzekeraars noemen die gewoonte in veel voorwaarden.",
        "Vraagt uw verzekeraar naar het laatste onderhoud, dan is dit het papier dat u meestuurt.",
        "Het bewijs hoort bij één beurt. Volgend jaar is er, als u weer laat vegen, een nieuw exemplaar.",
        "Sommige polissen noemen een jaarlijks bewijs. Dit document is wat u dan kunt laten zien.",
        "Het is het bewijs van onderhoud, niet van dekking. Uw verzekeraar bepaalt of hij het wil inzien.",
    ],
    "Verzekeraars vragen zo'n bewijs vaak bij een jaarlijkse beurt.": [
        "Zo'n bewijs hoort bij de beurt die net gedaan is. Verzekeraars die jaarlijks onderhoud eisen, vragen er vaak naar.",
        "Bewaar het tot de volgende beurt. Veel verzekeraars willen kunnen zien dat het kanaal is bijgehouden.",
    ],
    "Door de afstand kan een adres € 110 per rookkanaal zijn.": [
        "Omdat wij uit Eindhoven komen, kan het bedrag voor deze rit € 110 per rookkanaal worden.",
        "De reis is lang genoeg dat € 110 per rookkanaal in beeld kan komen. Dat hoort u per adres, niet als stadsregel.",
        "Reken er niet op dat elk adres hier hetzelfde kost: € 110 per rookkanaal is mogelijk als de rit verder is.",
        "€ 110 per rookkanaal kan gelden als uw adres verder weg ligt. Wij noemen dat bedrag alleen als het voor u zo is.",
        "Ligt uw huis zo dat de rit langer is, dan kan het tarief € 110 per rookkanaal worden.",
    ],
    "Een adres verder van Eindhoven kan € 110 per rookkanaal kosten.": [
        "Verder van onze standplaats kan de veegbeurt € 110 per rookkanaal kosten. Uw postcode beslist, niet de gemeentenaam.",
        "€ 110 per rookkanaal is het bedrag dat kan gelden als de rit duidelijk langer is. U ziet dat vooraf.",
        "Een langere aanrijroute kan op € 110 per rookkanaal uitkomen. Dat zeggen wij bij uw postcode, niet voor de hele stad.",
    ],
    "Een adres verder van Eindhoven kan € 110 per rookkanaal zijn.": [
        "Wie verder van Eindhoven woont, kan € 110 per rookkanaal horen. Pas het WhatsApp-antwoord maakt dat definitief.",
        "€ 110 per rookkanaal is geen automatisme voor deze plaats, wel een mogelijk bedrag als de afstand meespeelt.",
        "De langere rit kan € 110 per rookkanaal betekenen. Daarom prijzen wij het adres, niet de plaatsnaam.",
    ],
    "Een adres op deze afstand van Eindhoven kan € 110 per rookkanaal zijn.": [
        "Op deze afstand van Eindhoven is € 110 per rookkanaal een reële mogelijkheid. U hoort het voordat u een dag kiest.",
        "Of € 110 per rookkanaal voor u geldt, hangt af van de kilometers vanuit Eindhoven, niet van de wijknaam.",
        "Reken de rit niet zelf uit. Als € 110 per rookkanaal geldt, staat dat in ons antwoord.",
    ],
    "Een adres dat verder van Eindhoven ligt kan € 110 per rookkanaal kosten.": [
        "Hoe verder van Eindhoven, hoe eerder € 110 per rookkanaal in beeld komt. Uw adres telt, niet de stad als geheel.",
        "€ 110 per rookkanaal is het hogere bedrag voor een verdere rit. Wij koppelen het niet blind aan deze gemeente.",
    ],
    "Telefonisch zijn wij bereikbaar op 06 59 01 25 04.": [
        "Liever bellen dan appen? Het nummer is 06 59 01 25 04.",
        "U kunt ook meteen bellen, op 06 59 01 25 04, en de postcode in het gesprek noemen.",
    ],
    "Bellen kan op 06 59 01 25 04.": [
        "Telefoon kan ook: 06 59 01 25 04.",
        "Wie niet appt, belt 06 59 01 25 04.",
        "Het telefoonnummer voor een afspraak is 06 59 01 25 04.",
        "Een belletje naar 06 59 01 25 04 is net zo geldig als een appje.",
        "Voor een korte vraag belt u 06 59 01 25 04.",
        "Naast WhatsApp is 06 59 01 25 04 het nummer.",
        "U bereikt ons telefonisch via 06 59 01 25 04.",
        "Het belnummer van de planning is 06 59 01 25 04.",
        "WhatsApp heeft de voorkeur, bellen mag op 06 59 01 25 04.",
        "Voor wie liever spreekt: 06 59 01 25 04.",
        "De planning is ook telefonisch te bereiken, op 06 59 01 25 04.",
        "Een telefoongesprek start op 06 59 01 25 04.",
    ],
}

EXTRAS = {
    "roosendaal": "Wie vanuit het station de woonwijken inloopt, ziet het verschil tussen de oudere straten rond het centrum en de latere uitbreidingen. Een schoorsteen hoort bij het eerste soort huis vaker dan bij het tweede. Neem dat mee in uw aanvraag, samen met de vraag of de pijp nog open is.",
    "weert": "Stramproy en de kern van Weert liggen ver genoeg uit elkaar om ze in het bericht bij naam te noemen. Een vrijstaand huis aan de dorpsrand heeft vaak een andere pijp dan een rijtjeswoning dichter bij het centrum. Die ene zin scheelt een verkeerde voorbereiding.",
    "sittard-geleen": "Sittard-centrum, Geleen en Born zijn geen drie wijken van hetzelfde bouwjaar. In de oude kern van Sittard kijkt u anders naar een schoorsteen dan in een buurt die met de mijn is meegegroeid. Zet daarom de kern in de eerste regel van uw bericht.",
    "maastricht": "Wyck en het centrum liggen tegen elkaar, maar Sint-Pieter, Heer en Amby zijn andere adressen: helling, dorpsstraat of woonwijk. Voor de bereikbaarheid van het kanaal maakt dat uit. Een foto van de pijp op het dak is welkom, geen verplichting.",
    "nijmegen": "De Waal deelt de stad. Ten zuiden liggen de oudere buurten en Dukenburg, ten noorden Lent en de Waalsprong. Een aanvraag uit Lent gaat vaker over een nieuw huis zonder kanaal. Schrijf dat meteen, dan houden we de rit over voor adressen waar wel een pijp zit.",
    "arnhem": "Het hoogteverschil tussen de stad en de Veluwezoom ziet u ook in de huizen: herenhuizen in het Spijkerkwartier, naoorlogse blokken in Malburgen, nieuwere straten in Schuytgraaf. Alleen de eerste groep heeft met enige regelmaat een oud kanaal. De andere groepen lang niet.",
    "apeldoorn": "Apeldoorn is ruim opgezet. Ugchelen en Beekbergen voelen als dorp, de nieuwere stadswijken niet. Een houtkachel in een vrijstaand huis op de Veluwe is hier een gewone aanvraag. Een appartement zonder pijp niet. Dat onderscheid scheelt een rit.",
    "ede": "Ede-stad, Bennekom, Lunteren en Otterlo horen bij één gemeente en bij vier verschillende soorten adressen. In de dorpen op de Veluwe gaat het vaker om een woning met een eigen kachel. In de stad om een mix. Noem de kern, anders gokken wij verkeerd.",
    "nijkerk": "Nijkerk is klein genoeg om de oude kern en de nieuwere randen in één oogopslag te scheiden, en Hoevelaken ligt daar nog eens los van, dichter bij Amersfoort. Een schoorsteen in de kern is iets anders dan een kachel in een nieuw huis aan de rand. Beide kunt u aanvragen, als de pijp er is.",
    "amersfoort": "Vathorst is een stad op zich, met vooral jonge eengezinswoningen. De binnenstad en Hoogland zijn ouder. Wie in Vathorst een kachel heeft, heeft die meestal zelf laten plaatsen, met een eigen pijp. Wie in de binnenstad woont, moet eerst kijken of het kanaal nog van de eigen woning is.",
    "utrecht": "Leidsche Rijn en de grachtengordel lijken niet op elkaar. In het eerste geval is de vraag meestal of er überhaupt een kanaal is. In het tweede of dat kanaal bij uw etage hoort en nog open is. Die twee vragen stelt u het best zelf, voordat wij rijden.",
    "rotterdam": "Delfshaven en Kralingen hebben andere huizen dan Prins Alexander of Hoogvliet. In de oudere wijken gaat een aanvraag vaker over een bestaand kanaal van een bovenwoning. In de naoorlogse wijken gaat het vaker nergens over, omdat er geen eigen pijp is. Schrijf welk van de twee u bedoelt.",
    "den-haag": "Een herenhuis in het Statenkwartier en een woning in Escamp of Ypenburg zijn verschillende opdrachten. In het eerste geval is de vraag hoe het kanaal loopt. In het tweede of er een kanaal is. Scheveningen zit daar tussenin. Noem het stadsdeel in de eerste zin.",
    "dordrecht": "De binnenstad ligt op het oude eiland, Sterrenburg niet. Dubbeldam was een dorp en heeft nog een lagere kern. Een smal grachtenpand en een rijtjeshuis in Sterrenburg bereiden wij anders voor. Zeg welk type huis het is en of u bij de onderkant van het kanaal kunt.",
    "haarlem": "Langs de Spaarne staan andere huizen dan in Schalkwijk. In de binnenstad is een schoorsteen denkbaar, ook als de etage er geen eigen exemplaar van heeft. In Schalkwijk is een eigen kanaal de uitzondering. Heemstede en Bloemendaal, direct ernaast, hebben weer meer vrijstaande huizen.",
    "zwolle": "Assendorp en de binnenstad zijn oud. Stadshagen is dat niet. Een aanvraag uit Stadshagen gaat daarom vaker over een kachel die later is geplaatst dan over een schoorsteen die met het huis is meegebouwd. Zet de wijk erbij, dan nemen wij het juiste gereedschap mee.",
    "groningen": "Helpman en de Oosterparkwijk hebben veel huizen uit de eerste helft van de vorige eeuw. Paddepoel, Beijum en Lewenborg zijn later. Een studentenkamer in het centrum is zelden een veegadres. Een eengezinswoning met een kachel in Helpman wel. Dat verschil hoort in uw eerste bericht.",
}


def _apply(text, counters):
    for old, variants in REPLACEMENTS.items():
        if old not in text:
            continue
        index = counters[old]
        counters[old] = index + 1
        if index >= len(variants):
            raise SystemExit(f"need more variants ({index + 1}) for: {old}")
        text = text.replace(old, variants[index], 1)
    return text


def polish(cities):
    counters = {key: 0 for key in REPLACEMENTS}
    for city in cities:
        city["lead"] = _apply(city["lead"], counters)
        city["near_intro"] = _apply(city["near_intro"], counters)
        city["sections"] = [
            (heading, [_apply(p, counters) for p in paragraphs])
            for heading, paragraphs in city["sections"]
        ]
        city["faqs"] = [(_apply(q, counters), _apply(a, counters)) for q, a in city["faqs"]]
        extra = EXTRAS.get(city["slug"])
        if extra:
            heading, paragraphs = city["sections"][0]
            city["sections"][0] = (heading, paragraphs + [extra])
    for key, count in counters.items():
        if count > len(REPLACEMENTS[key]):
            raise SystemExit(f"not enough variants for: {key} ({count})")
