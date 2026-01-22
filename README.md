@"
# Nmap Port Scanner (Python)

A Python-based port scanning tool that uses Nmap to identify open ports and running services on a target host. Results are shown in the terminal and exported to JSON and Markdown reports.

## Features
- TCP SYN + service/version detection (-sS -sV)
- Target + scan args via CLI
- Exports: JSON + Markdown reports

## Requirements
- Python 3.9+
- Nmap installed and available in PATH (`nmap --version`)
- Python dependency: python-nmap

## Install
pip install -r requirements.txt

## Usage
Basic:
py port_scanner.py scanme.nmap.org

Top 100 ports:
py port_scanner.py scanme.nmap.org --args "-sS -sV --top-ports 100"

## Output
Reports saved to the `reports/` folder.

## Disclaimer
Educational use and authorised testing only. Do not scan systems without permission.
"@ | Set-Content README.md
