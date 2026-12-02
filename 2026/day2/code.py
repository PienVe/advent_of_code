with open("input.txt", "r") as file:
    instructions = "".join(file.read().split())

#part 1

path = "roygbv"
current_position = 0  # De robot start op rood.
total_distance = 0

for destination in instructions:
    next_position = path.index(destination)

    steps = (next_position - current_position) % len(path)
    if steps == 0:
        steps = len(path)

    total_distance += steps
    current_position = next_position

print(total_distance)
