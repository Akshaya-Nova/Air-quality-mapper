import requests

# Example location (Madurai). You can change these numbers later.
lat = 9.9252
lon = 78.1198

# 1. Ask the API for air quality (PM2.5)
air_url = "https://air-quality-api.open-meteo.com/v1/air-quality"
air = requests.get(air_url, params={"latitude": lat, "longitude": lon, "current": "pm2_5"}).json()

# 2. Ask the API for temperature
weather_url = "https://api.open-meteo.com/v1/forecast"
weather = requests.get(weather_url, params={"latitude": lat, "longitude": lon, "current": "temperature_2m"}).json()

# 3. Show the results
print("PM2.5:", air["current"]["pm2_5"])
print("Temperature:", weather["current"]["temperature_2m"])