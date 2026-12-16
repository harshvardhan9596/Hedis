# Hedis v2.0
# A Mini Redis-Inspired Database
# Made by Harshvardhan

database = {}

print("================================")
print("       Welcome to Hedis")
print("          Version 2.0")
print("================================")
print("Commands: SET, GET, DELETE, EXISTS, SHOW, UPDATE, EXIT")

while True:
    command = input("\nHedis> ")
    
    parts = command.split(maxsplit=2)

    if not parts:
        continue

    action = parts[0].upper()

    # 1. SET - Store data
    if action == "SET":

        if len(parts) != 3:
            print("Usage: SET key value")
            continue

        key = parts[1]
        value = parts[2]

        database[key] = value

        print("OK")

    # 2. GET - Retrieve data
    elif action == "GET":

        if len(parts) != 2:
            print("Usage: GET key")
            continue

        key = parts[1]

        if key in database:
            print(database[key])
        else:
            print("(nil)")

    # 3. DELETE - Delete data
    elif action == "DELETE":

        if len(parts) != 2:
            print("Usage: DELETE key")
            continue

        key = parts[1]

        if key in database:
            del database[key]
            print("OK")
        else:
            print("(nil)")

    # 4. EXISTS - Check key
    elif action == "EXISTS":

        if len(parts) != 2:
            print("Usage: EXISTS key")
            continue

        key = parts[1]

        if key in database:
            print("1")
        else:
            print("0")

    # 5. SHOW - Display all data
    elif action == "SHOW":

        if len(parts) != 1:
            print("Usage: SHOW")
            continue

        if database:
            for key, value in database.items():
                print(f"{key} : {value}")
        else:
            print("Database is empty.")

    # 6. UPDATE - Modify existing data
    elif action == "UPDATE":

        if len(parts) != 3:
            print("Usage: UPDATE key new_value")
            continue

        key = parts[1]
        new_value = parts[2]

        if key in database:
            database[key] = new_value
            print("OK")
        else:
            print("ERROR: Key does not exist")

    # EXIT - Stop database
    elif action == "EXIT":

        print("Closing Hedis...")
        break

    else:
        print("Unknown command!")
        
