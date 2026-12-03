const map = L.map("map").setView([9.9252, 78.1198], 12);

L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
  attribution: "&copy; OpenStreetMap contributors",
  maxZoom: 19
}).addTo(map);

function colorFor(pm25) {
  if (pm25 <= 12) return "green";
  if (pm25 <= 35) return "gold";
  return "red";
}

fetch("/api/data")
  .then(response => response.json())
  .then(places => {
    places.forEach(place => {
      L.circleMarker([place.lat, place.lon], {
        radius: 14,
        color: colorFor(place.pm25),
        fillColor: colorFor(place.pm25),
        fillOpacity: 0.7
      })
        .addTo(map)
        .bindPopup(
          `<b>${place.name}</b><br>PM2.5: ${place.pm25}<br>Temperature: ${place.temp} °C`
        );
    });
  })
  .catch(error => console.log("Error:", error));