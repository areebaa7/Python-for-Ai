# Day 03 — HTTP Response Handling

## Overview

Day 03 focused on understanding HTTP responses and retrieving structured data from a REST API using Python.

I worked with the JSONPlaceholder API to retrieve an individual post, inspect the server response and extract specific fields from the returned JSON data.

The objective was to understand how Python applications communicate with APIs and process the information returned by a server.

## Learning Objectives

- Understand how HTTP responses work.
- Retrieve a resource using a GET request.
- Understand the Requests Response object.
- Inspect HTTP status codes and response headers.
- Handle unsuccessful HTTP responses.
- Parse JSON responses into Python objects.
- Access specific fields from API response data.

## Implementation

Created a Python script to retrieve an individual post from the JSONPlaceholder API.

**API Endpoint:**

`https://jsonplaceholder.typicode.com/posts/1`

**HTTP Method:** GET

The implementation performs the following operations:

1. Sends a GET request to retrieve post ID 1.
2. Sets a request timeout of 10 seconds.
3. Checks the HTTP response using `raise_for_status()`.
4. Parses the returned JSON data into a Python dictionary.
5. Extracts and displays the post ID, title and content.

**Python file:** `http_practice.py` (or the relevant Day 03 script containing this implementation).

## Concepts Learned

### 1. HTTP Response Object

A response object is returned when a request is made using the Requests library.

It provides access to information returned by the server, including:

- Status code
- Response headers
- Response body
- Request URL

### 2. HTTP Status Codes

HTTP status codes indicate the result of a request.

| Status Code | Description |
|---|---|
| 200 | OK — Request successful |
| 201 | Created — Resource created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

### 3. Response Error Handling

Learned how `raise_for_status()` checks HTTP responses and raises an `HTTPError` when the server returns a 4xx or 5xx status code.

This helps identify failed requests before attempting to process the response data.

### 4. JSON Response Parsing

Learned how to convert JSON response data into Python objects using the Requests library.

A JSON object is converted into a Python dictionary, while a JSON array is converted into a list.

### 5. Accessing API Response Fields

Practised retrieving individual values from a JSON response using dictionary keys.

The exercise extracted:

- Post ID
- Post title
- Post content

### 6. Request Timeout

Used a 10-second timeout to limit how long the application waits for the API response.

This is important when building reliable applications that communicate with external services.

## Tools and Technologies

- Python
- Requests library
- JSONPlaceholder API
- Visual Studio Code
- Git and GitHub

## Practice and Validation

The following areas were covered during the exercise:

- Retrieved a specific post using its ID.
- Checked the HTTP response status.
- Inspected response headers.
- Parsed the JSON response.
- Extracted selected fields from the returned data.
- Reviewed the behaviour of HTTP error handling.
- Explored how changing the post ID affects the returned resource.

## Key Takeaways

- HTTP responses provide the information required to determine whether an API request succeeded.
- The Requests library makes it straightforward to communicate with REST APIs.
- Status codes and response headers are useful when debugging API communication.
- JSON parsing allows API data to be processed using Python data structures.
- Error handling and request timeouts are important parts of reliable API development.

## Resources

- [Requests Documentation](https://requests.readthedocs.io/en/latest/)
- [JSONPlaceholder](https://jsonplaceholder.typicode.com/)
- [MDN — HTTP Response Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)

## Note

JSONPlaceholder is a testing API that provides sample resources for development and practice. It is not a production database, and its write operations are simulated.

---

**Day 03 completed:** Practised HTTP response handling, JSON parsing, status-code inspection and extracting structured data from a REST API.