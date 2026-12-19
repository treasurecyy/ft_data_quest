import sys


def parse_inventory():
    inventory = {}
    for arg in sys.argv[1:]:
        item_name = ""
        quantity_str = ""
        separator = False

        for char in arg:
            if char == ":":
                separator = True
            elif not separator:
                item_name += char
            else:
                quantity_str += char
        if not separator or item_name == "" or quantity_str == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        try:
            quantity = int(quantity_str)
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
            continue
        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue
        inventory[item_name] = int(quantity_str)
    return (inventory)


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = parse_inventory()
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(f"Total quantity of the {len(list(inventory.keys()))}"
          f"items: {sum(inventory.values())}")
    for item in inventory:
        percentages = (inventory[item] / sum(inventory.values())) * 100
        print(f"Item {item} represents {round(percentages, 1)}%")

    max_quantity = 0
    min_quantity = sum(inventory.values())
    most_abundant = ""
    least_abundant = ""
    for item in inventory:
        quantity = inventory[item]

        if quantity > max_quantity:
            max_quantity = quantity
            most_abundant = item

        if quantity < min_quantity:
            min_quantity = quantity
            least_abundant = item

    print(f"Item most abundant: {most_abundant} with quantity {max_quantity}")
    print(f"Item least abundant: {least_abundant} "
          f"with quantity {min_quantity}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
