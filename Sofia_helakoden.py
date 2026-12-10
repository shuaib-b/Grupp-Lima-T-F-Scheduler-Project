import csv
from pathlib import Path

def read_entries(filename):
    entries = []

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != INPUT_COLUMNS:
            raise ValueError("CSV-rubriken stämmer inte med uppgiftens format.")

        for athlete_id, row in enumerate(reader, start=1):
            line = reader.line_num

            if None in row or None in row.values():
                raise ValueError(f"Fel antal kolumner på rad {line}.")

            name = row["Name"].strip()
            if not name:
                raise ValueError(f"Namn saknas på rad {line}.")

            for discipline in STATIONS:
                value = row[discipline].strip()

                if value:
                    try:
                        record = float(value)
                    except ValueError as error:
                        raise ValueError(
                            f"Ogiltigt personbästa för {discipline} på rad {line}: {value}"
                        ) from error

                    entries.append((athlete_id, name, discipline, record))

    return entries

csv_path = Path(__file__).with_name("athletes.csv")

with csv_path.open(encoding="utf-8-sig", newline="") as file:
    INPUT_COLUMNS = next(csv.reader(file))

STATIONS = [column for column in INPUT_COLUMNS if column != "Name"]

entries = read_entries(csv_path)
print(entries)
