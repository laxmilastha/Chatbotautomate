import requests
from bs4 import BeautifulSoup

# URL of the page
url = 'https://makuracreations.com/'  # Replace with the actual URL

# Send a GET request to the website
response = requests.get(url)

# Parse the page content with BeautifulSoup
soup = BeautifulSoup(response.content, 'html.parser')

# Extract the entire body text
body_text = soup.body.get_text(separator=" ", strip=True).lower()

# List of texts you want to search for
search_texts = ["makura", "makuracreations", "makuracreations.online"] # Replace with the texts you're searching for
#print(body_text)
# Iterate through each search text
for search_text in search_texts:
    # Check if the text is in the body
    count = body_text.count(search_text)
    
    if count > 0:
        print(f"Text '{search_text}' found {count} time(s) in the page!")
    else:
        print(f"Text '{search_text}' not found on the page.")
