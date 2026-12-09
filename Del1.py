def read_entries(filename):
    entries = []

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != INPUT_COLUMNS:
            raise ValueError("CSV-rubriken stämmer inte med uppgiftens format.")
