
# Python Security Log Analyser

## About
A beginner-friendly Python cybersecurity project
that analyses login logs and identifies suspicious
login activity.

## Features
- Reads login records from a sample security log file.
- Validates log entries and identifies malformed records.
- Skips empty lines during log processing.
- Tracks successful and failed login attempts.
- Counts failed login attempts by IP address.
- Identifies suspicious IP addresses based on a configurable detection threshold.
- Generates and saves a security analysis report.

## Technologies
- Python
- Google Colab
- GitHub

## Project Structure
```text
python-security-log-analyser/
 ├── README.md
 ├── analyser.py
 ├── report.txt
 ├── security_analysis_report_01.ipynb
 └── logs/
    └── sample_logs.txt
```
## How It Works
The programme reads login records, analyses
login activity and identifies IP addresses
that reach the configured failed-login threshold.

It also generates a report containing login
statistics and suspicious activity findings.

## Project Status
In development.

## Disclaimer
This project uses synthetic sample logs
for educational purposes only.
