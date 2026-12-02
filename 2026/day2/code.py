from collections import Counter

with open("input.txt", "r") as file:
    instructions = "".join(file.read().split())

#part 1

def get_index(path):
    current_position = 0
    total_distance = 0

    for destination in instructions:
        next_position = path.index(destination)

        steps = (next_position - current_position) % len(path)
        if steps == 0:
            steps = len(path)

        total_distance += steps
        current_position = next_position

    return total_distance

distance = get_index("roygbv")
print(f"The distance is {distance}")


#part 2
def biggest_distance(path):
    remaining = Counter(instructions)
    current_position = path.index("r")
    total_distance = 0
    while remaining:
        for steps in range(len(path), 0, -1):
            next_position = (current_position + steps) % len(path)
            destination = path[next_position]
            if remaining[destination] > 0:
                total_distance += steps
                current_position = next_position
                remaining[destination] -= 1
                if remaining[destination] == 0:
                    del remaining[destination]
                break
    return total_distance

print(f"The biggest distance is {biggest_distance('roygbv')}")
