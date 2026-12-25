# Hedis v3.0
### A Mini Redis-Inspired Database

![Python](https://img.shields.io/badge/Python-3.14.6-blue?logo=python)
![Version](https://img.shields.io/badge/Version-3.0-red)
![Project](https://img.shields.io/badge/Project-Educational%20Database-green)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

**Author:** Harshvardhan Uday Gaikwad

**Language:** Python

**Version:** 3.0

---

## About Hedis

Hedis is a Python-based, Redis-inspired database project developed to understand database fundamentals, command-line interfaces, data management, and persistent storage.

Version 3.0 introduces JSON-based storage, allowing database records to remain available even after the application is closed.

## Features

- SET – Store key-value pairs.
- GET – Retrieve stored values.
- DELETE – Remove a key.
- EXISTS – Check whether a key exists.
- SHOW – Display all stored records.
- UPDATE – Modify existing values.
- RENAME – Rename an existing key.
- KEYS – Display all stored keys.
- COUNT – Count stored keys.
- CLEAR – Remove all stored records.
- SAVE – Manually save database records.
- LOAD – Load database records.
- EXIT – Close Hedis.

## New in Version 3.0

- JSON-based persistent storage.
- Automatic database loading at startup.
- Automatic saving after data modifications.
- Manual SAVE and LOAD commands.
- Database structure validation.
- Corrupted database file detection.
- Improved storage error handling.

## Technologies Used

- Python 3
- JSON module
- Python Dictionaries
- File Handling
- Exception Handling

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the Version-3.0 directory.
4. Run the following command:

```bash
python hedis_v3.py
```

## Storage

Hedis uses a JSON file named `hedis_data.json` to store database records persistently.

The file is automatically created when data is saved.

## Learning Outcomes

Through this version, I learned:

- How JSON works.
- How to store data in files.
- How to load previously saved data.
- How persistent storage works.
- How to handle file-related errors.
- How to validate stored database information.

## Developer

**Harshvardhan Uday Gaikwad**

Hedis is an educational project developed as part of my Python and database development learning journey.

---

*Hedis – Learning how databases work, one version at a time.*
