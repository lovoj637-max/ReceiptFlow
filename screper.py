import requests
from bs4 import BeautifulSoup


def scrape_product_data(url: str):
    """Scrapes a product page to extract the title and current price.

    Note: HTML selectors (like tags and class names) vary by website,
    so you can adjust them below based on the site you are targeting.
    """
    # Add a User-Agent header so the website sees a standard browser request
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        return None

    soup = BeautifulSoup(response.text, "html.parser")

    try:
        # 1. Extract Title (adjust tag/class if needed)
        title_tag = soup.find("h1")
        title = title_tag.get_text(strip=True) if title_tag else "Unknown Product"

        # 2. Extract Price (searching common price element patterns)
        price_elem = (
            soup.find(class_="price")
            or soup.find("span", class_="a-price-whole")
            or soup.find("p", class_="price_color")
        )

        if price_elem:
            price_text = price_elem.get_text()
            # Clean currency symbols and commas to convert into a float
            cleaned_price = float(
                price_text.replace("$", "")
                .replace("£", "")
                .replace("€", "")
                .replace(",", "")
                .strip()
            )
        else:
            cleaned_price = 0.0

        return {"title": title, "price": cleaned_price}

    except Exception as e:
        print(f"Error parsing HTML for {url}: {e}")
        return None


# Optional test block: Run python scraper.py to test directly
if __name__ == "__main__":
    test_url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    print(f"Testing scraper on: {test_url}")
    result = scrape_product_data(test_url)
    print("Scraped Result:", result)