import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url)

# Create BeautifulSoup object
soup = BeautifulSoup(response.text, "html.parser")

print("Page Title:")
print(soup.title.text)