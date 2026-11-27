"""Scrape job postings -> data/jobs.csv

DEFAULT target: https://realpython.github.io/fake-jobs/  (a site made for scraping practice,
so it is legal to scrape). Its descriptions are placeholder text, so use it to practise the
scraper; for REAL skill analysis, download a jobs dataset from Kaggle (columns: title, company,
location, description) and save it as data/jobs.csv.

For a real job site: check its robots.txt / terms first. Many (LinkedIn, Naukri) forbid scraping.
Run: python scrape.py
"""
import time
import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"


def scrape():
    resp = requests.get(URL, timeout=30, headers={"User-Agent": "Mozilla/5.0 (student project)"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    rows = []
    for card in soup.select("div.card-content"):
        title = card.select_one("h2.title")
        company = card.select_one("h3.company")
        location = card.select_one("p.location")
        links = card.select("a")
        desc = ""
        if links:                                   # last link = "Apply" -> detail page
            try:
                d = requests.get(links[-1]["href"], timeout=30)
                dsoup = BeautifulSoup(d.text, "html.parser")
                box = dsoup.select_one("div.content")
                desc = box.get_text(" ", strip=True) if box else ""
                time.sleep(0.3)                     # be polite
            except requests.RequestException:
                pass
        rows.append({
            "title": title.get_text(strip=True) if title else "",
            "company": company.get_text(strip=True) if company else "",
            "location": location.get_text(strip=True) if location else "",
            "description": desc,
        })
    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = scrape()
    df = df.drop_duplicates().replace("", pd.NA).dropna(subset=["title"])
    df.to_csv("data/jobs.csv", index=False)
    print(f"Saved {len(df)} postings to data/jobs.csv")
