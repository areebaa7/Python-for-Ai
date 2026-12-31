import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


# Coding example A — Retrieve and inspect data Concepts: GET, URL, response, status code, JSON.
response = requests.get(
    f"{BASE_URL}/posts",
    timeout=10
)

# Check whether the request succeeded
print("Status code:", response.status_code)

# Inspect the response headers
print("Content type:", response.headers.get("Content-Type"))

# Convert JSON response into Python objects
conversations = response.json()

# Display the first conversation
print(conversations[0])