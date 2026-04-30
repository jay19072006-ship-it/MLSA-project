# Text Adventure Game - Crime Mystery

location = "hall"
inventory = []
has_clue = False

def show_location():
    if location == "hall":
        print("\nYou are in the Hall.")
        print("Go to kitchen or bedroom.")
    elif location == "kitchen":
        print("\nYou are in the Kitchen.")
        print("You found a KNIFE. Type 'take knife'")
    elif location == "bedroom":
        print("\nYou are in the Bedroom.")
        print("You found a NOTE. Type 'take note'")

def move(place):
    global location
    if location == "hall" and place in ["kitchen", "bedroom"]:
        location = place
    elif place == "hall":
        location = "hall"
    else:
        print("You can't go there!")

def take_item(item):
    global has_clue
    if location == "kitchen" and item == "knife":
        inventory.append("knife")
        has_clue = True
        print("Knife added to inventory.")
    elif location == "bedroom" and item == "note":
        inventory.append("note")
        has_clue = True
        print("Note added to inventory.")
    else:
        print("No such item here!")

def show_inventory():
    print("\nInventory:")
    for i in inventory:
        print("-", i)

print("=== Crime Mystery Game ===")
print("Find clues and solve the case!")

while True:
    show_location()
    command = input("\nEnter command: ").lower()

    if command == "exit":
        print("Exiting game...")
        break
    elif command.startswith("go "):
        move(command.split(" ")[1])
    elif command.startswith("take "):
        take_item(command.split(" ")[1])
    elif command == "inventory":
        show_inventory()
    else:
        print("Invalid command!")

    # Ending
    if "knife" in inventory and "note" in inventory:
        print("\nYou collected all clues!")
        print("You solved the crime. Congratulations!")
        break