def build_schedule(entries):
    #skapar en funktion som bygger ett schema.
    schedule = []
    #skapar en tom lista där alla tävlingar ska sparas.
    busy_athletes = set()
    #håller koll på vilka idrottare som redan är upptagna.
    busy_stations = set()
    #håller koll på vilka stationer som redan används.

    for athlete_id, name, discipline, record in entries:
        #går igenom alla idrottare och deras information.
        slot, station = find_slot(
            athlete_id, discipline, busy_athletes, busy_stations
        )
        #hittar en ledig tid (slot) och en ledig station (station) för varje idrottare.
