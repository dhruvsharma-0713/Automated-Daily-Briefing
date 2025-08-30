import requests
import json

# CONFIGURATION
API_KEY = "75b5d5027edf86cfb9fe524456fea368"
CITY_NAME = "Bulandshahr"
COUNTRY_CODE = "IN"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# MAKING THE API REQUEST
request_url = f"{BASE_URL}?q={CITY_NAME},{COUNTRY_CODE}&appid={API_KEY}&units=metric"
response = requests.get(request_url)

# DISPLAYING THE RESULTS
if response.status_code == 200:
    data = response.json()
    
    # We navigate the JSON 'dictionary' to get the values we need.
    main_weather = data['weather'][0]['main']
    description = data['weather'][0]['description']
    temperature = data['main']['temp']
    feels_like = data['main']['feels_like']
    
    # Formatting the output into a clean report
    weather_report = (
        f"Today's Weather in {CITY_NAME}:\n"
        f"----------------------------------\n"
        f"Condition: {main_weather} ({description})\n"
        f"Temperature: {temperature}°C\n"
        f"Feels Like: {feels_like}°C"
    )
    
    print(weather_report)

else:
    # If the status code is not 200, something went wrong
    print(f"Error: Failed to get data. Status code: {response.status_code}")
    print("Response Text:", response.text)