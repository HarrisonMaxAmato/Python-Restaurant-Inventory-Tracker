"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json
import time
from dataclasses import dataclass
@dataclass
class FoodType:
   

    def __init__(self, name, category, quantity):
        self.name = name
        self.category = category
        self.quantity = quantity

    def is_low_stock(self):
        self.quantity = int(self.quantity)
        if self.quantity < 15:
            return True
        else:
            return False
'''        
tomatoes = FoodType("Roma Tomatoes", "Produce", 48)
onions = FoodType("Yellow Onions", "Produce", 15)

tomatoes.quantity = 10

print(tomatoes.quantity)  
print(onions.quantity)    
'''

def read_batch_file(filepath):
    with open(filepath, "r") as file:
        lines = file.readlines()
    return lines
    

def validate_line(line):
   
    fields = [field.strip() for field in line.strip().split(",")]

    if not fields or fields == [""]:
        return None, "blank line"

    command = fields[0].upper()
    item_name = fields[1] if len(fields) > 1 else ""

    if command not in ("ADD", "REMOVE", "SEARCH"):
        return None, f"invalid command: {fields[0]}"

    if not item_name:
        return None, "item name is empty"

    if command == "ADD":
        if len(fields) != 4:
            return None, "ADD lines need 4 fields"

        quantity_text = fields[2]
        category = fields[3]

        if not quantity_text:
            return None, "quantity is empty"
        if not category:
            return None, "category is empty"

        try:
            quantity = int(quantity_text)
        except ValueError:
            return None, "quantity is not a whole number"

        if quantity < 0:
            return None, "quantity cannot be negative"

        return (command, item_name, quantity, category), None

    if command == "REMOVE":
        if len(fields) != 3:
            return None, "REMOVE lines need 3 fields"

        quantity_text = fields[2]
        if not quantity_text:
            return None, "quantity is empty"

        try:
            quantity = int(quantity_text)
        except ValueError:
            return None, "quantity is not a whole number"

        if quantity < 0:
            return None, "quantity cannot be negative"

        return (command, item_name, quantity, None), None

    if len(fields) != 2:
        return None, "SEARCH lines need 2 fields"

    return (command, item_name, None, None), None


    """TODO: write your own docstring. What makes an ADD, REMOVE, or
    SEARCH line valid? What do you return for a valid line, and what for
    an invalid one?"""
    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.
    pass


def process_transactions(lines):
    """Apply valid transactions and return the updated inventory."""
    items = []

    for line in lines:
        transaction, error = validate_line(line)

        if error:
            print(f"SKIPPED - {error}: {line.strip()}")
            continue

        command, name, quantity, category = transaction
        item = find_item(items, name)

        if command == "ADD":
            if item:
                item.quantity += quantity
            else:
                items.append(FoodType(name, category, quantity))

        elif command == "REMOVE":
            if item is None:
                print(f"SKIPPED - cannot remove {name}: item not in inventory")
                #This line checks whether the item exists in the inventory before attempting to remove it. If the item is not found, it prints a message indicating that the removal cannot be performed because the item is not in stock.
            elif quantity > item.quantity:
                print(f"SKIPPED - cannot remove {quantity} {name}: only {item.quantity} in stock")
            else:
                item.quantity -= quantity
                #This line is to remove the item from the inventory if the quantity becomes zero after removal

        elif command == "SEARCH":
            if item:
                print(f"Found {name}: {item.quantity} in stock ({item.category})")
            else:
                print(f"{name} was not found in inventory")

    return items



def find_item(items, name):
    """Return the matching item, or None if it is not in the inventory."""
    for item in items:
        if item.name.lower() == name.lower():
            return item
    return None


def export_to_json(items, filepath="inventory.json"):
    """Save inventory items as JSON."""
    inventory_data = []

    for item in items:
        item_data = {
            "name": item.name,
            "category": item.category,
            "quantity": item.quantity
        }
        inventory_data.append(item_data)

    with open(filepath, "w") as file:
        json.dump(inventory_data, file, indent=4)


def print_summary(items):
    """Print all inventory items and a separate list of low-stock items."""
    print("Inventory:")
    for item in items:
        print(f"{item.name} ({item.category}): {item.quantity}")

    print("\nLow-stock items:")
    low_stock_found = False

    for item in items:
        if item.is_low_stock():
            print(f"{item.name} ({item.category}): {item.quantity}")
            low_stock_found = True

    if not low_stock_found:
        print("None")


def find_item_dict(item_dict, name):
    """Dictionary lookup: O(1) average case."""
    return item_dict.get(name.lower())


def build_item_dict(items):
    """Build a dictionary keyed by lowercase item name."""
    return {item.name.lower(): item for item in items}


def time_lookup(lookup, inventory, name, repetitions=100_000):
    start = time.perf_counter()
    for _ in range(repetitions):
        lookup(inventory, name)
    return time.perf_counter() - start


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("data/restaurant_transactions.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)

#Above and Beyond section -

item_dict = build_item_dict(items)
repetitions = 100_000
target = "Missing Item"

list_time = time_lookup(find_item, items, target, repetitions)
dict_time = time_lookup(find_item_dict, item_dict, target, repetitions)

print(f"List lookup total: {list_time:.6f} seconds")
print(f"Dict lookup total: {dict_time:.6f} seconds")
print(f"List lookup average: {list_time / repetitions:.10f} seconds")
print(f"Dict lookup average: {dict_time / repetitions:.10f} seconds")