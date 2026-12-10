for athlete_id, row in enumerate(reader, start=1):
            line = reader.line_num

            if None in row or None in row.values():
                raise ValueError(f"Fel antal kolumner på rad {line}.")

            name = row["Name"].strip()
            if not name:
                raise ValueError(f"Namn saknas på rad {line}.")
