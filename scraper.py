# Python Developer Internship - Task 3: Web Scraper for News Headlines

import requests
from bs4 import BeautifulSoup

URL = "https://www.aajtak.in/"  # You can change this to any news site
OUTPUT_FILE = "headlines.txt"

def fetch_headlines():
    try:
        response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()  # Raise error if request fails

        soup = BeautifulSoup(response.text, "html.parser")

        # Extract headlines (BBC uses <h3> for top stories)
        headlines = [h.get_text(strip=True) for h in soup.find_all("h3")]

        # Save to file
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            for line in headlines:
                f.write(line + "\n")

        print(f"✅ {len(headlines)} headlines saved to {OUTPUT_FILE}")

    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    fetch_headlines()
