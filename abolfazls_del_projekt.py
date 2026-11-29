import csv


# Sparar det färdiga tävlingsschemat i en CSV-fil.
def write_schedule(schedule, filename="schedule.csv"):

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # Skriver kolumnrubrikerna.
        writer.writerow([
            "TimeSlot", "Station", "Discipline",
            "Athlete", "PR", "AthleteID"
        ])

        # Sorterar schemat efter tidsintervall.
        for event in sorted(schedule):
            writer.writerow(event)


# Visar resultatet i terminalen.
def show_run(schedule, filename="schedule.csv"):

    print("\n--- Competition Schedule ---")
    print("Scheduled events:", len(schedule))

    if len(schedule) > 0:
        print("Time slots:", max(event[0] for event in schedule) + 1)

    print("Schedule saved to:", filename)


# Testar vår del separat.
if __name__ == "__main__":

    test_schedule = [
        (0, "LJ1", "LJ", "Alice Smith", 5.20, 1),
        (0, "LJ2", "TJ", "Carla Gomez", 12.10, 2),
        (0, "TRACK", "100m", "Bob Li", 11.20, 3),
        (1, "HJ1", "HJ", "Alice Smith", 1.45, 1)
    ]

    write_schedule(test_schedule, "test_schedule.csv")
    show_run(test_schedule, "test_schedule.csv")