import csv


def find_inventory_id(set_number):
    """Find the inventory ID that belongs to a LEGO set number."""
    with open("inventories.csv", "r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["set_num"] == set_number:
                return row["id"]

    return None


def find_set_parts(inventory_id):
    """Read the parts for one inventory from the large inventory file."""
    parts = []

    with open("inventory_parts.csv", "r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["inventory_id"] == inventory_id:
                parts.append((row["part_num"], row["color_id"], row["quantity"]))

    return parts


def load_names(filename, id_column, wanted_ids):
    """Load names only for the IDs used by this set."""
    names = {}

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            item_id = row[id_column].strip()
            if item_id in wanted_ids:
                names[item_id] = row["name"].strip()

                # Stop early if all requested names have been found.
                if len(names) == len(wanted_ids):
                    break

    return names


def make_checklist(parts, part_names, colour_names):
    """Format the part information as a simple text table."""
    headers = ("Part Name", "Part Colour", "Qt.", "Qt. Got")
    rows = []

    for part_id, colour_id, quantity in parts:
        rows.append((
            part_names.get(part_id, "Not found"),
            colour_names.get(colour_id, "Not found"),
            quantity,
            "[]",
        ))

    widths = [
        max(len(headers[index]), *(len(row[index]) for row in rows))
        if rows else len(headers[index])
        for index in range(len(headers))
    ]

    lines = ["  ".join(header.ljust(widths[index]) for index, header in enumerate(headers))]
    lines.extend(
        "  ".join(value.ljust(widths[index]) for index, value in enumerate(row))
        for row in rows
    )
    return "\n".join(lines)


def main():
    set_number = input("Set Number: ").strip()
    inventory_id = find_inventory_id(set_number)

    if inventory_id is None:
        print(f"Set {set_number} was not found in inventories.csv.")
        return

    parts = find_set_parts(inventory_id)
    part_ids = {part_id for part_id, _, _ in parts}
    colour_ids = {colour_id for _, colour_id, _ in parts}

    part_names = load_names("parts.csv", "part_num", part_ids)
    colour_names = load_names("colors.csv", "id", colour_ids)
    output = make_checklist(parts, part_names, colour_names)

    with open(f"{set_number}.txt", "w", encoding="utf-8") as file:
        file.write(output)

    print(f"Checklist saved to {set_number}.txt")


if __name__ == "__main__":
    main()
