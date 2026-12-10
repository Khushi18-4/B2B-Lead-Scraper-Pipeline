import pandas as pd
import requests
from bs4 import BeautifulSoup

# Example: Scraping public B2B directory / book-business listing for structured CSV output
url = "http://books.toscrape.com/catalogue/category/books_1/index.html"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

records = []
for item in soup.select("article.product_pod"):
    title = item.h3.a["title"]
    price = item.select_one("p.price_color").text.strip()
    availability = item.select_one("p.instock.availability").text.strip()
    records.append({"Entity_Name": title, "Value": price, "Status": availability})

# Clean, deduplicate & export to CSV using Pandas
df = pd.DataFrame(records).drop_duplicates(subset=["Entity_Name"])
df.to_csv("cleaned_b2b_leads.csv", index=False)
print(f"Exported {len(df)} clean records to cleaned_b2b_leads.csv")