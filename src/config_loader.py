import os
from typing import Any, Dict, List

import yaml


def load_app_config(app_config_path: str) -> Dict[str, Any]:
	if not os.path.exists(app_config_path):
		raise FileNotFoundError(f"App config not found at {app_config_path}")
	with open(app_config_path, "r", encoding="utf-8") as f:
		return yaml.safe_load(f) or {}


def load_site_config(site_config_path: str) -> Dict[str, Any]:
	if not os.path.exists(site_config_path):
		raise FileNotFoundError(f"Site config not found at {site_config_path}")
	with open(site_config_path, "r", encoding="utf-8") as f:
		return yaml.safe_load(f) or {}


def get_sites_from_app_config(app_config: Dict[str, Any]) -> List[Dict[str, Any]]:
	sites = app_config.get("sites", [])
	if not isinstance(sites, list) or not sites:
		raise ValueError("No sites configured in app config.")
	return sites


