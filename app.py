from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "f80221ae6b344618ef4c8aa82ef01dc9"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")

        # Step 1: Get latitude and longitude using Geo API
        geo_url = (
            f"http://api.openweathermap.org/geo/1.0/direct"
            f"?q={city}&limit=1&appid={API_KEY}"
        )
        geo_response = requests.get(geo_url).json()

        if not geo_response:
            error = "City not found"
        else:
            lat = geo_response[0]["lat"]
            lon = geo_response[0]["lon"]

            # Step 2: Get weather using lat & lon
            weather_url = (
                f"https://api.openweathermap.org/data/2.5/weather"
                f"?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
            )
            weather_response = requests.get(weather_url).json()

            weather_data = {
                "city": city,
                "temperature": weather_response["main"]["temp"],
                "humidity": weather_response["main"]["humidity"],
                "description": weather_response["weather"][0]["description"].title(),
                "wind": weather_response["wind"]["speed"]
            }

    return render_template("index.html", weather=weather_data, error=error)

if __name__ == "__main__":
    app.run(debug=True)
