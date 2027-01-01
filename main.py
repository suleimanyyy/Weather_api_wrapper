from api_client import ApiClient, ApiClientError


def main():
    client = ApiClient()

    city = input("Hi, Enter a city name: ").strip()

    if not city:
        print("Please enter a valid city name.")
        return

    try:
        # Test 1: Get city geolocation
        print("\n--- CITY GEOLOCATION ---")
        location = client.get_city_geolocation(city)
        print(location)

        # Test 2: Get current weather
        print("\n--- CURRENT WEATHER ---")
        weather = client.get_weather_data(city)
        print(weather)

        # Test 3: Get weather forecast
        print("\n--- WEATHER FORECAST ---")
        forecast = client.get_forecast_data(city)
        print(forecast)

        print("\nAll API requests completed successfully!")

    except ApiClientError as e:
        print(f"\nAPI Error: {e}")

    except Exception as e:
        print(f"\nUnexpected Error: {e}")


if __name__ == "__main__":
    main()