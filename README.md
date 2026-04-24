# ops_check_suite

A small Python CLI tool for quick operational checks on a Linux server.

## Overview

`ops_check_suite` is a lightweight tool for collecting basic system status information after logging in to a server.

The first version focuses on a single command:

- `status`

This command gathers essential operational information and outputs it in Markdown format, so the result can be viewed in the terminal or saved as a report file.

## Features

- Show current date and hostname
- Show OS information
- Show uptime and load average
- Show memory usage
- Show disk usage
- Show logged-in users
- Show listening ports
- Show failed services
- Show recent error logs
- Save the result as a Markdown report

## Use case

This tool is intended for the first check when logging into an unfamiliar Linux server.

It helps collect basic information such as hostname, uptime, disk usage, memory usage, listening ports, and recent logs, so that the operator can quickly understand the current state of the server before making changes.

## Intended Environment

This tool is intended for Linux server operations.

It works best on systems that provide standard utilities such as:

- `uptime`
- `df`
- `free`
- `who`
- `ss`
- `systemctl`
- `journalctl`

## Current Command

### `status`

Collect and display basic system status information.

Example:

```bash
python main.py status
```
Save the result to a Markdown file:
```bash
python main.py status --output report.md
```

Example Output
```
# ops-check status report

## System
- Date: 2026-04-22 10:30:00 JST
- Hostname: web01
- OS: Linux 6.8.0 (x86_64)
- Load Average: 0.21 0.18 0.12

## Uptime
...snip...
````

## Project Goal

The goal of this project is to provide a simple operational entry point for checking a server's condition immediately after login.

The first release keeps the scope small and practical.
Additional commands may be added later, such as:
- `triage`
- `web`
- `log`

## Setup
````bash
python3 -m venv .venv
source .venv/bin/activate
python main.py status
````

## Notes

* Version 1 focuses on `status` only
* The tool is designed for Linux, not for general cross-platform use
* Some output depends on the commands available on the target server

## License

MIT
