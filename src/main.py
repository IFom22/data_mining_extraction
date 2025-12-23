import json
import os
from datetime import datetime
from typing import Dict

from config_loader import load_app_config, load_site_config, get_sites_from_app_config
from pagination import generate_paginated_urls
from fetcher import fetch_and_cache
from extractor import extract_record_from_html, append_record_to_ndjson
from writer import ndjson_to_csv


def run() -> None:
	app_config_path = os.environ.get("APP_CONFIG_PATH", "config/app.yaml")
	app_cfg = load_app_config(app_config_path)
	cache_base = app_cfg.get("cache_base_path", "cache")
	output_csv = app_cfg.get("output_csv_path", "output/data.csv")
	timeout = int(app_cfg.get("fetch_timeout_seconds", 15))
	run_mode = app_cfg.get("run_mode", "sequential_all_steps")

	run_id = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
	run_manifest_dir = os.path.join(cache_base, run_id)
	os.makedirs(run_manifest_dir, exist_ok=True)
	manifest: Dict = {"run_id": run_id, "started_at": datetime.utcnow().isoformat() + "Z", "sites": []}

	sites = get_sites_from_app_config(app_cfg)
	for site in sites:
		site_id = site.get("id") or site.get("site_id")
		site_cfg_path = site.get("config_path")
		if not site_id or not site_cfg_path:
			print(f"[WARN] Skipping site with missing id/config_path: {site}")
			continue
		site_cfg = load_site_config(site_cfg_path)
		site_cfg["site_id"] = site_id
		print(f"[INFO] Site {site_id}: generating URLs...")
		urls = generate_paginated_urls(site_cfg)
		print(f"[INFO] Site {site_id}: {len(urls)} URLs to fetch")

		ndjson_path = os.path.join(run_manifest_dir, f"{site_id}.records.ndjson")
		schema_fields = site_cfg.get("schema", {}).get("fields", [])

		fetched = 0
		failed = 0
		for url in urls:
			html_path, meta = fetch_and_cache(url, site_id, cache_base, timeout)
			status = meta.get("status")
			if status and 200 <= int(status) < 300:
				fetched += 1
			else:
				failed += 1
			# Extract record
			record = extract_record_from_html(html_path, meta, site_cfg)
			# Ensure url field exists in record if part of schema
			if "url" in schema_fields and not record.get("url"):
				record["url"] = url
			append_record_to_ndjson(record, ndjson_path)

		# Convert NDJSON to CSV for this site
		ndjson_to_csv(ndjson_path, output_csv, schema_fields)
		print(f"[INFO] Site {site_id}: fetched={fetched}, failed={failed}, csv={output_csv}")
		manifest["sites"].append({"site_id": site_id, "fetched": fetched, "failed": failed, "ndjson": ndjson_path})

	manifest["completed_at"] = datetime.utcnow().isoformat() + "Z"
	with open(os.path.join(run_manifest_dir, "manifest.json"), "w", encoding="utf-8") as f:
		json.dump(manifest, f, ensure_ascii=False, indent=2)
	print(f"[INFO] Run complete. Manifest: {os.path.join(run_manifest_dir, 'manifest.json')}")
	print(f"[INFO] CSV: {output_csv}")


if __name__ == "__main__":
	run()


