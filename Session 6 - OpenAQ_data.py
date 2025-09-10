import requests
import csv

API_KEY = "5f4e60a82e589a3bbdfb3b0527f9ba2e9b537fac1882cbdfa58cf7513c73c31c"
headers = {"X-API-Key": API_KEY}
locations_url = "https://api.openaq.org/v3/locations"
params = {
    "coordinates": "28.6139,77.2090", # Delhi
    "radius": 25000,
    "limit": 100,
    "page": 1,
}
response = requests.get(locations_url, headers=headers, params=params)
data = response.json()

print(f"Status code: {response.status_code}")
print("Locations found:", len(data.get("results", [])))

# Save to CSV
with open("delhi_locations.csv", mode="w", newline="", encoding="utf-8") as csvfile:
    fieldnames = ["id", "name", "latitude", "longitude", "parameters"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for loc in data.get("results", []):
        parameters = [sensor["parameter"]["name"] for sensor in loc.get("sensors", [])]
        writer.writerow({
            "id": loc.get("id"),
            "name": loc.get("name"),
            "latitude": loc.get("coordinates", {}).get("latitude"),
            "longitude": loc.get("coordinates", {}).get("longitude"),
            "parameters": ",".join(parameters),
        })
        print(f"Location: {loc['name']}")
        print(f"Parameters: {parameters}")
        print("---")

print("CSV file 'delhi_locations.csv' created successfully!")
