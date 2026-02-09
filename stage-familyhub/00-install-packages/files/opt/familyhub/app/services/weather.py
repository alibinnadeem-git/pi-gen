import os
import requests

WEATHER_API_KEY = os.environ.get("WEATHER_API_KEY", "")
WEATHER_CITY = os.environ.get("WEATHER_CITY", "San Jose,CA")

def get_weather_brief():
    if not WEATHER_API_KEY:
        return {"ok": False, "summary": "Weather: (configure key)", "temp": None}
    try:
        r = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": WEATHER_CITY, "appid": WEATHER_API_KEY, "units": "imperial"},
            timeout=4,
        )
        data = r.json()
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        return {"ok": True, "summary": f"{WEATHER_CITY}: {desc}", "temp": temp}
    except Exception:
        return {"ok": False, "summary": "Weather unavailable", "temp": None}
