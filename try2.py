import time
import urllib.parse
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup

# Ask for the search query
query = input("Enter the phone model: ").strip()
encoded_query = urllib.parse.quote(query)

# Amazon search URL
search_url = f"https://www.amazon.in/s?k={encoded_query}"

# Chrome options (HEADLESS)
options = Options()
options.add_argument("--headless=new")  # Headless mode (recommended)
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--window-size=1920,1080")
options.add_argument("--disable-gpu")
options.add_argument("--no-sandbox")

# Start driver
driver = webdriver.Chrome(options=options)

# Open page
driver.get(search_url)
time.sleep(5)

# Click first product result
first_result = driver.find_element(By.CSS_SELECTOR, "div[data-component-type='s-search-result'] h2 a")
first_result.click()
time.sleep(5)

# Parse page source
soup = BeautifulSoup(driver.page_source, "html.parser")

# Get product title
title = soup.find("span", id="productTitle")
if title:
    print(f"\n📱 {title.text.strip()}\n")
else:
    print("❌ Product title not found")

# Extract specifications
spec_tables = soup.find_all("table")

for table in spec_tables:
    heading = table.find_previous("h2")
    if heading:
        print(f"🔹 {heading.text.strip()}")

    for row in table.find_all("tr"):
        label = row.find("td", class_="prodDetSectionEntry")
        value = row.find("td", class_="prodDetAttrValue")

        if label and value:
            print(f"  {label.text.strip()}: {value.text.strip()}")

    print()

driver.quit()
