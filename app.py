from flask import Flask, request
from weather_client import WeatherClient

app = Flask(__name__)
client = WeatherClient()

@app.route("/", methods=["GET", "POST"])
def home():
    weather_html = ""
    error_html = ""
    forecast_html = ""

    if request.method == "POST":
        city = request.form.get("city")

        if city:
            result = client.get_current_weather(city)
            forecast = client.get_forecast(city)

            # CURRENT WEATHER
            if "error" in result:
                error_html = f"<p style='color:red'>{result['error']}</p>"
            else:
                weather_html = f"""
                    <h2>{result['city']}</h2>
                    <p>🌡 Temperature: {result['temperature']} °C</p>
                    <p>☁ Condition: {result['description']}</p>
                """

            # FORECAST
            if isinstance(forecast, list):
                forecast_html = "<h3>📅 5-Day Forecast</h3>"
                for f in forecast:
                    forecast_html += f"""
                        <p>📌 {f['date']} | 🌡 {f['temp']} °C | ☁ {f['description']}</p>
                    """
        else:
            error_html = "<p style='color:red'>Please enter a city name</p>"

    return f"""
<!DOCTYPE html>
<html>
<head>
    <title>Weather Dashboard</title>

    <style>
        body {{
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #74ebd5, #ACB6E5);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
        }}

        .container {{
            background: white;
            width: 600px;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0px 10px 25px rgba(0,0,0,0.2);
            text-align: center;
        }}

        h1 {{
            color: #333;
            margin-bottom: 20px;
        }}

        input {{
            width: 70%;
            padding: 12px;
            border: 1px solid #ccc;
            border-radius: 10px;
            font-size: 16px;
        }}

        button {{
            padding: 12px 20px;
            border: none;
            border-radius: 10px;
            background: #4CAF50;
            color: white;
            font-size: 16px;
            cursor: pointer;
        }}

        button:hover {{
            background: #45a049;
        }}

        .weather {{
            margin-top: 20px;
            padding: 15px;
            background: #f4f4f4;
            border-radius: 10px;
        }}

        .forecast {{
            margin-top: 20px;
            padding: 15px;
            background: #f9f9f9;
            border-radius: 10px;
            text-align: left;
        }}
    </style>
</head>

<body>

<div class="container">
    <h1>🌤 Weather Dashboard</h1>

    <form method="POST">
        <input name="city" placeholder="Enter City Name" required>
        <button type="submit">Search</button>
    </form>

    <div class="weather">
        {weather_html}
        {error_html}
    </div>

    <div class="forecast">
        {forecast_html}
    </div>

</div>

</body>
</html>
"""

if __name__ == "__main__":
    app.run(debug=True)