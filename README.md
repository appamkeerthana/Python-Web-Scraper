# Python Web Scraper

A Python-based web scraping project that extracts quotes, authors, and tags from [Quotes to Scrape](https://quotes.toscrape.com/) using Requests and BeautifulSoup.

## Project Overview

This project automatically collects quotes from multiple pages of a website and stores the extracted information in a text file.

It demonstrates how Python can retrieve website content, parse HTML, extract useful information, and save data for future use.

## Technologies Used

- Python 3
- Requests – To send HTTP requests and retrieve webpage content.
- BeautifulSoup – To parse HTML and extract information.
- urllib.parse – To generate URLs for navigating between pages.

## Features

- Extracts quotes, authors, and tags.
- Automatically navigates through multiple pages.
- Scrapes all available pages.
- Saves extracted data in a text file.
- Handles connection errors, timeouts, and HTTP errors.
- Displays the total number of quotes scraped.

## Project Structure

```text
Web_Scraper/
│
├── web_scraper.py
├── scraped_quotes.txt
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Execution

**1. Clone the repository**

```bash
git clone https://github.com/appamkeerthana/Python-Web-Scraper.git
```

**2. Navigate to the project folder**

```bash
cd Python-Web-Scraper
```

**3. Install the required libraries**

```bash
pip install -r requirements.txt
```

**4. Run the project**

```bash
python web_scraper.py
```

## Output

The program extracts quotes, authors, and tags from the website and saves them in `scraped_quotes.txt`.

**Sample terminal output:**

```text
Scraping completed successfully!
Total Quotes Scraped: 100
All data saved in scraped_quotes.txt
```

## Learning Outcomes

- Understanding web scraping concepts.
- Working with HTTP requests.
- Parsing HTML using BeautifulSoup.
- Extracting information using HTML tags and classes.
- Handling multiple webpages through pagination.
- Implementing exception handling.
- Saving extracted data into files.

## Author

**Keerthana Appam**

B.Tech CSE Student | AI & ML Enthusiast

- GitHub: https://github.com/appamkeerthana
- Project Repository: https://github.com/appamkeerthana/Python-Web-Scraper
