import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "source.csv"


def load_data(path=SOURCE):
    """Read CSV into a list of dictionaries with numeric columns."""
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as file:
        for record in csv.DictReader(file):
            rows.append({
                "country": record["country"],
                "year": int(record["year"]),
                "continent": record["continent"],
                "pop": int(float(record["pop"])),
                "lifeExp": float(record["lifeExp"]),
                "gdpPercap": float(record["gdpPercap"]),
            })
    return rows
