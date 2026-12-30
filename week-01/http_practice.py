import requests
url = "https://api.github.com"
response = requests.get(url,
    headers={"Accept": "application/json"},
    timeout=10
    )
print("Status:", response.status_code)
print("Response headers:", response.headers)
print("Response body:", response.json())

#using query parameters
import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 48.8566,
    "longitude": 2.3522,
    "current": "temperature_2m,wind_speed_10m"
}

response = requests.get(
    url,
    params=params,
    timeout=10
)

print("Final URL:", response.url)
print("Status:", response.status_code)

response.raise_for_status()

data = response.json()

print("Current weather:", data["current"])

#handling errors
import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 33.6844,
    "longitude": 73.0479,
    "current": "temperature_2m"
}

try:
    response = requests.get(
        url,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    temperature = data["current"]["temperature_2m"]

    print(f"Temperature in Islamabad: {temperature}°C")

except requests.exceptions.Timeout:
    print("The API request timed out.")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)

except requests.exceptions.RequestException as error:
    print("Request failed:", error)

except (KeyError, ValueError) as error:
    print("Unexpected response format:", error)