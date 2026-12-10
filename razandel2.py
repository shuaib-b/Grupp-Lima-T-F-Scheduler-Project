schedule.append((slot, station, discipline, name, record, athlete_id))
#lägger till informationen om idrottaren i schemat.

        busy_athletes.add((slot, athlete_id))
        #håller koll på att idrottaren redan har fått en tid.
        busy_stations.add((slot, station))
        #håller koll på att stationen redan används.
    return sorted(schedule)
    #sorterar schemat och visar det färdiga schemat.