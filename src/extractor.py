import json
import os
import re
from html import unescape
from typing import Dict, List


def _read_file_text(path: str) -> str:
	with open(path, "r", encoding="utf-8", errors="ignore") as f:
		return f.read()


def _extract_with_regex(html: str, pattern: str) -> str:
	try:
		m = re.search(pattern, html, re.IGNORECASE | re.DOTALL)
		if m:
			return unescape(m.group(1)).strip()
	except re.error:
		return ""
	return ""


def _extract_simple_tag(html: str, tag: str) -> str:
	# naive extraction: first <tag> ... </tag>
	pattern = fr"<{tag}[^>]*>([\s\S]*?)</{tag}>"
	return _extract_with_regex(html, pattern)


def extract_record_from_html(html_path: str, meta: Dict, site_cfg: Dict) -> Dict:
	html = _read_file_text(html_path)
	schema_fields: List[str] = site_cfg.get("schema", {}).get("fields", [])
	extraction_cfg = site_cfg.get("extraction", {})
	fields_cfg: Dict = extraction_cfg.get("fields", {})
	metadata_mapping: Dict = extraction_cfg.get("metadata_mapping", {})

	record = {}
	# Map metadata if requested
	for target_field, meta_key in metadata_mapping.items():
		record[target_field] = str(meta.get(meta_key, "")).strip()

	# Extract fields
	for field in schema_fields:
		if field in record:
			continue
		cfg = fields_cfg.get(field, {})
		value = ""
		regex = cfg.get("regex")
		selector = cfg.get("selector")
		attr = cfg.get("attr")
		if regex:
			value = _extract_with_regex(html, regex)
		elif selector and isinstance(selector, str) and " " not in selector and attr is None:
			# Treat selector as a tag name if simple (no spaces, no attr)
			value = _extract_simple_tag(html, selector)
		# Fallback: empty string
		record[field] = (value or "").strip()
	return record


def append_record_to_ndjson(record: Dict, ndjson_path: str) -> None:
	os.makedirs(os.path.dirname(ndjson_path), exist_ok=True)
	with open(ndjson_path, "a", encoding="utf-8") as f:
		f.write(json.dumps(record, ensure_ascii=False) + "\n")


