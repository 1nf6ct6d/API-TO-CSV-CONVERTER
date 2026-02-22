import sys
import json
import csv
from pathlib import Path

import requests

URL = "https://jsonplaceholder.typicode.com/posts"
DATA_DIR = Path("data")
RAW_PATH = DATA_DIR / "raw.json"
CSV_PATH = DATA_DIR / "out.csv"

print(RAW_PATH)

try:
    resp = requests.get(URL, timeout=10)
    resp.raise_for_status()
    data = resp.json()
except (requests.exceptions.RequestException, ValueError):
    print("ERROR")
    sys.exit(1)

DATA_DIR.mkdir(exist_ok=True)

with RAW_PATH.open("w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["userId", "id", "title"])
    for item in data:
        writer.writerow([
            item.get("userId", ""),
            item.get("id", ""),
            item.get("title", "")
        ])

print(f"Saved raw: {RAW_PATH}")
print(f"Saved csv: {CSV_PATH}")
print(f"Rows: {len(data)}")