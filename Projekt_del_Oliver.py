# dictionary – lagrar information med nycklar och värden.
# tuple – samlar flera värden som inte kan ändras i tuplen.
# set() – skapar en mängd med unika värden.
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


def check_schedule(entries, schedule):

    # entries = ursprungliga anmälningar.
    # schedule = det skapade tävlingsschemat.

    # Skapar en dictionary av de ursprungliga anmälningarna.
    # Key: (deltagar-ID, gren), Value: (namn, rekord).
    expected = {(athlete_id, discipline): (name, record) for athlete_id, name, discipline, record in entries}

    # Håller reda på redan kontrollerade anmälningar.
    scheduled = set()

    # Håller reda på upptagna stationer per tidslucka.
    occupied_stations = set()

    # Håller reda på upptagna deltagare per tidslucka.
    occupied_athletes = set()

    # Går igenom varje bokning och delar upp tuplen i variabler.
    for slot, station, discipline, name, record, athlete_id in schedule:

        # Identifierar en deltagares anmälan till en viss gren.
        entry = (athlete_id, discipline)

        # Identifierar en station under en specifik tidslucka.
        station_slot = (slot, station)

        # Identifierar en deltagare under en specifik tidslucka.
        athlete_slot = (slot, athlete_id)

        # Kontrollerar att namn och rekord stämmer med anmälan
        # och att samma anmälan inte redan har schemalagts.
        if expected.get(entry) != (name, record) or entry in scheduled:
            raise ValueError(f"Felaktig eller dubbel anmälan i schemat: {entry}.")

        # Kontrollerar att tidsluckan är ett icke-negativt heltal
        # och att stationen är tillåten för tävlingsgrenen.
        if not isinstance(slot, int) or slot < 0 or station not in STATIONS[discipline]:
            raise ValueError(f"Ogiltig tidslucka eller station för {entry}.")

        # Kontrollerar om stationen är dubbelbokad.
        if station_slot in occupied_stations:
            raise ValueError(f"Stationen {station} är dubbelbokad i tidslucka {slot}.")

        # Kontrollerar om deltagaren är dubbelbokad.
        if athlete_slot in occupied_athletes:
            raise ValueError(
                f"Deltagare {athlete_id} är dubbelbokad i tidslucka {slot}."
            )

        # Sparar godkända bokningar efter samtliga kontroller.
        scheduled.add(entry)
        occupied_stations.add(station_slot)
        occupied_athletes.add(athlete_slot)

    # Kontrollerar att alla ursprungliga anmälningar finns i schemat.
    # Ligger utanför for-loopen eftersom hela schemat måste kontrolleras först.
    if scheduled != expected.keys():
        raise ValueError("Schemat saknar en eller flera anmälningar.")