# Nmap Port Scanner

A Python command-line wrapper around Nmap for authorized host discovery, service detection, and simple report generation.

## Overview

This project runs Nmap scans from Python, presents findings in the terminal, and exports results to JSON and Markdown. It is designed for learning network reconnaissance in a controlled, permission-based environment.

## Features

- Accepts a target host from the command line.
- Supports custom Nmap scan arguments.
- Runs service/version detection where permitted.
- Exports scan results to `reports/`.
- Produces JSON and Markdown output for easy review.

## Requirements

- Python 3.9+
- Nmap installed and available in PATH
- `python-nmap`

Check Nmap is installed:

```bash
nmap --version
```

Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Basic scan:

```bash
python port_scanner.py scanme.nmap.org
```

Top 100 ports with service detection:

```bash
python port_scanner.py scanme.nmap.org --args "-sS -sV --top-ports 100"
```

## Output

Reports are saved in:

```text
reports/
```

## Responsible Use

Only scan systems you own or have explicit permission to assess. Unauthorized scanning can be disruptive and may violate policy or law.

## Portfolio Note

This repo demonstrates Python automation around an industry-standard security tool. The best next improvements would be input validation, safer default scan profiles, and tests around report generation.
