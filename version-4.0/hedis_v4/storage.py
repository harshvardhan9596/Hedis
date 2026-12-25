# Hedis v4.0
# storage.py

import json

from errors import StorageError


DATABASE_FILE = "hedis_data.json"
BACKUP_FILE = "hedis_backup.json"


# Validate stored data
def validate_data(data):

    if not isinstance(data, dict):
        raise StorageError("Invalid database structure!")

    for key, value in data.items():

        if not isinstance(key, str) or not isinstance(value, str):
            raise StorageError("Invalid key-value data!")


# Save database
def save_database(database):

    try:
        with open(DATABASE_FILE, "w") as file:
            json.dump(database, file, indent=4)

        return True

    except (OSError, TypeError) as error:
        raise StorageError(f"Could not save database: {error}")


# Read and validate a JSON file
def read_database(filename):

    try:
        with open(filename, "r") as file:
            data = json.load(file)

        validate_data(data)

        return data

    except FileNotFoundError:
        raise StorageError(f"File not found: {filename}")

    except json.JSONDecodeError:
        raise StorageError(f"File is corrupted: {filename}")

    except OSError as error:
        raise StorageError(f"Could not read file: {error}")


# Load database
def load_database(database):

    try:
        loaded_data = read_database(DATABASE_FILE)

        database.clear()
        database.update(loaded_data)

        return True

    except StorageError as error:

        if "File not found:" in str(error):
            return False

        raise


# Create backup
def backup_database(database):

    try:
        with open(BACKUP_FILE, "w") as file:
            json.dump(database, file, indent=4)

        return True

    except (OSError, TypeError) as error:
        raise StorageError(f"Backup failed: {error}")


# Restore database from backup
def restore_database(database):

    backup_data = read_database(BACKUP_FILE)

    database.clear()
    database.update(backup_data)

    return True
