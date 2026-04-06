import requests

def get_location(city):
    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
        response = requests.get(url)
        data = response.json()

        if "results" in data:
            result = data["results"][0]
            return result["latitude"], result["longitude"], result["name"]
        else:
            return None, None, None

    except Exception as e:
        print("Location error:", e)
        return None, None, None

def get_weather(city):

    lat, lon, name = get_location(city)

    if lat is None:
        return None

    try:
        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}"
            f"&current=temperature_2m,relative_humidity_2m,precipitation"
            f"&daily=et0_fao_evapotranspiration,precipitation_sum,"
            f"temperature_2m_max,temperature_2m_min"
            f"&timezone=Asia/Kolkata"
        )

        response = requests.get(url)
        data = response.json()

        current = data["current"]
        daily = data["daily"]

        return {
            "city": name,
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "rain": current["precipitation"],
            "et0": daily["et0_fao_evapotranspiration"][0],
            "rain_today": daily["precipitation_sum"][0],
            "temp_max": daily["temperature_2m_max"][0],
            "temp_min": daily["temperature_2m_min"][0],
        }

    except Exception as e:
        print("Weather API error:", e)
        return None

def generate_farming_advice(weather):

    advice = []

    if weather["et0"] > 4.5 and weather["rain_today"] < 3:
        advice.append("Irrigation needed")

    if weather["temp_max"] > 35:
        advice.append("High temperature, protect crops")

    if weather["humidity"] > 80:
        advice.append("High humidity → disease risk")

    if not advice:
        advice.append("Weather conditions are normal")

    return advice

#Test
if __name__ == "__main__":

    weather = get_weather("Chennai")

    if weather:
        print("\nWeather Data:")
        for k, v in weather.items():
            print(f"{k}: {v}")

        print("\nAdvice:")
        for tip in generate_farming_advice(weather):
            print("-", tip)