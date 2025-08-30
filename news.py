import requests
import json

# CONFIGURATION
API_KEY = "32f881c8d857433181cee1a3ddca4ae5"
COUNTRY_CODE = "in"
BASE_URL = "https://newsapi.org/v2/top-headlines"

# MAKING THE API REQUEST
request_url = f"{BASE_URL}?country={COUNTRY_CODE}&apiKey={API_KEY}"
response = requests.get(request_url)

# DISPLAYING THE RESULTS
if response.status_code == 200:
    print("Success! Connected to the News API.")
    data = response.json()
    
    # display the top 3 articles
    articles = data['articles']
    
    print("\nTop 3 News Headlines for Today:")
    print("----------------------------------")
    for i, article in enumerate(articles[:3]):
        print(f"{i + 1}. {article['title']}")

else:
    print(f"Error: Failed to get data. Status code: {response.status_code}")
    error_data = response.json()
    print("Error Message:", error_data.get('message'))