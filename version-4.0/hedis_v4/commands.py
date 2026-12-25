# Hedis v4.0
# commands.py

from errors import HedisError, KeyNotFoundError


# SET - Store data
def set_value(database, key, value):

    key = key.strip()
    value = value.strip()

    if not key:
        raise HedisError("Key cannot be empty!")

    if not value:
        raise HedisError("Value cannot be empty!")

    database[key] = value

    return True


# GET - Retrieve data
def get_value(database, key):

    if key not in database:
        raise KeyNotFoundError("Key not found")

    return database[key]


# DELETE - Delete data
def delete_value(database, key):

    if key not in database:
        raise KeyNotFoundError("Key not found")

    del database[key]

    return True


# EXISTS - Check whether key exists
def exists(database, key):

    return key in database


# SHOW - Display all data
def show(database):

    return database.items()


# UPDATE - Modify existing value
def update_value(database, key, new_value):

    if key not in database:
        raise KeyNotFoundError("Key not found")

    if not new_value.strip():
        raise HedisError("Value cannot be empty!")

    database[key] = new_value.strip()

    return True


# RENAME - Rename an existing key
def rename_key(database, old_key, new_key):

    if old_key not in database:
        raise KeyNotFoundError("Old key does not exist")

    if not new_key.strip():
        raise HedisError("New key cannot be empty!")

    if new_key in database:
        raise HedisError("New key already exists")

    database[new_key] = database.pop(old_key)

    return True


# KEYS - Display all keys
def get_keys(database):

    return database.keys()


# COUNT - Count stored records
def count(database):

    return len(database)


# CLEAR - Remove all records
def clear(database):

    database.clear()

    return True
