# find_slot betyder "hitta en tidslucka".
# athlete_id är numret på deltagaren vi vill boka.
# discipline är grenen deltagaren ska göra, till exempel "100m".
# busy_athletes visar när deltagarna redan är bokade.
# busy_stations visar när stationerna redan är bokade.
def find_slot(athlete_id, discipline, busy_athletes, busy_stations):
    # slot är numret på tidsluckan vi vill prova.
    # För varje ny bokning börjar vi på 0, den första tidsluckan.
    slot = 0 
    # Loopen ska prova en tidslucka i taget tills vi hittar en ledig plats.
    while True:
        # Paret (slot, athlete_id) visar vilken tid och deltagare vi kontrollerar.
        # Om paret saknas i busy_athletes är deltagaren ledig just då.
        if (slot, athlete_id) not in busy_athletes:
            # Här lägger vi till kontrollen av stationerna i nästa steg.
            pass