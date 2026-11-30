import argparse
# Hämtar inbyggda modulen i python argparse, som låter programmet ta emot val/flaggor från terminalen (t.ex. filnamn).

import csv
# Hämtar inbyggda modulen csv, som gör det enklare att läsa och skriva kommaseparerade tabellfiler (.csv).

from pathlib import Path
# Hämtar klassen Path från modulen pathlib för att hantera filsökvägar och mappar på ett snyggt och säkert sätt.

STATIONS = {
# Skapar en dictionary (uppslagstabell) som kopplar varje gren (nyckel) till tillåtna stationer (värde).
    "LJ": ("LJ1", "LJ2"),
    # Längdhopp (LJ) kan hållas på stationerna LJ1 eller LJ2 (lagrat som en tuple).
    "TJ": ("LJ1", "LJ2"),
    # Tresteg (TJ) delar också på stationerna LJ1 och LJ2.
    "HJ": ("HJ1", "HJ2"),
    # Höjdhopp (HJ) kan hållas på stationerna HJ1 eller HJ2.
    "PV": ("PV1",),
    # Stavhopp (PV) har bara en station: PV1. Kommatecknet gör att Python fattar att det är en tuple med ett element.
    "100m": ("TRACK",),
    # 100 meter löpning använder stationen TRACK.
    "200m": ("TRACK",),
    # 200 meter löpning använder stationen TRACK.
    "400m": ("TRACK",),
    # 400 meter löpning använder stationen TRACK.
    "800m": ("TRACK",),
    # 800 meter löpning använder stationen TRACK.
    "1600m": ("TRACK",),
    # 1600 meter löpning använder stationen TRACK.
}
# Avslutar dictionaryn STATIONS.

