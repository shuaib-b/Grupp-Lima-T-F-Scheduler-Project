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

        # Sparar den kontrollerade anmälan så att
        # eventuella dubbletter kan upptäckas.
        scheduled.add(entry)

        # Lägger till kombinationen av tidslucka och station
        # i mängden occupied_stations efter att kontrollerna
        # har godkänts.
        # Detta gör att programmet kan upptäcka om samma station
        # bokas igen under samma tidslucka.
        occupied_stations.add(station_slot)