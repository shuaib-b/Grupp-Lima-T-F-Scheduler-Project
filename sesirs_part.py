# Funktionen hittar den tidigaste tidsluckan och en station för en anmälan.
# athlete_id är deltagarens unika nummer. Två deltagare kan ha samma namn.
# discipline är grenen som ska bokas, till exempel "TJ" för tresteg.
# busy_athletes innehåller par som (0, 3).
# Det betyder att deltagare 3 redan är bokad i tidslucka 0.
# busy_stations innehåller par som (0, "LJ1").
# Det betyder att stationen LJ1 redan är bokad i tidslucka 0.
def find_slot(athlete_id, discipline, busy_athletes, busy_stations):
    # Varje ny anmälan börjar söka från 0 för att hitta den tidigaste platsen.
    slot = 0

    # Den yttre loopen provar en tidslucka i taget. Sökningen slutar vid return.
    while True:
        # Vi kontrollerar deltagaren först. Om paret saknas i busy_athletes
        # är deltagaren ledig just då, och vi kan börja prova stationerna.
        if (slot, athlete_id) not in busy_athletes:
            # STATIONS[discipline] ger stationerna som grenen får använda.
            # För tresteg provar vi LJ1 och sedan LJ2 i samma tidslucka.
            for station in STATIONS[discipline]:
                # Vi söker efter paret (slot, station). Om det saknas
                # är den här stationen ledig i den aktuella tidsluckan.
                if (slot, station) not in busy_stations:
                    # Nu är både deltagaren och stationen lediga.
                    # Vi skickar tillbaka båda värdena till build_schedule,
                    # som sparar bokningen. Return avslutar hela funktionen.
                    return slot, station

        # Om deltagaren är upptagen eller alla tillåtna stationer är upptagna
        # ökar vi tidsluckan med 1. Raden ligger utanför if och for,
        # så den körs i båda fallen och while-loopen provar nästa tidslucka.
        slot += 1