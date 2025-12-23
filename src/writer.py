import csv
import json
import os
from typing import List


def ndjson_to_csv(ndjson_path: str, csv_path: str, headers: List[str]) -> None:
	os.makedirs(os.path.dirname(csv_path), exist_ok=True)
	file_exists = os.path.exists(csv_path)
	# We will rewrite the CSV in v1 for simplicity
	with open(csv_path, "w", newline="", encoding="utf-8") as csvfile:
		writer = csv.DictWriter(csvfile, fieldnames=headers, extrasaction="ignore")
		writer.writeheader()
		if os.path.exists(ndjson_path):
			with open(ndjson_path, "r", encoding="utf-8") as f:
				for line in f:
					if not line.strip():
						continue
					try:
						obj = json.loads(line)
					except json.JSONDecodeError:
						continue
					row = {h: (obj.get(h, "") if obj.get(h, "") is not None else "") for h in headers}
					writer.writerow(row)


