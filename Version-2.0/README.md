# Hedis v2.0
### A Mini Redis-Inspired Database

![Python](https://img.shields.io/badge/Python-3.14.6-blue?logo=python)
![Version](https://img.shields.io/badge/Version-2.0-red)
![Project](https://img.shields.io/badge/Project-Educational%20Database-green)
![Status](https://img.shields.io/badge/Status-on-progress-success)

---

**Made by Harshvardhan**

Hedis v2.0 is an improved version of my Python-based, Redis-inspired database project.

This version introduces the `UPDATE` command and improves command validation and error handling.

## What's New in Version 2.0?

- Added UPDATE command to modify existing values.
- Improved command validation.
- Added usage instructions for incorrect commands.
- Supports values containing spaces.
- Improved error messages for missing keys.
- Retained all commands from Version 1.0.

## Available Commands

| Command | Description |
|---|---|
| SET | Store a key-value pair |
| GET | Retrieve a value |
| UPDATE | Modify an existing value |
| DELETE | Delete a key |
| EXISTS | Check whether a key exists |
| SHOW | Display all stored data |
| EXIT | Close Hedis |

## Example

```text
Hedis> SET name Harshvardhan
OK

Hedis> GET name
Harshvardhan

Hedis> UPDATE name Developer
OK

Hedis> GET name
Developer

Hedis> EXISTS name
1
```

## Technologies Used

- Python
- Python Dictionaries
- Conditional Statements
- Loops
- String Handling

## How to Run

1. Install Python.
2. Download `hedis_v2.py`.
3. Open a terminal in the file's directory.
4. Run:

```bash
python hedis_v2.py
```

## Learning Objectives

This version helped me understand dictionary operations, command parsing, conditional logic, and basic database operations.

## Project Progress

- Version 1.0 — Basic database commands.
- Version 2.0 — Improved commands and UPDATE functionality.

More versions coming soon!

---

**Hedis — A learning project inspired by Redis.**
