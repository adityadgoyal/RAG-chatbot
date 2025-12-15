import json
import os
from crawler.crawler import crawl_website

URL = "https://www.bajajamc.com"

pages = crawl_website(URL, max_depth=1, max_pages=10)


os.makedirs("data", exist_ok=True)

with open("data/raw_pages.json", "w", encoding="utf-8") as f:
    json.dump(pages, f, indent=2, ensure_ascii=False)

print(f"Total pages crawled: {len(pages)}")
print("Crawled data saved to data/raw_pages.json ✅")

# Quick sanity check
if pages:
    print("\nSample Page:")
    print("URL:", pages[0]["url"])
    print("Title:", pages[0]["title"])
    print("Text Preview:", pages[0]["text"][:300])
