#dictionary – lagrar information med nycklar och värden.
#tuple – samlar flera värden, exempelvis ID och tävlingsgren.
#set() – skapar en mängd som endast innehåller unika värden.
#.get() – hämtar ett värde från en dictionary.
#raise ValueError() – avbryter funktionen och ger ett felmeddelande.
#.add() – lägger till ett värde i en set.
#isinstance() – kontrollerar om ett värde tillhör en viss datatyp.
#int – datatyp för heltal.
#not – vänder på ett logiskt värde, exempelvis True till False.
#or – minst ett av villkoren måste vara sant.
#in – kontrollerar om ett värde finns i en samling.
#not in – kontrollerar om ett värde inte finns i en samling.
#.keys() – ger tillgång till alla nycklar i en dictionary.
#!= – kontrollerar om två värden eller samlingar inte är lika.


def check_schedule(entries, schedule):

    # Skapar en dictionary med alla ursprungliga anmälningar.
    # Nyckeln består av deltagarens ID och tävlingsgren.
    # Värdet består av deltagarens namn och rekord.
    expected = {(athlete_id, discipline): (name, record) for athlete_id, name, discipline, record in entries}

    # Skapar en tom set för att hålla reda på vilka
    # anmälningar som redan har kontrollerats.
    scheduled = set()

    # Skapar en tom set för att hålla reda på vilka
    # stationer som redan är upptagna under olika tidsluckor.
    occupied_stations = set()

    # Skapar en tom set för att hålla reda på vilka
    # deltagare som redan är upptagna under olika tidsluckor.
    # Detta används för att upptäcka dubbelbokade deltagare.
    occupied_athletes = set()

    # Går igenom varje rad i tävlingsschemat och
    # delar upp informationen i separata variabler.
    for slot, station, discipline, name, record, athlete_id in schedule:

        # Identifierar en specifik anmälan med hjälp
        # av deltagarens ID och tävlingsgren.
        entry = (athlete_id, discipline)

        # Skapar en tuple som innehåller tidsluckan och stationen.
        # Kombinationen gör det möjligt att kontrollera om en
        # station redan är upptagen under en specifik tidslucka.
        # Samma station får användas under olika tidsluckor.
        station_slot = (slot, station)

        # Skapar en tuple som innehåller tidsluckan och deltagarens ID.
        # Kombinationen gör det möjligt att kontrollera om deltagaren
        # redan är schemalagd under samma tidslucka.
        # En deltagare får tävla i flera grenar, men inte samtidigt.
        athlete_slot = (slot, athlete_id)

        # Kontrollerar att namn och rekord stämmer med
        # den ursprungliga anmälan och att anmälan
        # inte redan förekommer i schemat.
        if expected.get(entry) != (name, record) or entry in scheduled:
            raise ValueError(f"Felaktig eller dubbel anmälan i schemat: {entry}.")

        # Kontrollerar att tidsluckan är ett heltal och inte
        # har ett negativt värde samt att stationen är tillåten
        # för den aktuella tävlingsgrenen.
        # STATIONS[discipline] hämtar de tillåtna stationerna
        # för den specifika tävlingsgrenen.
        # Om minst ett av villkoren är sant avbryts funktionen
        # och ett felmeddelande genereras.
        if not isinstance(slot, int) or slot < 0 or station not in STATIONS[discipline]:
            raise ValueError(f"Ogiltig tidslucka eller station för {entry}.")

        # Kontrollerar om kombinationen av tidslucka och station
        # redan finns i mängden occupied_stations.
        # Om kombinationen redan finns innebär det att stationen
        # är dubbelbokad under samma tidslucka.
        # Funktionen avbryts då och ett felmeddelande genereras.
        if station_slot in occupied_stations:
            raise ValueError(f"Stationen {station} är dubbelbokad i tidslucka {slot}.")

        # Kontrollerar om kombinationen av tidslucka och deltagar-ID
        # redan finns i mängden occupied_athletes.
        # Om kombinationen redan finns innebär det att deltagaren
        # är dubbelbokad och ska tävla i två grenar samtidigt.
        # Funktionen avbryts då och ett felmeddelande genereras.
        if athlete_slot in occupied_athletes:
            raise ValueError(
                f"Deltagare {athlete_id} är dubbelbokad i tidslucka {slot}."
            )

        # Sparar den kontrollerade anmälan så att
        # eventuella dubbletter kan upptäckas.
        scheduled.add(entry)

        # Lägger till kombinationen av tidslucka och station
        # i mängden occupied_stations efter att kontrollerna
        # har godkänts.
        # Detta gör att programmet kan upptäcka om samma station
        # bokas igen under samma tidslucka.
        occupied_stations.add(station_slot)

        # Lägger till kombinationen av tidslucka och deltagar-ID
        # i mängden occupied_athletes efter att kontrollerna
        # har godkänts.
        # Detta gör att programmet kan upptäcka om deltagaren
        # bokas igen under samma tidslucka.
        occupied_athletes.add(athlete_slot)

    # Jämför alla schemalagda anmälningar med de ursprungliga
    # anmälningarna som finns i dictionaryn expected.
    # expected.keys() ger tillgång till alla ursprungliga anmälningars nycklar.
    # Om samlingarna inte är lika saknas minst en anmälan.
    # Kontrollen ligger utanför for-loopen eftersom hela schemat
    # måste kontrolleras innan vi kan avgöra om något saknas.
    if scheduled != expected.keys():
        raise ValueError("Schemat saknar en eller flera anmälningar.")