
import requests
from bs4 import BeautifulSoup

URL = "https://www.scrapethissite.com/pages/simple/"


def scrape_countries(limit=20):

    response = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=30
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    country_elements = soup.select(".country")

    countries = []

    for country in country_elements[:limit]:

        name = country.select_one(".country-name").get_text(strip=True)

        capital = country.select_one(
            ".country-capital"
        ).get_text(strip=True)

        population = int(
            country.select_one(
                ".country-population"
            ).get_text(strip=True)
        )

        area = float(
            country.select_one(
                ".country-area"
            ).get_text(strip=True)
        )

        countries.append({
            "country_name": name,
            "capital": capital,
            "population": population,
            "area": area
        })

    return countries


if __name__ == "__main__":

    data = scrape_countries()

    print(f"Total countries scraped: {len(data)}")

    for country in data:
        print(country)
