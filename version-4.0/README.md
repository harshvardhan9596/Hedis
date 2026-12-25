# Hedis v4.0 – A Mini Redis-Inspired Database

**A modular Python-based key-value database with persistent storage, backup and restore functionality.**

![Python](https://img.shields.io/badge/Python-3.14.6-blue?logo=python)
![Version](https://img.shields.io/badge/Version-4.0-red)
![Project](https://img.shields.io/badge/Project-Educational%20Database-green)
![Status](https://img.shields.io/badge/Status-Completed-success)

---

## About Hedis

Hedis is a mini Redis-inspired database developed using Python as a personal learning and software development project.

The project started with a simple Python dictionary and gradually evolved into a database application with command processing, persistent JSON storage, error handling, backup and restore functionality.

**Hedis v4.0 introduces modular programming**, separating the application into multiple Python files to make the code easier to understand, maintain, test and extend.

Instead of keeping the entire application in one Python file, Hedis v4.0 separates command operations, database storage and exception handling into dedicated modules.

## What's New in v4.0?

The fourth version focuses on improving the internal architecture of Hedis.

Major improvements include:

- Modular project architecture.
- Separation of command operations.
- Dedicated database storage module.
- Custom exception handling.
- Improved code organisation and maintainability.
- Database backup functionality.
- Database restore functionality.
- Persistent JSON-based storage.
- Better separation of responsibilities between Python files.

## Features

| Feature | Description |
|---|---|
| SET | Store a key-value pair. |
| GET | Retrieve a stored value. |
| UPDATE | Update an existing value. |
| DELETE | Delete a stored key. |
| EXISTS | Check whether a key exists. |
| SHOW | Display database contents. |
| RENAME | Rename an existing key. |
| KEYS | Display all stored keys. |
| COUNT | Count stored keys. |
| CLEAR | Clear the database. |
| BACKUP | Create a database backup. |
| RESTORE | Restore database data from a backup. |

*Note: SAVE and LOAD operations are handled through the storage module. Their exact command availability depends on the main program implementation.*

## Project Architecture

Hedis v4.0 uses a modular architecture.

```text
Hedis_v4.0/
│
├── hedis.py
│
├── commands.py
│
├── storage.py
│
├── errors.py
│
├── data/
│   ├── hedis_data.json
│   └── hedis_backup.json
│
└── README.md
```

### Module Responsibilities

**1. hedis.py – Main Application**

- Entry point of the application.
- Imports required modules.
- Initializes the database.
- Loads stored data.
- Accepts user commands.
- Controls command execution.

**2. commands.py – Command Operations**

- Contains database command functions.
- Performs key-value operations.
- Handles command-related validation.
- Returns operation results.

**3. storage.py – Database Storage**

- Loads database information.
- Saves database information.
- Creates database backups.
- Restores database backups.
- Handles JSON file operations.

**4. errors.py – Exception Handling**

- Defines custom exceptions.
- Provides structured error handling.
- Helps separate application errors from storage errors.

## How Hedis Works

The application follows a modular execution process:

```text
          USER
            |
            v
         hedis.py
            |
      COMMAND INPUT
            |
            v
       commands.py
            |
            v
     PYTHON DICTIONARY
            |
            v
        storage.py
            |
            v
     JSON DATABASE FILE
```

The error module provides custom exceptions used by the application.

## Technologies Used

- **Python:** Main programming language.
- **JSON:** Database persistence.
- **Python Dictionaries:** In-memory key-value storage.
- **OS and File Handling:** File management.
- **Exception Handling:** Error management.
- **Modular Programming:** Separation of application components.

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/harshvardhan9596/Hedis.git
```

### 2. Navigate to the Project Folder

```bash
cd Hedis
```

### 3. Run the Application

```bash
python hedis.py
```

Make sure you are running the v4.0 project directory and that its required Python files are present.

## Learning Outcomes

Developing Hedis v4.0 helped explore:

- Modular programming in Python.
- Functions and module imports.
- Database architecture fundamentals.
- Key-value data management.
- JSON serialization and deserialization.
- File handling and persistent storage.
- Backup and restore mechanisms.
- Custom exceptions.
- Software organisation and maintainability.

## Version Evolution

| Version | Major Development |
|---|---|
| v1.0 | Basic key-value database and command execution. |
| v2.0 | UPDATE functionality and improved validation. |
| v3.0 | JSON-based persistent storage and additional commands. |
| v4.0 | Modular architecture, custom exceptions, backup and restore. |

## Future Development

Potential improvements for future versions:

- Graphical user interface.
- Advanced search capabilities.
- Improved database security.
- More efficient storage mechanisms.
- Additional database operations.
- Performance optimisation.

These are future development possibilities, not claims about implemented v4.0 functionality.

## Project Information

**Project:** Hedis – A Mini Redis-Inspired Database  
**Version:** 4.0  
**Developed by:** Harshvardhan Uday Gaikwad  
**Education:** B.Tech Computer Science, Second Year  
**Language:** Python  
**Category:** Educational Database Development Project

## Disclaimer

Hedis is an educational database project developed for learning and experimentation.

It is inspired by the command-based interaction style of Redis but is not affiliated with Redis, does not implement the Redis protocol and is not intended to replace production database systems.

---

**Built with Python. Developed to understand databases, one version at a time.**
