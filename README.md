# Madurai Air Quality Map

A web dashboard that shows live air quality (PM2.5) and temperature for six locations in Madurai on an interactive map.

## Features

- Fetches live PM2.5 and temperature data from the free Open-Meteo API
- Flask backend that serves the data as JSON at `/api/data`
- Interactive Leaflet map with colour-coded circles (green, yellow, red)
- Click a circle to see the place name, PM2.5 and temperature
- Legend explaining the colours

## Tech stack

- Python, Flask, Requests
- HTML, CSS, JavaScript
- Leaflet.js and OpenStreetMap
- Git and GitHub

## How to run

1. Clone this repository
2. Create and activate a virtual environment:

        python -m venv venv
        venv\Scripts\activate

3. Install the packages:

        pip install flask requests

4. Start the server:

        python backend\app.py

5. Open http://127.0.0.1:5000 in your browser

## Limitations

- The data is a model estimate from Open-Meteo, not a street-level sensor reading
- Nearby places can show the same value, because the data comes in a grid several kilometres wide
- Only six fixed locations are covered

## Possible future work

- Real sensor data from OpenAQ or a custom ESP32 air quality sensor
- Temperature layer
- Cleaner-route finder using a pathfinding algorithm