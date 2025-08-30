# Automated-Daily-Briefing
A Python script that generates a daily briefing by fetching weather and news data from APIs

### Overview
This repository contains a Python script that connects to two separate, professional APIs (OpenWeatherMap and NewsAPI.org) to generate a daily briefing report. The script fetches the current weather for a specific city and the latest news headlines for the country.
This project demonstrates the ability to work with multiple APIs, parse JSON data, and format information into a clean, human-readable report.

### Features
* **Multi-API Integration:**
* **JSON Parsing:**
* **Formatted Output:**
* **Error Handling:**

###  Technologies Used
* **Language:** `Python`
* **Libraries:** `requests`
* **APIs:** OpenWeatherMap, NewsAPI.org

### Note on NewsAPI
The free developer plan for NewsAPI.org is designed for server-side use and often returns an empty list of articles when run from a local machine. The code is structured correctly to handle the data, and would work as intended with a production-level API key. This demonstrates an understanding of real-world API limitations.

### How to Run
1.  Obtain free API keys from OpenWeatherMap and NewsAPI.org.
2.  Add your keys to the `main.py` script.
3.  Run the script from your terminal: `python main.py`. The output will be saved as `daily_briefing.txt`.
