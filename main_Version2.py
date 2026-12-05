import csv


def id_finder(set_number):
    with open("inventories.csv", "rt", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) >= 3 and row[2].strip() == set_number:
                return row[0].strip()

    return None


def part_finder(set_id):
    parts = []
    colours = []
    quantity = []

    with open("inventory_parts.csv", "rt", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) >= 4 and row[0].strip() == set_id:
                parts.append(row[1].strip())
                colours.append(row[2].strip())
                quantity.append(row[3].strip())

    return parts, colours, quantity


def colour_name_finder(colour_ids):
    colour_names = {}

    with open("colors.csv", "rt", newline="") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) >= 2:
                colour_names[row[0].strip()] = row[1].strip()

    return [colour_names.get(colour_id.strip(), "Not found")
            for colour_id in colour_ids]


def nice_printer(parts, names, quantities):
    count = min(len(parts), len(names), len(quantities))
    lines = []

    for i in range(count):
        lines.append(
            f"{parts[i]:<20} {names[i]:<20} {quantities[i]}"
        )

    return "\n".join(lines)


set_number = input("Set Number: ").strip()

set_id = id_finder(set_number)

if set_id is None:
    print("Set not found.")
else:
    parts, colour_ids, quantity = part_finder(set_id)
    colour_names = colour_name_finder(colour_ids)

    output = nice_printer(parts, colour_names, quantity)

    with open(f"{set_number}.txt", "w") as file:
        file.write(output)

    print(output)