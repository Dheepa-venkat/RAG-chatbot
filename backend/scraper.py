import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

visited = set()


def scrape_recursive(url, depth=1):
    if url in visited or depth < 0:
        return ""

    visited.add(url)

    print(f"Scraping: {url}")

    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return ""

        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text(separator=" ", strip=True)

        content = text + "\n"

        if depth > 0:

            links = soup.find_all("a", href=True)

            for link in links:

                next_url = urljoin(url, link["href"])

                if urlparse(next_url).netloc == urlparse(url).netloc:

                    content += scrape_recursive(
                        next_url,
                        depth - 1
                    )

        return content

    except Exception as e:
        print("Error:", e)
        return ""


if __name__ == "__main__":

    website = "https://example.com"

    data = scrape_recursive(
        website,
        depth=1
    )

    print(data[:2000])