import os
import requests
import xml.etree.ElementTree as ET

RSS_URL = os.environ.get("RSS_URL", "")

def get_rss_items(limit: int = 5):
    if not RSS_URL:
        return [{"title": "RSS: (configure URL)", "link": ""}]
    try:
        r = requests.get(RSS_URL, timeout=4)
        root = ET.fromstring(r.text)
        items = []
        for it in root.findall(".//item")[:limit]:
            title = (it.findtext("title") or "").strip()
            link = (it.findtext("link") or "").strip()
            if title:
                items.append({"title": title, "link": link})
        return items or [{"title": "RSS: no items", "link": ""}]
    except Exception:
        return [{"title": "RSS unavailable", "link": ""}]
