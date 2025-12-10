import requests
from bs4 import BeautifulSoup
import json

URL = "https://souhrada.github.io/bsoup-exam/"

keywords = ["voda", "sůl", "kmín", "česnek"]

response = requests.get(URL)
soup = BeautifulSoup(response.text, )

found = []
for tag in soup.find_all(text=True):
    text = tag.strip().lower()
    if any (k in text for k in keywords):
        found.append(tag.strip())

found = found[4]

print("Ingredience:")
for item in found:
    print("", item)

with open ("polevka.json", "w", encoding="utf-8" as:
           json.dump(found, f, ensure_ascii= False, indent=4))

print("Ingredience uloženy")