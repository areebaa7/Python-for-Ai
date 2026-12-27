# Week 1 — Day 2: Python API Integration & Data Analysis

## Overview

Day 2 focused on applying Python to practical data workflows: retrieving information from REST APIs, processing structured data, analysing tabular datasets, visualising trends, and exporting results into reusable file formats.

The work combines Python programming fundamentals with introductory data engineering and API-integration skills.

## Learning Objectives

- Make HTTP GET requests to a public REST API.
- Pass query parameters to an API and interpret JSON responses.
- Write reusable functions with parameters and return values.
- Work with dates and time intervals using Python's `datetime` module.
- Load, inspect, transform, and export tabular data with Pandas.
- Create data visualisations with Matplotlib.
- Save processed data in CSV, JSON, and Excel formats.
- Create output directories programmatically.

## Technologies and Libraries

| Technology / Library | Application |
|---|---|
| Python | Core programming language |
| `requests` | Sending HTTP GET requests to REST APIs |
| Open-Meteo API | Retrieving weather information |
| `json` | Working with JSON-formatted API data |
| `pandas` | Data loading, transformation, analysis, and export |
| `matplotlib` | Creating and saving data visualisations |
| `datetime` | Date arithmetic and formatting |
| `timedelta` | Calculating date ranges |
| `os` | Directory creation and file-system operations |
| CSV | Reading and writing tabular data |
| Excel (`.xlsx`) | Exporting processed datasets |
| JSON | Exporting structured records |

## Projects and Practical Work

### 1. Weather Data Retrieval Through a REST API

**Objective:** Retrieve current weather information from the Open-Meteo API using geographic coordinates.

**Implemented:**
- Constructed an API endpoint using latitude and longitude query parameters.
- Sent HTTP GET requests with the `requests` library.
- Parsed the response using `.json()`.
- Extracted the current 2-metre temperature from the response.
- Retrieved weather information for Islamabad.

**Concepts practised:** REST APIs, HTTP GET, query parameters, JSON parsing, nested dictionaries, and data extraction.

### 2. Reusable Weather Retrieval Function

**Objective:** Make weather retrieval reusable across multiple locations.

**Implemented:**
- Created a `get_weather(latitude, longitude)` function.
- Passed coordinates as function parameters.
- Returned the temperature instead of printing it inside the function.
- Reused the function for Paris, London, and Tokyo.

**Concepts practised:** Function definition, parameters, return values, code reuse, and keyword/positional arguments.

### 3. Python Functions: `print()` vs `return`

**Objective:** Understand the difference between displaying a result and returning a value for further processing.

**Practised:**
- Functions that print results.
- Functions that return results.
- Storing returned values in variables.
- Calling methods on returned strings.
- Returning multiple values from a function and unpacking them into variables.
- Calculating areas and finding minimum and maximum values.

**Concepts practised:** Function design, return values, `None`, tuples, tuple unpacking, and reusable logic.

### 4. Weather Data Processing and Visualisation

**Objective:** Build a small data workflow around daily weather observations.

**Implemented:**
- Worked with date ranges using `datetime` and `timedelta`.
- Formatted dates for API query parameters.
- Retrieved daily maximum and minimum temperature fields.
- Created a Pandas DataFrame from the returned data.
- Converted date strings into datetime values.
- Plotted maximum and minimum temperature trends using Matplotlib.
- Added chart titles, axis labels, legends, markers, and rotated date labels.
- Saved the visualisation as `weather_chart.png`.
- Exported the processed DataFrame to CSV.

**Concepts practised:** Date arithmetic, JSON-to-DataFrame transformation, datetime conversion, line charts, chart formatting, and data export.

### 5. Sales Data Analysis and Multi-format Export

**Objective:** Analyse a sales CSV file and export the enriched dataset.

**Implemented:**
- Loaded `sales.csv` into a Pandas DataFrame.
- Inspected the dataset and its dimensions using `head()`, `shape`, and DataFrame output.
- Calculated each row's sales total using quantity multiplied by price.
- Added the result as a new `total` column.
- Created an output directory if it did not already exist.
- Exported the processed data into JSON, Excel, and CSV formats.

**Concepts practised:** CSV ingestion, DataFrame inspection, vectorised calculations, derived columns, directory management, and multi-format data export.

## Example Project Structure

The following is a suggested organisation for the Day 2 work. Keep your actual filenames if they differ.

```text
python-for-ai/
└── week-01/
    └── day-02/
        ├── README.md
        ├── weather-api/
        │   ├── current_weather.py
        │   └── multi_city_weather.py
        ├── weather-analysis/
        │   ├── weather_analysis.py
        │   ├── data/
        │   └── output/
        └── sales-analysis/
            ├── analyzer.py
            ├── data/
            │   └── sales.csv
            └── output/
                ├── sales_data.json
                ├── sales_data.xlsx
                └── sales_with_totals.csv
```

## Key Technical Takeaways

1. **API integration:** An application can retrieve external information through HTTP requests and consume structured JSON responses.
2. **Reusable functions:** Functions that return values are easier to reuse in larger workflows than functions that only print results.
3. **Data transformation:** Pandas makes it possible to transform raw tabular data into enriched datasets through concise operations.
4. **Data visualisation:** Matplotlib can turn time-series data into charts that make trends easier to inspect.
5. **Date handling:** `datetime` and `timedelta` support date arithmetic and API-compatible date formatting.
6. **Data interchange:** CSV, JSON, and Excel exports support different downstream tools and workflows.
7. **File-system operations:** Python can create directories and save generated outputs programmatically.

## Skills Demonstrated

- Python fundamentals and functions
- REST API consumption
- HTTP GET requests
- JSON response parsing
- Pandas DataFrame operations
- Data cleaning and transformation fundamentals
- Time-series data handling
- Data visualisation with Matplotlib
- CSV, JSON, and Excel file handling
- Basic file-system automation

## Important Engineering Improvements to Practise Next

The exercises above are introductory implementations. Before treating them as production-ready components, improve them by adding:

- HTTP timeouts and `response.raise_for_status()`.
- Exception handling for network errors and unexpected API responses.
- Input validation for latitude and longitude.
- Environment-independent paths using `pathlib`.
- Explicit output directories instead of relying on the terminal's current working directory.
- Type hints and clear function documentation.
- Unit tests for data transformations and utility functions.
- Logging instead of relying exclusively on `print()` statements.

**Data/API note:** The Open-Meteo forecast and historical archive endpoints serve different purposes. For historical date ranges, verify that the appropriate historical API endpoint is used. Also check the API's returned timestamps and timezone before interpreting daily observations.

## Running the Work

Install the libraries used by the exercises in your active virtual environment:

```bash
python -m pip install requests pandas matplotlib openpyxl
```

Run an individual script from its directory, or use paths built with `pathlib` so that scripts do not depend on the terminal's current working directory.

Example:

```bash
python analyzer.py
```

## Day 2 Completion Checklist

- [x] Sent HTTP GET requests to a public weather API.
- [x] Parsed JSON API responses.
- [x] Created a reusable function for multiple cities.
- [x] Practised `print()` versus `return`.
- [x] Returned and unpacked multiple values.
- [x] Used `datetime` and `timedelta`.
- [x] Created a Pandas DataFrame from weather data.
- [x] Visualised temperature data using Matplotlib.
- [x] Saved a chart as a PNG file.
- [x] Loaded and transformed a sales CSV dataset.
- [x] Exported processed data to CSV, JSON, and Excel.

---

**Learning log:** Week 1 — Day 2  
**Focus:** Python API integration, functions, data processing, visualisation, and file exports.
