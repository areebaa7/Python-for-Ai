# Day 03 — Handling HTTP Responses

## Overview

Today I practised retrieving data from a REST API and handling the HTTP response using Python's Requests library.

The exercise uses [JSONPlaceholder](https://jsonplaceholder.typicode.com/), a testing API that provides sample data for practising API requests.

The main focus was understanding how to send a GET request, check the response status, parse JSON data and access individual fields.

## Code Implementation

```python
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

response = requests.get(
    f"{BASE_URL}/posts/1",
    timeout=10
)

response.raise_for_status()

conversation = response.json()

print("Conversation ID:", conversation["id"])
print("Title:", conversation["title"])
print("Content:", conversation["body"])
```

## Concepts Covered

### 1. Sending a GET Request

Used `requests.get()` to retrieve a specific post from the API.

- `BASE_URL` stores the API's base address.
- `/posts/1` identifies the resource to retrieve.
- `timeout=10` limits how long the request waits for a response.

### 2. Understanding the Response Object

The `requests.get()` function returns a Response object containing information about the server's response.

Important response attributes and methods:

| Attribute / Method | Purpose |
|---|---|
| `response.status_code` | Returns the HTTP status code |
| `response.headers` | Provides response headers |
| `response.text` | Returns the response body as text |
| `response.json()` | Parses JSON into Python data |
| `response.url` | Returns the request URL |
| `response.raise_for_status()` | Raises an exception for HTTP error responses |

### 3. Checking HTTP Status Codes

Used `response.raise_for_status()` to check whether the API returned an HTTP error.

For successful responses, execution continues normally. For client errors (4xx) and server errors (5xx), Requests raises an `HTTPError` exception.

Common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | OK — request successful |
| 201 | Created — resource created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

### 4. Parsing JSON Responses

Used `response.json()` to convert the JSON response body into a Python object.

In this example, the API returns a JSON object, which becomes a Python dictionary.

```python
conversation = response.json()
```

### 5. Accessing Response Data

Accessed individual fields using dictionary keys.

```python
conversation["id"]
conversation["title"]
conversation["body"]
```

This makes it possible to retrieve only the information required by the application.

## Key Takeaways

- A GET request retrieves information from an API.
- The Requests library returns a Response object.
- HTTP status codes indicate the result of a request.
- `raise_for_status()` helps identify unsuccessful HTTP responses.
- `response.json()` converts JSON data into Python objects.
- Dictionary keys provide access to individual fields.
- Setting a timeout helps prevent requests from waiting indefinitely.

## Practice Exercises

1. Print the HTTP status code.
2. Inspect the response headers.
3. Print the complete JSON response.
4. Change the post ID from `1` to `2` and compare the results.
5. Try requesting a post ID that does not exist and observe the exception raised by `raise_for_status()`.

## Tools Used

- Python
- Requests library
- JSONPlaceholder REST API
- VS Code

## Summary

This exercise strengthened my understanding of HTTP response handling in Python. I practised retrieving a resource, checking the response status, parsing JSON and accessing individual fields.

These concepts are important when building reusable API clients and connecting backend applications with external services.