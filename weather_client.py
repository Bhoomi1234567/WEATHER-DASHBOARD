import os
import requests

class WeatherClient:
    def __init__(self):
        # 🔐 API key now secured using environment variable
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        self.base_url = "https://api.openweathermap.org/data/2.5"

    def get_current_weather(self, city):
        url = f"{self.base_url}/weather"

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()

            return {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "description": data["weather"][0]["description"]
            }

        elif response.status_code == 404:
            return {"error": "City not found"}

        elif response.status_code == 401:
            return {"error": "Invalid API key"}

        elif response.status_code == 429:
            return {"error": "API limit exceeded"}

        else:
            return {"error": f"Something went wrong ({response.status_code})"}

    def get_forecast(self, city):
        url = f"{self.base_url}/forecast"

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        response = requests.get(url, params=params)

        if response.status_code == 200:
            data = response.json()

            forecast_list = []

            for item in data["list"][::8]:
                forecast_list.append({
                    "date": item["dt_txt"],
                    "temp": item["main"]["temp"],
                    "description": item["weather"][0]["description"]
                })

            return forecast_list

        else:
            return {"error": "Forecast not available"}