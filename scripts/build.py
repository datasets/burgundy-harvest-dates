"""Build Pinot Noir grape harvest dates in Burgundy since 1370 and the reconstructed April-August temperature
anomaly (Chuine et al. 2004, Nature 432) from the NOAA NCEI paleoclimate archive file, kept in archive/:
https://www.ncei.noaa.gov/pub/data/paleo/historical/france/burgundy2004.txt
Writes data/harvest-dates.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import math
import re
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    lines = (ROOT / "archive" / "burgundy2004.txt").read_text(encoding="latin-1").splitlines()
    tables, current = {}, None
    for line in lines:
        if re.match(r"^Year\s+Harvest date", line):
            current = tables.setdefault("harvest", {})
        elif re.match(r"^Year\s+temperature anomaly", line):
            current = tables.setdefault("temp", {})
        elif current is not None:
            m = re.fullmatch(r"\s*(\d{4})\s+(-?\d+(?:\.\d+)?)\s*", line)
            if m:
                current[int(m.group(1))] = float(m.group(2))
            elif re.fullmatch(r"\s*\d{4}\s*", line):
                pass  # a year with no value (e.g. 1978)
            elif line.strip() and current:
                current = None  # end of a table
    h, t = tables["harvest"], tables["temp"]
    assert min(h) == 1370 and max(h) == 2003 and len(t) > 600, (min(h), max(h), len(t))
    with open(ROOT / "data" / "harvest-dates.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "harvest_days_after_sep_1", "harvest_date", "temperature_anomaly_c"])
        for y in range(min(h), max(h) + 1):  # every year, so a year without a date (1978) has an empty row
            d = h.get(y)
            day = (date(y, 9, 1) + timedelta(days=math.floor(d + 0.5))).isoformat()[5:] if d is not None else ""
            w.writerow([y, "" if d is None else f"{d:g}", day, "" if y not in t else f"{t[y]:g}"])
    print(f"{len(h)} harvest years, {len(t)} temperature years")


if __name__ == "__main__":
    main()
