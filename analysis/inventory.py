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
    """TODO: write your own docstring."""
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    pass


def find_item(items, name):
    """TODO: write your own docstring."""
    # TODO: implement
    pass


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("data/restaurant_transactions.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
