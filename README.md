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

## Current Code Improvements

- Added target validation to reject shell-style characters.
- Added automatic output directory creation for reports.
- Cleaned the Markdown report disclaimer text.
- Added unit tests for target validation.

## Testing

```bash
python -m unittest discover -v
```

## Employer Review

| Area | Evidence |
| --- | --- |
| Role relevance | Junior Penetration Tester / Cyber Security Analyst / Network Security |
| Main security lesson | Reconnaissance output should be controlled, documented, and converted into useful reports |
| Defensive value | Shows Nmap familiarity, CLI automation, service discovery, and report generation |
| Safe scope | Authorized scanning only; default usage should target owned labs or permitted systems |

## Professional Hardening Ideas

- Add strict target validation and clear warnings before scans run.
- Add safe scan profiles such as `quick`, `service-detect`, and `full-authorized`.
- Add timeouts and error handling for unreachable hosts.
- Add unit tests for report formatting and argument parsing.
- Add example reports that show how findings would be explained to stakeholders.

## Interview Talking Points

- Difference between discovery, service detection, and aggressive scanning.
- Why permission and scope matter before running Nmap.
- How scan results become remediation priorities.
- How Python can turn raw command output into repeatable reports.
