from typing import Dict, List


def generate_paginated_urls(site_cfg: Dict) -> List[str]:
	template = site_cfg.get("url_template")
	start_page = int(site_cfg.get("start_page", 1))
	end_page = int(site_cfg.get("end_page", start_page))
	step = int(site_cfg.get("page_step", 1))
	if not template or "{page}" not in template:
		raise ValueError("site config must include url_template with {page} placeholder")
	if end_page < start_page:
		return []
	urls = []
	for page in range(start_page, end_page + 1, step):
		urls.append(template.replace("{page}", str(page)))
	max_pages = int(site_cfg.get("per_site_max_pages", 150))
	return urls[:max_pages]


