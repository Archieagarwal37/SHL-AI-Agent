import requests
from bs4 import BeautifulSoup

url = "https://www.shl.com/solutions/products/product-catalog/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

print("Title:", soup.title.text)

print("\nFinding all links...\n")

links = soup.find_all("a")

print("Total links found:", len(links))

for i, link in enumerate(links[:20]):
    print(f"{i+1}.", link.get("href"))