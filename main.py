"""Mystery Island: The Lost Lighthouse. A small text adventure."""

START_ENERGY = 5

WORLD = {
    "Beach": {"north": "Jungle"},
    "Jungle": {"south": "Beach", "north": "Cave", "east": "Swamp"},
    "Swamp": {"west": "Jungle"},
    "Cave": {"south": "Jungle", "north": "Old Bridge"},
    "Old Bridge": {"south": "Cave", "north": "Lighthouse"},
    "Lighthouse": {"south": "Old Bridge"},
}

ITEMS_AT = {"Jungle": "lantern", "Cave": "rope"}

SHORT_DIRECTIONS = {"n": "north", "s": "south", "e": "east", "w": "west"}


def new_state(name="Explorer"):
    return {
        "name": name,
        "location": "Beach",
        "energy": START_ENERGY,
        "inventory": [],
        "swamp_searched": False,
        "status": "playing",  # playing, won or lost
    }


def normalise_direction(text):
    text = text.strip().lower()
    return SHORT_DIRECTIONS.get(text, text)


def describe(state):
    """Return the text describing where the player is."""
    place = state["location"]
    lines = [f"You are at the {place}. Energy: {state['energy']}"]
    if place == "Beach":
        lines.append("The shadows point south, so the trees must be north.")
    elif place == "Jungle":
        lines.append("Thick trees all around. A path leads east into mud.")
    elif place == "Swamp":
        lines.append("A dead end. Something shiny glints in the mud.")
    elif place == "Cave":
        if "lantern" in state["inventory"]:
            lines.append("By lantern light you see a coil of rope nearby.")
        else:
            lines.append("It is dark in here.")
    elif place == "Old Bridge":
        lines.append("A rickety bridge. The Lighthouse is on the other side.")
    elif place == "Lighthouse":
        lines.append("You made it to the Lighthouse!")
    item = ITEMS_AT.get(place)
    if item and item not in state["inventory"]:
        lines.append(f"You see a {item} here.")
    return "\n".join(lines)


def move(state, direction):
    """Try to move. Returns a message. Changes state when the move is real."""
    direction = normalise_direction(direction)
    exits = WORLD[state["location"]]

    if direction not in exits:
        return "You can't go that way."

    destination = exits[direction]

    if destination == "Cave" and "lantern" not in state["inventory"]:
        state["status"] = "lost"
        return "You stumble into the dark Cave without a light and get lost forever."

    if state["location"] == "Old Bridge" and destination == "Lighthouse":
        if "rope" not in state["inventory"]:
            return "The bridge is broken. You need a rope to cross."

    state["energy"] -= 1
    state["location"] = destination

    if destination == "Lighthouse":
        state["status"] = "won"
    elif state["energy"] <= 0:
        state["status"] = "lost"
        return "You have no energy left and collapse on the island."
    return f"You walk {direction} to the {destination}."


def pick_up(state):
    item = ITEMS_AT.get(state["location"])
    if item is None:
        return "There is nothing to pick up here."
    if item in state["inventory"]:
        return f"You already have the {item}."
    state["inventory"].append(item)
    return f"You picked up the {item}."


def show_inventory(state):
    if not state["inventory"]:
        return "Your inventory is empty."
    return "You are carrying: " + ", ".join(state["inventory"])


def search_swamp(state):
    if state["location"] != "Swamp":
        return "There is nothing to search here."
    if state["swamp_searched"]:
        return "You already searched the swamp."
    state["swamp_searched"] = True
    state["energy"] = START_ENERGY
    return "You find fruit buried in the mud. Your energy is fully restored!"


def ask_name():
    while True:
        name = input("What is your name? ").strip()
        if name:
            return name
        print("Please type a name.")


def print_menu():
    print("Commands: north/south/east/west (or n/s/e/w), take, search, inventory, quit")


def handle_command(state, command):
    """Run one command and return the message to show. Returns None to quit."""
    command = command.strip().lower()
    if command == "quit":
        return None
    if command in ("take", "pick up"):
        return pick_up(state)
    if command == "inventory":
        return show_inventory(state)
    if command == "search":
        return search_swamp(state)
    if normalise_direction(command) in ("north", "south", "east", "west"):
        return move(state, command)
    return "I don't understand that command."


def main():
    print("=== Mystery Island: The Lost Lighthouse ===")
    state = new_state(ask_name())
    print(f"Welcome, {state['name']}. Reach the Lighthouse before your energy runs out.")

    while state["status"] == "playing":
        print()
        print(describe(state))
        print_menu()
        message = handle_command(state, input("> "))
        if message is None:
            print("Goodbye!")
            return
        print(message)

    print()
    if state["status"] == "won":
        print(f"Congratulations {state['name']}! You reached the Lighthouse and are rescued.")
    else:
        print("Game over. You did not make it.")


if __name__ == "__main__":
    main()