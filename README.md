# Network Scanner Tool

A Python-based network scanner that checks a target IP address for open ports and identifies common services.

## Features

- Scans a user-defined IP address
- Checks a custom port range
- Identifies common service names for open ports
- Saves scan results as JSON

## Tech Stack

- Python 3
- Socket library
- JSON

## Purpose

This project was built to demonstrate practical networking, scripting, and security fundamentals relevant to IT support, system administration, and entry-level cybersecurity roles.

## Project Structure

```bash
network-scanner-tool/
├─ README.md
├─ .gitignore
├─ requirements.txt
├─ scanner/
│  ├─ scanner.py
│  └─ services.py
├─ results/
├─ docs/