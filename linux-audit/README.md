# Linux Audit Tool

A lightweight Linux security auditing tool written in Python.

The project collects information about a Linux system, displays the results in the terminal, and generates a Markdown report.

This project is intended for learning Linux internals, system administration, and basic security auditing.

---

## Features

- System information
- Human and system users
- Sudo users
- SUID file discovery
- World-writable file detection
- World-writable directory detection
- Markdown report generation

---

## Project Structure

```text
.
├── audit.py
├── audit/
│   ├── __init__.py
│   ├── console.py
│   ├── permissions.py
│   ├── report.py
│   ├── system.py
│   ├── users.py
│   └── utils.py
├── reports/
└── README.md
```

---

## Requirements

- Python 3.10+
- Linux

No third-party packages are required.

---

## Usage

Clone the repository.

```bash
git clone <repository-url>
cd linux-audit-tool
```

Run the audit.

```bash
python3 audit.py
```

---

## Example Output

```text
System Information
==================

Hostname : workstation
OS       : Linux
Kernel   : 6.17.0

Human Users (1)
===============

Username    UID   Home
----------------------------
alice       1000  /home/alice
```

A Markdown report will be created automatically.

```text
reports/
└── audit_2026-07-18_14-23-11.md
```

---

## Current Checks

### System

- Hostname
- Operating System
- Kernel Version

### Users

- Human users
- System users
- Sudo users

### Permissions

- SUID files
- World-writable files
- World-writable directories
- Sticky bit detection

---

## Planned Features

- Open listening ports
- Running services
- Firewall status
- SSH configuration audit
- Cron jobs
- Login history
- Failed login detection
- Disk usage
- JSON export
- HTML reports

---

## License

MIT