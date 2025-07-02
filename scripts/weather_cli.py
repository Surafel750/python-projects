"""Get current weather from the terminal using OpenWeatherMap API."""
import os
import sys
import requests

API_KEY = os.getenv('OPENWEATHER_API_KEY', '')
BASE_URL = 'https://api.openweathermap.org/data/2.5/weather'


def get_weather(city: str) -> None:
    if not API_KEY:
        print("Set OPENWEATHER_API_KEY environment variable first.")
        print("Get a free key at: https://openweathermap.org/api")
        return
    try:
        resp = requests.get(BASE_URL, params={'q': city, 'appid': API_KEY, 'units': 'metric'}, timeout=10)
        resp.raise_for_status()
        d = resp.json()
        print(f"\n🌍  {d['name']}, {d['sys']['country']}")
        print(f"🌡️   {d['main']['temp']}°C  (feels like {d['main']['feels_like']}°C)")
        print(f"💧  Humidity: {d['main']['humidity']}%")
        print(f"🌬️   Wind: {d['wind']['speed']} m/s")
        print(f"☁️   {d['weather'][0]['description'].title()}\n")
    except requests.HTTPError as e:
        print(f"City '{city}' not found." if resp.status_code == 404 else f"API error: {e}")
    except requests.ConnectionError:
        print("No internet connection.")


if __name__ == '__main__':
    city = ' '.join(sys.argv[1:]) if len(sys.argv) > 1 else input("Enter city: ")
    get_weather(city)
