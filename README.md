# Healthcare API Assessment

## Project Overview

This Python application retrieves patient records from the
DemoMed Healthcare API, calculates patient risk scores,
and generates three alert lists:

- High-risk patients
- Fever patients
- Data quality issues

## Features

- API authentication using environment variables
- Automatic pagination
- Handling inconsistent API response formats
- Retry logic with exponential backoff
- Blood pressure, temperature, and age risk scoring
- Invalid and missing data detection
- Duplicate patient verification
- Automated unit tests

## Installation

Install the required dependencies:

    pip install requests python-dotenv

Create a local .env file containing your API credentials.
Never commit the API key to the repository.

## Running the Application

    python main.py

## Running Automated Tests

    python -m unittest test_scoring -v

## How I verified this

I ran the application against the assessment API and
confirmed that it successfully retrieved 47 patient records
across three pages, with 47 unique patient IDs.

The application generated:

- 20 high-risk patients
- 9 fever patients
- 8 patients with data quality issues

All 12 automated unit tests passed.

I tested scoring boundaries, mixed blood pressure stages,
invalid values, missing fields, and alert generation.

I also verified that the application handled two different
API response structures during live execution.

With more time, I would add mocked API tests for rate
limiting, server failures, network timeouts, and unexpected
response structures.

## AI usage

I used ChatGPT to assist with implementation, debugging,
test development, and documentation.

An initial implementation assumed that every API response
contained a "data" key. During execution, I encountered
a KeyError because some responses used "patients" instead.

I corrected the extraction and pagination logic to handle
both response structures and verified the changes by
running the application again.

## Author

Moisoko Fofana
