# Port Scanner

Educational TCP port scanning project in Python.

## Description

This project provides a simple tool to scan ports on a target host or IP address. It checks for open ports from a list of common ports or a custom range, prints results to the console, and can save the output as text or JSON.

## Main files

- `main.py`: application entry point. Parses command-line arguments, resolves the host, and runs the scan.
- `scanner.py`: scanner logic. Attempts TCP connections on each port, identifies open ports, detects known service names, and tries to capture the HTTP banner.
- `requirements.txt`: project dependencies.
- `tests/test_scanner.py`: unit tests using `pytest` that verify scan behavior and host resolution.

## Features

- Concurrent TCP port scanning with threads.
- Support for default common ports, custom comma-separated lists (`80,443`), and ranges (`1-1024`).
- Save results to `.txt` or `.json` files.
- HTTP banner capture for open ports.
- Hostname resolution validation.

## Usage

Basic example:

```bash
python main.py example.com
```

Example with specific ports:

```bash
python main.py example.com -p 22,80,443
```

Example with a port range:

```bash
python main.py example.com -p 1-1024
```

Save results to JSON:

```bash
python main.py example.com -o result.json
```

## Requirements

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Dependencies:

- `colorama` for colored terminal output.
- `python-nmap` is included in `requirements.txt`, although the current code does not directly use `nmap`.
- `pytest` for running tests.

## Tests

Run the tests with `pytest`:

```bash
pytest tests/test_scanner.py
```

## Notes

- The `venv/.gitignore` file inside the virtual environment prevents Git from tracking the virtual environment files.
- This scanner is designed for educational and testing purposes, not for advanced audits or large-scale network scans.
