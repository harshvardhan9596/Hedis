# Hedis – A Mini Redis-Inspired Database

### Building a Database from Scratch Using Python

![Python](https://img.shields.io/badge/Python-3.14.6-blue?logo=python)
![Project](https://img.shields.io/badge/Project-Hedis-blue)
![Development](https://img.shields.io/badge/Development-Version%20by%20Version-success)
![Category](https://img.shields.io/badge/Category-Database%20Engineering-orange)

---

## About the Project

**Hedis** is a Mini Redis-Inspired Database developed using Python as a personal learning and software development project.

The project explores how a database application works internally by building one step by step, starting from a simple Python dictionary and gradually introducing database operations, persistent storage, modular architecture, error handling and advanced functionality.

Hedis is developed version by version, with every release introducing improvements in functionality, code organisation and database architecture.

The main objective is to understand database fundamentals through practical implementation rather than simply using an existing database system.

## Project Evolution

Hedis has evolved through multiple development stages.

<details>
<summary><b>Hedis v1.0 – Basic Database Foundation</b></summary>

The first version established the foundation of the Hedis database.

**Features:**
- Basic key-value storage using Python dictionaries.
- SET command.
- GET command.
- DELETE command.
- EXISTS command.
- SHOW command.
- Interactive command-line interface.
- Basic command processing.

**Key Learning:** Python dictionaries, variables, conditions, loops and user input.

</details>

<details>
<summary><b>Hedis v2.0 – Improved Database Operations</b></summary>

The second version improved the command system and introduced additional database functionality.

**Improvements:**
- UPDATE command.
- Improved command validation.
- Better error messages.
- Improved handling of values containing spaces.
- Better command-processing logic.
- Improved program structure.

**Key Learning:** Functions, validation, string manipulation and error handling.

</details>

<details>
<summary><b>Hedis v3.0 – Persistent Database Storage</b></summary>

The third version introduced persistent storage, allowing database information to survive program restarts.

**Major Features:**
- JSON-based database persistence.
- Automatic database loading.
- Automatic database saving.
- SAVE command.
- LOAD command.
- RENAME command.
- KEYS command.
- COUNT command.
- CLEAR command.
- Data validation.
- Exception handling.

**Key Learning:** JSON serialization, file handling, Python functions and exception handling.

</details>

<details>
<summary><b>Hedis v4.0 – Modular Database Architecture</b></summary>

The fourth version introduced a modular architecture by separating the application into multiple Python files.

**Major Improvements:**
- Modular programming architecture.
- Separate command module.
- Dedicated storage module.
- Custom exception module.
- Improved code organisation.
- Database backup functionality.
- Database restore functionality.
- Persistent JSON storage.
- Better separation of responsibilities.

**Key Learning:** Modular programming, imports, custom exceptions, software architecture and maintainability.

</details>

<details>
<summary><b>Hedis v5.0 – Advanced Database Development</b></summary>

The fifth version focuses on extending the database engine and improving its internal functionality.

**Development highlights:**
- Improved database engine.
- Persistent JSON storage.
- Backup and restore mechanism.
- SET, GET, UPDATE and DELETE operations.
- EXISTS functionality.
- SEARCH functionality.
- STATS functionality.
- Improved storage management.
- More organised database operations.

**Key Learning:** Database engine design, storage management, searching, statistics and software development practices.

</details>

---

## Version Comparison

| Feature | v1.0 | v2.0 | v3.0 | v4.0 | v5.0 |
|---|:---:|:---:|:---:|:---:|:---:|
| SET / GET | ✓ | ✓ | ✓ | ✓ | ✓ |
| DELETE | ✓ | ✓ | ✓ | ✓ | ✓ |
| EXISTS | ✓ | ✓ | ✓ | ✓ | ✓ |
| SHOW | ✓ | ✓ | ✓ | ✓ | — |
| UPDATE | — | ✓ | ✓ | ✓ | ✓ |
| JSON Persistence | — | — | ✓ | ✓ | ✓ |
| RENAME | — | — | ✓ | ✓ | — |
| KEYS / COUNT | — | — | ✓ | ✓ | — |
| Modular Architecture | — | — | — | ✓ | ✓ |
| Custom Exceptions | — | — | — | ✓ | — |
| Backup / Restore | — | — | — | ✓ | ✓ |
| SEARCH / STATS | — | — | — | — | ✓ |

*The table describes the documented version progression. Confirm individual command availability against each release's source code before treating this as a complete compatibility matrix.*

## Technologies Used

- **Python** – Main programming language.
- **JSON** – Persistent data storage.
- **Python Dictionaries** – In-memory key-value management.
- **File Handling** – Reading and writing database files.
- **Exception Handling** – Managing application errors.
- **Modular Programming** – Organising application components.

## Architecture

Hedis has evolved from a single-file application into a modular database project.

**Earlier versions:**
- Single Python program.
- Dictionary-based storage.
- Command-line interaction.

**Later versions:**
- Separate application modules.
- Dedicated database operations.
- Storage management.
- Error handling.
- Backup and restore mechanisms.

## Installation and Execution

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the required version folder:

```bash
cd Hedis
```

Run the version you want to explore:

```bash
python hedis.py
```

For versions with different project structures, follow the instructions in their respective directories.

## Project Structure

The repository can be organised as follows:

```text
Hedis/
│
├── v1.0/
│
├── v2.0/
│
├── v3.0/
│
├── v4.0/
│
├── v5.0/
│
└── README.md
```

Each version represents a separate stage in the development of Hedis.

## Learning Objectives

Through Hedis, the project explores:

- How key-value databases work.
- How database commands are processed.
- How data is stored and retrieved.
- How persistent storage works.
- How JSON interacts with Python.
- How modular software architecture is designed.
- How exceptions are handled.
- How backup and restore mechanisms work.
- How a software project evolves through version control.

## Future Development

Hedis is an evolving project. Potential future improvements include:

- Graphical user interface.
- Advanced search operations.
- Improved database performance.
- Better storage architecture.
- Additional database commands.
- More advanced database management features.

These are development possibilities, not existing feature claims.

## Project Information

| Detail | Information |
|---|---|
| Project Name | Hedis |
| Project Type | Mini Redis-Inspired Database |
| Language | Python |
| Developer | Harshvardhan Uday Gaikwad |
| Education | B.Tech Computer Science, Second Year |
| Development | Version-by-version |
| Category | Database Engineering / Software Development |

## Disclaimer

Hedis is an educational database development project created for learning and experimentation.

It is inspired by the command-based interaction style of Redis. However, Hedis is independently developed, is not affiliated with Redis, does not implement the Redis protocol and is not intended to replace production database systems.

## Author

**Harshvardhan Uday Gaikwad**

B.Tech Computer Science

GitHub: [@harshvardhan9596](https://github.com/harshvardhan9596)

---

### Building Hedis, One Version at a Time.

*From a simple Python dictionary to a modular database engine.*

