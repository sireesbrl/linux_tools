# Linux Tools

A collection of Linux utilities, security tools, and system administration projects built while learning Linux, shell scripting, and cybersecurity.

The goal of this repository is to create practical command-line tools that demonstrate Linux internals, automation, and security concepts through real projects.

## Repository Structure

```text
.
├── LICENSE
├── README.md
└── linux-audit/
```

## Projects

### Linux Audit

A lightweight Linux security auditing tool written in Python.

**Features**

* Collects system information
* Enumerates human and system users
* Identifies sudo users
* Detects SUID files
* Finds world-writable files
* Checks world-writable directories and sticky bit protection
* Generates Markdown audit reports

Project directory:

```text
linux-audit/
```

See the project's README for installation, usage, and examples.

## Roadmap

Future tools planned for this repository include:

* Linux Audit (expanded)

  * Open ports
  * Running services
  * SSH configuration audit
  * Firewall audit
  * Cron job audit
  * Login history analysis
  * Installed package inventory
  * Disk usage reporting

* File utilities

  * Duplicate file finder
  * Directory size analyzer
  * Secure file shredder

* Networking tools

  * Port scanner
  * Network information utility
  * DNS lookup tool

* Log analysis tools

  * Authentication log parser
  * Failed login detector
  * System log summarizer

* Shell utilities

  * Backup scripts
  * Process monitoring
  * Service management helpers

## Purpose

This repository serves as a hands-on learning project covering:

* Linux command-line usage
* Python scripting
* System administration
* Linux security
* Automation
* Security auditing
* Software design and project organization

Each project is self-contained and focuses on solving a specific problem while following a modular and maintainable code structure.

## Requirements

Requirements vary by project. Refer to each project's README for installation and usage instructions.

## License

This repository is licensed under the MIT License. See the `LICENSE` file for details.
