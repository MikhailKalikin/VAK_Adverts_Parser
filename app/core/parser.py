@'
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


BASE_URL = "https://vak.minobrnauki.gov.ru"


class VakParser:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 Windows Python VAK Parser"
        })

    def search(self, name="", speciality="", degree="", max_pages=3):
        results = []

        for page in range(1, max_pages + 1):
            url = f"{BASE_URL}/adverts_list"
            params = {
                "page": page,
                "search": name,
                "speciality": speciality,
                "degree": degree,
            }

            response = self.session.get(url, params=params, timeout=20)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "lxml")

            cards = soup.select("a[href*='/adverts/']")
            if not cards:
                cards = soup.select("tr")

            page_results = []

            for item in cards:
                text = " ".join(item.get_text(" ", strip=True).split())
                href = item.get("href") if item.name == "a" else None

                if not text:
                    continue

                full_url = urljoin(BASE_URL, href) if href else ""

                if name and name.lower() not in text.lower():
                    continue

                if speciality and speciality not in text:
                    continue

                page_results.append({
                    "title": text[:300],
                    "name": name,
                    "speciality": speciality,
                    "degree": degree,
                    "url": full_url,
                })

            results.extend(page_results)

        return results
'@ | Set-Content -Encoding UTF8 app\core\parser.py