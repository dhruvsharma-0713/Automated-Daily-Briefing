import requests
from datetime import date

# CONFIGURATION
WEATHER_API_KEY = "75b5d5027edf86cfb9fe524456fea368"
NEWS_API_KEY = "32f881c8d857433181cee1a3ddca4ae5"
CITY_NAME = "Bulandshahr"

# Function to Get Today's Weather
def get_weather():
    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY_NAME},IN&appid={WEATHER_API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        main_weather = data['weather'][0]['main']
        description = data['weather'][0]['description']
        temperature = data['main']['temp']
        
        report = (
            f"Current Weather:\n"
            f"------------------\n"
            f"Condition: {main_weather} ({description})\n"
            f"Temperature: {temperature}°C"
        )
        return report
    else:
        return "Could not retrieve weather data."

# Function to Get Top News Headlines
def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        articles = data.get('articles', [])
        
        if not articles:
            return "Top News Headlines:\n-------------------\n(Could not retrieve news articles on local machine due to API limitations.)"

        headlines = [f"{i + 1}. {article['title']}" for i, article in enumerate(articles[:3])]
        report = "Top News Headlines:\n-------------------\n" + "\n".join(headlines)
        return report
    else:
        return "Could not retrieve news data."

# Main script to generate and save the report
if __name__ == "__main__":
    today = date.today().strftime("%B %d, %Y")
    
    # Fetch the data from both functions
    weather_info = get_weather()
    news_info = get_news()
    
    # Create the final report content
    final_report = (
        f"Your Daily Briefing for {CITY_NAME} - {today}\n"
        f"=================================================\n\n"
        f"{weather_info}\n\n"
        f"{news_info}"
    )
    
    # Save the report to a text file
    with open("daily_briefing.txt", "w", encoding="utf-8") as f:
        f.write(final_report)
    
    print("Success! Your 'daily_briefing.txt' has been generated.")
    print("\n--- REPORT PREVIEW ---")
    print(final_report)