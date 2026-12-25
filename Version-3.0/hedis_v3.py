# Hedis v3.0
# A Mini Redis-Inspired Database
# Made by Harshvardhan

import json

database = {}
storage_available = True
DATABASE_FILE = "hedis_data.json"


# ==========================================
# 1. SAVE DATABASE
# ==========================================

def save_database():

    if not storage_available:
        print("ERROR: Storage is unavailable.")
        print("Fix the database file before saving.")
        return False

    try:
        with open(DATABASE_FILE, "w") as file:
            json.dump(database, file, indent=4)

        print("Database saved successfully!")
        return True

    except OSError as error:
        print("ERROR: Could not save database.")
        print(error)
        return False


# ==========================================
# 2. LOAD DATABASE
# ==========================================

def load_database():

    global database, storage_available

    try:
        with open(DATABASE_FILE, "r") as file:
            loaded_data = json.load(file)

        # Check whether loaded data is a dictionary
        if not isinstance(loaded_data, dict):
            print("ERROR: Invalid database structure!")
            storage_available = False
            return False

        # Hedis stores string keys and string values
        if not all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in loaded_data.items()
        ):
            print("ERROR: Invalid key-value data!")
            storage_available = False
            return False

        database = loaded_data
        storage_available = True

        print("Database loaded successfully!")
        return True

    except FileNotFoundError:
        print("No previous database found.")
        print("Starting with an empty database.")

        database = {}
        storage_available = True
        return True

    except json.JSONDecodeError:
        print("ERROR: Database file is corrupted!")
        print("Existing file has not been overwritten.")

        storage_available = False
        return False

    except OSError as error:
        print("ERROR: Could not read database file.")
        print(error)

        storage_available = False
        return False


# ==========================================
# 3. AUTO-LOAD AT STARTUP
# ==========================================

print("================================")
print("       Welcome to Hedis")
print("          Version 3.0")
print("================================")

load_database()

print("\nCommands:")
print("SET, GET, DELETE, EXISTS, SHOW, UPDATE")
print("RENAME, KEYS, COUNT, CLEAR, SAVE, LOAD, EXIT")


# ==========================================
# 4. MAIN COMMAND LOOP
# ==========================================

while True:

    command = input("\nHedis> ")

    parts = command.split(maxsplit=2)

    if not parts:
        continue

    action = parts[0].upper()


    # --------------------------------------
    # SET - Store data
    # --------------------------------------

    if action == "SET":

        if len(parts) != 3:
            print("Usage: SET key value")
            continue

        key = parts[1]
        value = parts[2]

        database[key] = value

        print("OK")
        save_database()


    # --------------------------------------
    # GET - Retrieve data
    # --------------------------------------

    elif action == "GET":

        if len(parts) != 2:
            print("Usage: GET key")
            continue

        key = parts[1]

        if key in database:
            print(database[key])
        else:
            print("(nil)")


    # --------------------------------------
    # DELETE - Delete data
    # --------------------------------------

    elif action == "DELETE":

        if len(parts) != 2:
            print("Usage: DELETE key")
            continue

        key = parts[1]

        if key in database:
            del database[key]

            print("OK")
            save_database()

        else:
            print("(nil)")


    # --------------------------------------
    # EXISTS - Check key
    # --------------------------------------

    elif action == "EXISTS":

        if len(parts) != 2:
            print("Usage: EXISTS key")
            continue

        key = parts[1]

        if key in database:
            print("1")
        else:
            print("0")


    # --------------------------------------
    # SHOW - Display all data
    # --------------------------------------

    elif action == "SHOW":

        if len(parts) != 1:
            print("Usage: SHOW")
            continue

        if database:
            for key, value in database.items():
                print(f"{key} : {value}")
        else:
            print("Database is empty.")


    # --------------------------------------
    # UPDATE - Modify existing data
    # --------------------------------------

    elif action == "UPDATE":

        if len(parts) != 3:
            print("Usage: UPDATE key new_value")
            continue

        key = parts[1]
        new_value = parts[2]

        if key in database:
            database[key] = new_value

            print("OK")
            save_database()

        else:
            print("ERROR: Key does not exist")


    # --------------------------------------
    # RENAME - Rename an existing key
    # --------------------------------------

    elif action == "RENAME":

        if len(parts) != 3:
            print("Usage: RENAME old_key new_key")
            continue

        old_key = parts[1]
        new_key = parts[2]

        if old_key not in database:
            print("ERROR: Old key does not exist")

        elif new_key in database:
            print("ERROR: New key already exists")

        else:
            database[new_key] = database.pop(old_key)

            print("Key renamed successfully!")
            save_database()


    # --------------------------------------
    # KEYS - Display all keys
    # --------------------------------------

    elif action == "KEYS":

        if len(parts) != 1:
            print("Usage: KEYS")
            continue

        if database:
            for key in database.keys():
                print(key)
        else:
            print("Database is empty.")


    # --------------------------------------
    # COUNT - Count stored keys
    # --------------------------------------

    elif action == "COUNT":

        if len(parts) != 1:
            print("Usage: COUNT")
            continue

        print("Total keys:", len(database))


    # --------------------------------------
    # CLEAR - Remove all data
    # --------------------------------------

    elif action == "CLEAR":

        if len(parts) != 1:
            print("Usage: CLEAR")
            continue

        if database:
            database.clear()

            print("Database cleared successfully!")
            save_database()

        else:
            print("Database is already empty.")


    # --------------------------------------
    # SAVE - Manually save database
    # --------------------------------------

    elif action == "SAVE":

        if len(parts) != 1:
            print("Usage: SAVE")
            continue

        save_database()


    # --------------------------------------
    # LOAD - Manually load database
    # --------------------------------------

    elif action == "LOAD":

        if len(parts) != 1:
            print("Usage: LOAD")
            continue

        load_database()


    # --------------------------------------
    # EXIT - Stop database
    # --------------------------------------

    elif action == "EXIT":

        print("Closing Hedis...")
        break


    # --------------------------------------
    # UNKNOWN COMMAND
    # --------------------------------------

    else:
        print("Unknown command!")
