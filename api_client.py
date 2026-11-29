
import requests


API_URL = "https://api.open-meteo.com/v1/forecast"


def fetch_weather(latitude, longitude):

    parameters = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "wind_speed_10m,"
            "precipitation"
        ),
        "timezone": "UTC"
    }

    response = requests.get(
        API_URL,
        params=parameters,
        timeout=15
    )

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":

    try:

        weather = fetch_weather(
            40.7178,
            -74.0431
        )

        print("API request successful!")

        print(weather["current"])

    except requests.RequestException as error:

        print(f"API request failed: {error}")
