# URL Monitoring Tool

A lightweight Python application that monitors website availability by sending periodic HTTP requests and reporting each site's status.

## Features

* Monitor multiple URLs
* Configurable check interval
* Detect unavailable websites
* Simple console output
* Lightweight and easy to configure

## Project Structure

```
url-monitoring-tool/
├── monitor.py
├── config.py
├── requirements.txt
└── .gitignore
```

## Requirements

* Python 3.10+
* requests

## Installation

Install the required package:

```bash
pip install -r requirements.txt
```

## Configuration

Edit `config.py` to define the websites you want to monitor and how often they should be checked.

Example:

```python
URLS = [
    "https://example.com",
    "https://httpbin.org/status/200"
]

CHECK_INTERVAL = 60
```

## Running the Application

Start the monitor with:

```bash
python monitor.py
```

The application will continuously check each configured URL and display whether it is reachable or unavailable.

## Future Improvements

* Email notifications
* Discord or Slack alerts
* Response time monitoring
* Logging to file
* CSV report generation
* Dashboard interface
* Scheduled health reports
