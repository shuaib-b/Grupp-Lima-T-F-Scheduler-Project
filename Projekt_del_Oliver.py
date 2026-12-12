# dictionary – lagrar information med nycklar och värden.
# tuple – samlar flera värden som inte kan ändras i tuplen.
# set() – skapar en mängd med unika värden, tillåter inte dubbletter. Har ej index
# .get() – hämtar värdet som tillhör en nyckel.
# raise ValueError() – utlöser ett fel vid ogiltiga värden.
# .add() – lägger till ett värde i en set.
# isinstance() – kontrollerar ett värdes datatyp.
# int – heltal.
# not – vänder True till False och tvärtom.
# or – minst ett villkor måste vara sant.
# in – kontrollerar om ett värde finns i en samling.
# not in – kontrollerar om ett värde saknas i en samling.
# .keys() – ger tillgång till alla nycklar i en dictionary.
# != – inte lika med.



# entries = ursprungliga anmälningar. information om vilka deltagare som 
# har anmält sig och vilka grenar de vill tävla i. Innan schemat skapas.

# schedule = det skapade tävlingsschemat.
def check_schedule(entries, schedule):

    # Skapar en dictionary av de ursprungliga anmälningarna.
    # Key: (deltagar-ID, gren), Value: (namn, rekord).
    expected = {(athlete_id, discipline): (name, record) for athlete_id, name, discipline, record in entries}

    # set() – skapar en mängd med unika värden, tillåter inte dubbletter. Har ej index
    # tom mängd skapas med x = set()
    scheduled = set() # Redan kontrollerade och godkända anmälningar.
    occupied_stations = set() # Upptagna stationer per tidslucka.
    occupied_athletes = set() # Upptagna deltagare per tidslucka.

    # Går igenom varje bokning i schedule och delar upp tuplen i variabler.
    # slot/tidslucka
    for slot, station, discipline, name, record, athlete_id in schedule:

        entry = (athlete_id, discipline) # Identifierar en deltagares anmälan till en viss gren.
        station_slot = (slot, station) # Kombination av tidslucka och station för att hitta stationskrockar.
        athlete_slot = (slot, athlete_id) # Kombination av tidslucka och deltagar-ID för att hitta deltagarkrockar.

        # expected.get(entry) hämtar namn och rekord från dictionaryn expected
        # med hjälp av nyckeln entry och jämför med (name, record) från schedule.
        # Om nyckeln saknas returnerar .get() värdet None.
        # entry in scheduled kontrollerar om anmälan redan har godkänts tidigare.
        # Om minst ett av villkoren är sant utlöses ett ValueError.
        if expected.get(entry) != (name, record) or entry in scheduled:
            raise ValueError(f"Felaktig eller dubbel anmälan i schemat: {entry}.")

        # not isinstance(slot, int) kontrollerar om tidsluckan inte är ett heltal.
        # slot < 0 kontrollerar om tidsluckan är negativ.
        # station not in STATIONS[discipline] kontrollerar om stationen
        # saknas bland grenens tillåtna stationer i Shuaibs dictionary STATIONS.
        if not isinstance(slot, int) or slot < 0 or station not in STATIONS[discipline]:
            raise ValueError(f"Ogiltig tidslucka eller station för {entry}.")

        # Kontrollerar om tuplen station_slot (tidslucka, station)
        # redan finns i occupied_stations. Om den finns är stationen dubbelbokad.
        if station_slot in occupied_stations:
            raise ValueError(f"Stationen {station} är dubbelbokad i tidslucka {slot}.")

        # Kontrollerar om tuplen athlete_slot (tidslucka, deltagar-ID)
        # redan finns i occupied_athletes. Om den finns är deltagaren dubbelbokad.
        if athlete_slot in occupied_athletes:
            raise ValueError(f"Deltagare {athlete_id} är dubbelbokad i tidslucka {slot}.")

        # Sparar bokningen i respektive set efter att alla kontroller godkänts.
        scheduled.add(entry)
        occupied_stations.add(station_slot)
        occupied_athletes.add(athlete_slot)

    # expected.keys() ger tillgång till alla nycklar i dictionaryn expected.
    # Jämför godkända anmälningar i scheduled med de ursprungliga anmälningarnas nycklar.
    # Om samlingarna inte är lika saknas minst en anmälan.
    # Kontrollen ligger utanför for-loopen eftersom hela schemat måste kontrolleras först.
    if scheduled != expected.keys():
        raise ValueError("Schemat saknar en eller flera anmälningar.")