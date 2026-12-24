import requests
from .config import API_URL, LATITUDE, LONGITUDE
from .logger import logger


def extract_weather_data():

    url = API_URL

    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "temperature_2m": "temperature_2m",
        "relative_humidity_2m": "relative_humidity_2m",
        "wind_speed_10m": "wind_speed_10m"
    }

    try:
        # Send GET request
        response = requests.get(url, params=params)


        # Raise an exception for HTTP errors
        response.raise_for_status()
        logger.info("API request successful")

        # Convert JSON response to Python dictionary
        data = response.json()

        # Return the JSON data
        return data[0]

    except requests.exceptions.Timeout:
        logger.error("API request timed out.")

    except requests.exceptions.ConnectionError:
        logger.error("No internet connection or API unavailable.")

    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP error: {e}")

    except ValueError:
        logger.error("Invalid JSON received from API.")

    except Exception as e:
        logger.error(f"Unexpected extraction error: {e}")
        return None


# Run only if this file is executed directly
if __name__ == "__main__":

    weather_data = extract_weather_data()

    if weather_data:

        hourly = weather_data["hourly"]

        Time = hourly["time"]
        Temperature = hourly["temperature_2m"]
        Relative_Humidity = hourly["relative_humidity_2m"]
        Wind_Speed = hourly["wind_speed_10m"]


        print("Current Weather")
        print("-------------------------")
        print(f"Time: {Time}")
        print(f"Temperature: {Temperature} °C")
        print(f"Relative Humidity: {Relative_Humidity} %")
        print(f"Wind Speed: {Wind_Speed} km/h")


