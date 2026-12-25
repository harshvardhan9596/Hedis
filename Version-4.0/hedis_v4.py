# ==========================================
# Hedis v4.0
# A Mini Redis-Inspired Database
# Made by Harshvardhan
# ==========================================

from commands import (
    set_value,
    get_value,
    delete_value,
    exists,
    show,
    update_value,
    rename_key,
    get_keys,
    count,
    clear
)

from storage import (
    save_database,
    load_database,
    backup_database,
    restore_database
)

from errors import HedisError, StorageError


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

database = {}

storage_available = True


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def ensure_storage_available():

    if not storage_available:
        raise StorageError(
            "Storage unavailable. Restore a valid backup first."
        )


def save_changes():

    global storage_available

    try:
        save_database(database)
        print("Database saved successfully!")

    except StorageError:
        storage_available = False
        raise


# ==========================================
# WELCOME SCREEN
# ==========================================

print("================================")
print("       Welcome to Hedis")
print("          Version 4.0")
print("================================")


# ==========================================
# AUTO-LOAD DATABASE AT STARTUP
# ==========================================

try:

    loaded = load_database(database)

    if loaded:
        print("Database loaded successfully!")

    else:
        print("No previous database found.")
        print("Starting with an empty database.")

except StorageError as error:

    storage_available = False

    print("ERROR:", error)
    print("Storage is unavailable.")
    print("Use RESTORE if a valid backup exists.")


# ==========================================
# COMMAND LIST
# ==========================================

print("\nAvailable Commands:")
print("SET, GET, DELETE, EXISTS, SHOW, UPDATE")
print("RENAME, KEYS, COUNT, CLEAR")
print("SAVE, LOAD, BACKUP, RESTORE, EXIT")


# ==========================================
# MAIN COMMAND LOOP
# ==========================================

while True:

    command = input("\nHedis> ")

    parts = command.split(maxsplit=2)

    if not parts:
        continue

    action = parts[0].upper()

    try:

        # ----------------------------------
        # SET
        # ----------------------------------

        if action == "SET":

            if len(parts) != 3:
                print("Usage: SET key value")
                continue

            ensure_storage_available()

            key = parts[1]
            value = parts[2]

            set_value(database, key, value)

            print("OK")
            save_changes()


        # ----------------------------------
        # GET
        # ----------------------------------

        elif action == "GET":

            if len(parts) != 2:
                print("Usage: GET key")
                continue

            key = parts[1]

            value = get_value(database, key)

            print(value)


        # ----------------------------------
        # DELETE
        # ----------------------------------

        elif action == "DELETE":

            if len(parts) != 2:
                print("Usage: DELETE key")
                continue

            ensure_storage_available()

            key = parts[1]

            delete_value(database, key)

            print("Deleted")
            save_changes()


        # ----------------------------------
        # EXISTS
        # ----------------------------------

        elif action == "EXISTS":

            if len(parts) != 2:
                print("Usage: EXISTS key")
                continue

            key = parts[1]

            if exists(database, key):
                print("1")
            else:
                print("0")


        # ----------------------------------
        # SHOW
        # ----------------------------------

        elif action == "SHOW":

            if len(parts) != 1:
                print("Usage: SHOW")
                continue

            records = show(database)

            if records:

                for key, value in records:
                    print(f"{key} : {value}")

            else:
                print("Database is empty.")


        # ----------------------------------
        # UPDATE
        # ----------------------------------

        elif action == "UPDATE":

            if len(parts) != 3:
                print("Usage: UPDATE key new_value")
                continue

            ensure_storage_available()

            key = parts[1]
            new_value = parts[2]

            update_value(database, key, new_value)

            print("Updated successfully!")
            save_changes()


        # ----------------------------------
        # RENAME
        # ----------------------------------

        elif action == "RENAME":

            if len(parts) != 3:
                print("Usage: RENAME old_key new_key")
                continue

            ensure_storage_available()

            old_key = parts[1]
            new_key = parts[2]

            rename_key(database, old_key, new_key)

            print("Key renamed successfully!")
            save_changes()


        # ----------------------------------
        # KEYS
        # ----------------------------------

        elif action == "KEYS":

            if len(parts) != 1:
                print("Usage: KEYS")
                continue

            keys = get_keys(database)

            if keys:

                for key in keys:
                    print(key)

            else:
                print("Database is empty.")


        # ----------------------------------
        # COUNT
        # ----------------------------------

        elif action == "COUNT":

            if len(parts) != 1:
                print("Usage: COUNT")
                continue

            print("Total keys:", count(database))


        # ----------------------------------
        # CLEAR
        # ----------------------------------

        elif action == "CLEAR":

            if len(parts) != 1:
                print("Usage: CLEAR")
                continue

            ensure_storage_available()

            if database:

                clear(database)

                print("Database cleared successfully!")
                save_changes()

            else:
                print("Database is already empty.")


        # ----------------------------------
        # SAVE
        # ----------------------------------

        elif action == "SAVE":

            if len(parts) != 1:
                print("Usage: SAVE")
                continue

            ensure_storage_available()

            save_changes()


        # ----------------------------------
        # LOAD
        # ----------------------------------

        elif action == "LOAD":

            if len(parts) != 1:
                print("Usage: LOAD")
                continue

            loaded = load_database(database)

            if loaded:

                storage_available = True
                print("Database loaded successfully!")

            else:
                print("No database file found.")


        # ----------------------------------
        # BACKUP
        # ----------------------------------

        elif action == "BACKUP":

            if len(parts) != 1:
                print("Usage: BACKUP")
                continue

            ensure_storage_available()

            backup_database(database)

            print("Backup created successfully!")


        # ----------------------------------
        # RESTORE
        # ----------------------------------

        elif action == "RESTORE":

            if len(parts) != 1:
                print("Usage: RESTORE")
                continue

            restore_database(database)

            storage_available = True

            print("Database restored successfully!")

            save_changes()


        # ----------------------------------
        # EXIT
        # ----------------------------------

        elif action == "EXIT":

            print("Closing Hedis...")
            break


        # ----------------------------------
        # UNKNOWN COMMAND
        # ----------------------------------

        else:

            print("Unknown command!")


    except HedisError as error:

        print("ERROR:", error)

        if isinstance(error, StorageError):
            storage_available = False
