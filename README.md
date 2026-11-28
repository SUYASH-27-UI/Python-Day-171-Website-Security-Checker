# Python-Day-171-Website-Security-Checker
# Python Day 171 – Website Security Header Checker

## Project Description
A Python tool that checks HTTP security headers of a website and generates a CSV report showing which important headers are present or missing.

## Features
- Check website response headers
- Identify important security headers
- Display present and missing headers
- Handle connection and HTTP errors
- Export results to CSV

## Security Headers Checked
- Strict-Transport-Security
- Content-Security-Policy
- X-Content-Type-Options
- X-Frame-Options
- Referrer-Policy

## Technologies Used
- Python
- urllib
- CSV
- HTTP

## Files
- `security_checker.py` – Main program
- `security_report.csv` – Generated report

## How to Run
`python security_checker.py`

## Concepts Learned
HTTP requests, response headers, URL handling, exception handling and CSV file operations.

## Note
Use this tool only to inspect websites you are authorized to assess. Missing headers alone do not establish a security vulnerability.
