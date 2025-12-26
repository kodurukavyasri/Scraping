import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup

# Input
query = input("Enter the phone model: ").strip()
encoded_query = urllib.parse.quote(query)

# URL
search_url = f"https://www.amazon.in/s?k={encoded_query}"

# Chrome options
options = Options()
options.add_argument("--headless=new")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/143.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 20)

# Open search page
driver.get(search_url)

# ✅ Wait until search results load
try:
    first_result = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div.s-main-slot div[data-component-type='s-search-result'] h2 a")
        )
    )
    first_result.click()
except:
    print("❌ Amazon blocked the request or page did not load.")
    driver.quit()
    exit()

# Wait for product page
wait.until(EC.presence_of_element_located((By.ID, "productTitle")))

# Parse page
soup = BeautifulSoup(driver.page_source, "html.parser")

# Product title
title = soup.select_one("#productTitle")
print(f"\n📱 {title.text.strip() if title else 'Title not found'}\n")

# Specs
tables = soup.find_all("table")
for table in tables:
    heading = table.find_previous("h2")
    if heading:
        print(f"🔹 {heading.text.strip()}")

    for row in table.find_all("tr"):
        cols = row.find_all("td")
        if len(cols) == 2:
            print(f"  {cols[0].text.strip()}: {cols[1].text.strip()}")

    print()

driver.quit()
