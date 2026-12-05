import csv

set_number = input("Set Number: ")
parts = []
colours = []
quantity = []
colour_names = []
part_names = []

def id_finder(set_number):
    with open('inventories.csv', 'rt') as f:
        reader = csv.reader(f, delimiter=',')
        for row in reader:
            for field in row:
                if field == set_number:
                    return(row[0])

set_id = id_finder(set_number)

def part_finder(set_id):
    with open('inventory_parts.csv', 'rt') as f:
        reader = csv.reader(f, delimiter=',')
        for row in reader:
            for field in row:
                if field == set_id:
                    parts.append(row[1])
                    colours.append(row[2])
                    quantity.append(row[3])
    return parts, colours, quantity

a, b, c = part_finder(id_finder(set_number))
parts = part_finder(id_finder(set_number))[0]
colours = part_finder(id_finder(set_number))[1]
quantity = part_finder(id_finder(set_number))[2]

def colour_name_finder(ids):

    with open("colors.csv", "rt") as file:
        rows = list(csv.reader(file))

    for colour_id in ids:
        name = "Not found"

        for row in rows:
            if len(row) >= 2 and row[0].strip() == str(colour_id).strip():
                name = row[1].strip()
                break

        colour_names.append(name)

    return colour_names

colour_names = colour_name_finder(colours)

def part_name_finder(ids):

    with open("parts.csv", "rt") as file:
        rows = list(csv.reader(file))

    for part_id in ids:
        name = "Not found"

        for row in rows:
            if len(row) >= 2 and row[0].strip() == str(part_id).strip():
                name = row[1].strip()
                break

        part_names.append(name)

    return part_names

part_names = part_name_finder(parts)

#print(part_names)

def nice_printer(arr1, arr2, arr3):
    width1 = max(len(str(x)) for x in arr1)
    width2 = max(len(str(x)) for x in arr2)
    width3 = max(len(str(x)) for x in arr3)
    headers = ("Part Name", "Part Colour", "Qt.", "Qt. Got")

    lines = [f"{headers[0]:<{width1}}  {headers[1]:<{width2}}  {headers[2]:<{len(headers[2])}}  {headers[3]}"]

    for a, b, c in zip(arr1, arr2, arr3):
        lines.append(f"{str(a):<{width1}}  {str(b):<{width2}}  {str(c):<{len(headers[2])}}  []")

    return "\n".join(lines)


output = nice_printer(part_names, colour_names, quantity)

with open(f"{set_number}.txt", "w") as file:
    file.write(output)