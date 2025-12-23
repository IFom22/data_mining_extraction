import hashlib
import json
import os
from datetime import datetime
from typing import Dict, Tuple
from urllib import request, error


def _hash_url(url: str) -> str:
	return hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]


def _ensure_dir(path: str) -> None:
	os.makedirs(path, exist_ok=True)


def fetch_and_cache(url: str, site_id: str, cache_base_path: str, timeout_seconds: int) -> Tuple[str, Dict]:
	now = datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
	date_part = datetime.utcnow().strftime("%Y-%m-%d")
	url_hash = _hash_url(url)
	site_base = os.path.join(cache_base_path, site_id, date_part)
	raw_dir = os.path.join(site_base, "raw")
	meta_dir = os.path.join(site_base, "meta")
	_ensure_dir(raw_dir)
	_ensure_dir(meta_dir)
	html_path = os.path.join(raw_dir, f"{url_hash}.html")
	meta_path = os.path.join(meta_dir, f"{url_hash}.json")

	status = None
	final_url = url
	html_bytes = b""
	try:
		req = request.Request(url, headers={"User-Agent": "SimpleCrawler/1.0"})
		with request.urlopen(req, timeout=timeout_seconds) as resp:
			status = getattr(resp, "status", 200)
			final_url = resp.geturl()
			html_bytes = resp.read()
	except error.HTTPError as e:
		status = e.code
		html_bytes = e.read() or b""
	except Exception:
		status = None
		html_bytes = b""

	with open(html_path, "wb") as f:
		f.write(html_bytes or b"")

	meta = {
		"url": url,
		"final_url": final_url,
		"status": status,
		"fetched_at": now,
		"url_hash": url_hash,
		"html_path": html_path,
	}
	with open(meta_path, "w", encoding="utf-8") as f:
		json.dump(meta, f, ensure_ascii=False, indent=2)

	return html_path, meta


