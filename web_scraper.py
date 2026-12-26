import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://quotes.toscrape.com/"

total_quotes = 0

try:

    with open("scraped_quotes.txt", "w", encoding="utf-8") as file:

        file.write("QUOTES WEB SCRAPER\n")
        file.write("=" * 60 + "\n")

        while url:

            response = requests.get(url, timeout=10)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quotes = soup.find_all("div", class_="quote")

            for quote in quotes:

                total_quotes += 1

                text = quote.find("span", class_="text").text
                author = quote.find("small", class_="author").text
                tags = quote.find_all("a", class_="tag")

                tag_names = [tag.text for tag in tags]

                file.write(f"\nQuote {total_quotes}\n")
                file.write(f"Quote: {text}\n")
                file.write(f"Author: {author}\n")
                file.write(f"Tags: {', '.join(tag_names)}\n")
                file.write("-" * 60 + "\n")

            next_page = soup.find("li", class_="next")

            if next_page:
                next_link = next_page.find("a")["href"]
                url = urljoin(url, next_link)
            else:
                url = None

        file.write(f"\nTotal Quotes Scraped: {total_quotes}")

    print("Scraping completed successfully!")
    print(f"Total Quotes Scraped: {total_quotes}")
    print("All data saved in scraped_quotes.txt")

except requests.exceptions.Timeout:
    print("Error: The website took too long to respond.")

except requests.exceptions.ConnectionError:
    print("Error: Check your internet connection.")

except requests.exceptions.HTTPError as e:
    print("Website error:", e)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)

except Exception as e:
    print("An unexpected error occurred:", e)