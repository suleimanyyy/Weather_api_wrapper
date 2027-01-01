# OpenWeather API Wrapper

A simple Python wrapper around the OpenWeatherMap API that retrieves
city coordinates, current weather conditions, and weather forecasts.

The wrapper handles API errors using a custom exception and includes
basic retry logic for temporary network and server failures.

## Features

- Retrieve a city's geographical coordinates.
- Retrieve current weather information.
- Retrieve weather forecasts.
- Handle network and HTTP errors.
- Automatically retry temporary failures up to two times.
- Raise a custom `ApiClientError` when requests fail.

## Requirements

- Python 3.10 or later
- An OpenWeatherMap API key
- Internet connection

## 1. Get an API Key

1. Visit https://openweathermap.org/
2. Create a free account or sign in.
3. Navigate to the **My API Keys** section.
4. Copy your API key.

New API keys may take some time to become active.

## 2. Install Dependencies

Create a virtual environment:

```bash
python -m venv .venv

.venv\Scripts\activate

#Install the required packages:
Pip install -r requirements.txt


#3. Configure Your API Key
#Create a .env file in the root directory:
API_KEY=your_openweather_api_key


Replace the placeholder with your actual API key.

Make sure your Python application loads the environment variables:
from dotenv import load_dotenv

load_dotenv()


#The API client can then access the key using:
import os

api_key = os.getenv("API_KEY")


#Do not share your API key publicly or commit the .env file to GitHub.


# 4. Run the CLI
# Run the following command:
python main.py


Enter a city name when prompted:
Enter city name: Kano


#The application will retrieve the city's coordinates, current weather conditions, and weather forecast.

# To test an invalid city, enter a deliberately incorrect city name:
# The application should display a readable error message instead of exposing a raw Python traceback."# Weather_api_wrapper" 


Internship

This project was built during the remote forward deployed engineer internship at SkillMe. Each weekly milestone was reviewed and approved by the SkillMe team.

SkillMeforward deployed engineer internship

Verified Proof of Work: www.skill-me-intern.in/portfolio.html?student_id=4318