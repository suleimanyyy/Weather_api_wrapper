from dotenv import load_dotenv
import os
import requests
import time


load_dotenv()
api_key = os.getenv("API_KEY")


class ApiClientError(Exception):
    """Custom exception class for ApiClient errors."""
    pass


class ApiClient:
    def __init__(self):
        self.api_key = os.getenv("API_KEY")  # Get the API key from environment variables
        self.geo_url = "http://api.openweathermap.org/geo/1.0/direct"
        self.weather_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_city_geolocation(self, city_name):
        url = f"{self.geo_url}?q={city_name}&appid={self.api_key}"

        retries = 2
        for attempt in range(retries + 1 ):
            try:
                response = requests.get(url, timeout=10)  # Set a timeout for the request
                response.raise_for_status()  # Raise an exception for HTTP errors
                data = response.json()

                if not data:
                    raise ApiClientError(
                        f"Geolocation data not found for {city_name}"
                    )


                latitude = data[0]["lat"]
                longitude = data[0]["lon"]
                country = data[0]["country"]
                state = data[0]["state"]
                return {
                    "latitude": latitude,
                    "longitude": longitude,
                    "country": country,
                    "state": state
                }
            except requests.Timeout as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Request timed out: {e}")

            except requests.ConnectionError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Connection error: {e}")

            except requests.HTTPError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(
                    f"HTTP error {response.status_code}: {e}"
                )

            except requests.exceptions.JSONDecodeError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Invalid JSON response: {e}")

            except (KeyError, IndexError) as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Missing expected data: {e}")

            except requests.RequestException as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"API request failed: {e}")

            except Exception as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Unexpected error: {e}")

        

    def get_weather_data(self, city_name):
        geolocation = self.get_city_geolocation(city_name)

        if not geolocation:
            raise ApiClientError(
                f"Geolocation data not found for {city_name}"
            )
        
        latitude = geolocation["latitude"]
        longitude = geolocation["longitude"]
        url = f"{self.weather_url}?lat={latitude}&lon={longitude}&appid={self.api_key}"

        retries = 2
        for attempt in range(retries + 1):
            try:
                response = requests.get(url, timeout=10)
                response.raise_for_status()  # Raise an exception for HTTP errors
                weather_data = response.json()
                return weather_data
            
            except requests.Timeout as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Request timed out: {e}")
            
            except requests.ConnectionError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Connection error: {e}")
            
            except requests.HTTPError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(
                    f"Geting Weather data HTTP error {response.status_code}: {e}"
                    )
            
            except requests.exceptions.JSONDecodeError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Invalid JSON response: {e}")
            
            except (KeyError, IndexError) as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Missing expected data: {e}")
            
            except requests.RequestException as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data API request failed: {e}")
            
            except Exception as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Unexpected error: {e}")
            




        

    def get_forecast_data(self, city_name):
        geolocation = self.get_city_geolocation(city_name)

        if not geolocation:
            raise ApiClientError(
                f"Geolocation data not found for {city_name}"
            )
        latitude = geolocation["latitude"]
        longitude = geolocation["longitude"]
        forecast_url = f'https://api.openweathermap.org/data/2.5/forecast?lat={latitude}&lon={longitude}&appid={self.api_key}'

        retries = 2
        for attempt in range(retries + 1):
            try:
                response = requests.get(forecast_url, timeout=10)
                response.raise_for_status()  # Raise an exception for HTTP errors
                forecast_data = response.json()
                return forecast_data

            
            except requests.Timeout as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Request timed out: {e}")
                        
            except requests.ConnectionError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Connection error: {e}")
                        
            except requests.HTTPError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(
                    f"Geting Weather data HTTP error {response.status_code}: {e}"
                    )
                        
            except requests.exceptions.JSONDecodeError as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Invalid JSON response: {e}")
            
            except (KeyError, IndexError) as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Missing expected data: {e}")
            
            except requests.RequestException as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data API request failed: {e}")
            
            except Exception as e:
                if attempt < retries:
                    time.sleep(2)
                    continue
                raise ApiClientError(f"Geting Weather data Unexpected error: {e}")
        
       