import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

# Ask for the search query
query = input("Enter the phone model: ").strip()
encoded_query = urllib.parse.quote(query)  # URL encode query

# Construct Amazon search URL
search_url = f"https://www.amazon.in/s?k={encoded_query}"

# Set up Selenium options
options = Options()
options.add_argument('--disable-blink-features=AutomationControlled')
driver = webdriver.Chrome(options=options)

# Visit the search results page
driver.get(search_url)
time.sleep(30)

# Click the first result
first_result = driver.find_element(By.CSS_SELECTOR, ".makers li a")
first_result.click()
time.sleep(30)

# Parse the product page
soup = BeautifulSoup(driver.page_source, 'html.parser')

# Get the phone name
title = soup.find("h1", id="04114f99-7cfc-495e-81f7-133b0767e4c2").text.strip()
print(f"\n📱 {title}\n")

# Get specs grouped by category
spec_tables = soup.find_all("table")
for table in spec_tables:
    category = table.find_previous_sibling("h2").text.strip()
    print(f"🔹 {category}")
    rows = table.find_all("tr")
    for row in rows:
        label = row.find("td", class_="ttl").text.strip()
        value = row.find("td", class_="nfo").text.strip()
        print(f"  {label}: {value}")
    print()
driver.quit()


