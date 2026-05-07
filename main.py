import requests
import random

# API
url = "https://hn.algolia.com/api/v1/search?tags=front_page"

# Send GET request
response = requests.get(url)

# Convert response to JSON
data = response.json()

# Get news
news = data["hits"]

# Choose random
random_news = random.choice(news)

# Print result
print("Random News")
print("Title:", random_news["title"])
print("Author:", random_news["author"])
print("URL:", random_news["url"])