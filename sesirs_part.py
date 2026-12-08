# find_slot hittar den tidigaste tiden då både deltagaren
# och en station för grenen är lediga.
# athlete_id är deltagarens unika nummer.
# discipline är grenen som ska bokas, till exempel "TJ" för tresteg.
# busy_athletes och busy_stations innehåller bokningarna som redan finns.
def find_slot(athlete_id, discipline, busy_athletes, busy_stations):
    # slot är numret på tidsluckan vi testar just nu.
    # Varje ny sökning börjar på 0 så att vi provar den tidigaste tiden först.
    slot = 0

    # Den här loopen provar en tidslucka i taget tills vi hittar en plats.
    while True:
        # Paret (0, 3) betyder att deltagare 3 är bokad i tidslucka 0.
        # Om paret för den aktuella deltagaren saknas är deltagaren ledig.
        if (slot, athlete_id) not in busy_athletes:
            # STATIONS[discipline] hämtar stationerna som grenen får använda.
            # För tresteg provar vi LJ1 och sedan LJ2 i samma tidslucka.
            for station in STATIONS[discipline]:
                # Paret (0, "LJ1") betyder att LJ1 är bokad i tidslucka 0.
                # Om paret för den aktuella stationen saknas är stationen ledig.
                if (slot, station) not in busy_stations:
                    # Nu är både deltagaren och stationen lediga.
                    # Vi skickar tillbaka båda värdena, till exempel (0, "LJ2").
                    # return avslutar funktionen. build_schedule sparar bokningen.
                    return slot, station

        # Hit kommer vi om deltagaren är upptagen eller alla stationer är upptagna.
        # slot += 1 betyder att vi går vidare en tidslucka, till exempel från 0 till 1.
        slot += 1