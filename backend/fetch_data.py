import requests

# A list of places in Madurai. Each has a name, latitude and longitude.
locations = [
    {"name": "Meenakshi Temple", "lat": 9.9195, "lon": 78.1193},
    {"name": "Madurai Junction", "lat": 9.9252, "lon": 78.1198},
    {"name": "Mattuthavani", "lat": 9.9467, "lon": 78.1627},
    {"name": "Thiruparankundram", "lat": 9.8786, "lon": 78.0714},
    {"name": "Anna Nagar", "lat": 9.9340, "lon": 78.1450},
    {"name": "Vilangudi", "lat": 9.9650, "lon": 78.0950},
]

AIR_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_data():
    results = []
    for place in locations:
        air = requests.get(AIR_URL, params={"latitude": place["lat"], "longitude": place["lon"], "current": "pm2_5"}).json()
        weather = requests.get(WEATHER_URL, params={"latitude": place["lat"], "longitude": place["lon"], "current": "temperature_2m"}).json()
        results.append({
            "name": place["name"],
            "lat": place["lat"],
            "lon": place["lon"],
            "pm25": air["current"]["pm2_5"],
            "temp": weather["current"]["temperature_2m"],
        })
    return results


if __name__ == "__main__":
    for item in get_data():
        print(item["name"], "| PM2.5:", item["pm25"], "| Temp:", item["temp"])