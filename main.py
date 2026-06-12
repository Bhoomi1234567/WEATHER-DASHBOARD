import sys
from weather_client import WeatherClient

def main():
    if len(sys.argv) < 2:
        print("Please enter a city name")
        return

    city = sys.argv[1]

    client = WeatherClient()
    result = client.get_current_weather(city)

    if "error" in result:
        print("Error:", result["error"])
    else:
        print("\nWeather Report")
        print("City:", result["city"])
        print("Temperature:", result["temperature"], "°C")
        print("Condition:", result["description"])

if __name__ == "__main__":
    main()