import requests
import time
from bs4 import BeautifulSoup
from collections import deque
from crawler.utils import is_valid_url, is_same_domain, clean_url


def extract_page_data(url):
    response = requests.get(
        url,
        timeout=5,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    soup = BeautifulSoup(response.text, "lxml")

    # Remove scripts & styles
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    title = soup.title.string.strip() if soup.title else ""

    headings = []
    for i in range(1, 7):
        for h in soup.find_all(f"h{i}"):
            headings.append(h.get_text(strip=True))

    text = " ".join(
        p.get_text(strip=True)
        for p in soup.find_all(["p", "li"])
    )

    links = []
    for a in soup.find_all("a", href=True):
        links.append(a["href"])

    return {
        "url": url,
        "title": title,
        "headings": headings,
        "text": text,
        "links": links
    }


def crawl_website(start_url, max_depth=2, max_pages=40):
    visited = set()
    queue = deque([(start_url, 0)])
    pages = []

    while queue and len(pages) < max_pages:
        current_url, depth = queue.popleft()

        if current_url in visited or depth > max_depth:
            continue

        try:
            page_data = extract_page_data(current_url)
            pages.append(page_data)
            visited.add(current_url)

            # Polite delay (prevents blocking)
            time.sleep(0.5)

            if depth < max_depth:
                for link in page_data["links"]:
                    full_url = clean_url(start_url, link)

                    if not full_url:
                        continue

                    # Skip non-HTML and unwanted links
                    if any(ext in full_url.lower() for ext in [
                        ".pdf", ".jpg", ".jpeg", ".png", ".svg",
                        ".zip", ".mp4", ".mp3"
                    ]):
                        continue

                    if any(keyword in full_url.lower() for keyword in [
                        "login", "signin", "signup", "logout"
                    ]):
                        continue

                    if (
                        is_valid_url(full_url)
                        and is_same_domain(start_url, full_url)
                        and full_url not in visited
                    ):
                        queue.append((full_url, depth + 1))

        except Exception as e:
            print(f"Skipping {current_url}: {e}")

    return pages
