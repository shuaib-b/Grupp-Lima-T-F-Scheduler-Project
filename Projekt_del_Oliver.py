#dictionary – lagrar information med nycklar och värden.
#tuple – samlar flera värden, exempelvis ID och tävlingsgren.
#set() – skapar en mängd som endast innehåller unika värden.
#.get() – hämtar ett värde från en dictionary.
#raise ValueError() – avbryter funktionen och ger ett felmeddelande.
#.add() – lägger till ett värde i en set.



def check_schedule(entries, schedule):

    # Skapar en dictionary med alla ursprungliga anmälningar.
    # Nyckeln består av deltagarens ID och tävlingsgren.
    # Värdet består av deltagarens namn och rekord.
    expected = {(athlete_id, discipline): (name, record) for athlete_id, name, discipline, record in entries}

    # Skapar en tom set för att hålla reda på vilka
    # anmälningar som redan har kontrollerats.
    scheduled = set()

    # Går igenom varje rad i tävlingsschemat och
    # delar upp informationen i separata variabler.
    for slot, station, discipline, name, record, athlete_id in schedule:

        # Identifierar en specifik anmälan med hjälp
        # av deltagarens ID och tävlingsgren.
        entry = (athlete_id, discipline)

        # Kontrollerar att namn och rekord stämmer med
        # den ursprungliga anmälan och att anmälan
        # inte redan förekommer i schemat.
        if expected.get(entry) != (name, record) or entry in scheduled:
            raise ValueError(f"Felaktig eller dubbel anmälan i schemat: {entry}.")

        # Sparar den kontrollerade anmälan så att
        # eventuella dubbletter kan upptäckas.
        scheduled.add(entry)


