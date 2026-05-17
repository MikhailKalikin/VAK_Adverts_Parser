@'
import csv
import os
from datetime import datetime


def export_to_csv(rows, folder="exports"):
    os.makedirs(folder, exist_ok=True)

    filename = datetime.now().strftime("vak_results_%Y-%m-%d_%H-%M-%S.csv")
    path = os.path.join(folder, filename)

    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["title", "name", "speciality", "degree", "url"],
            delimiter=";"
        )
        writer.writeheader()
        writer.writerows(rows)

    return path
'@ | Set-Content -Encoding UTF8 app\core\exporter.py