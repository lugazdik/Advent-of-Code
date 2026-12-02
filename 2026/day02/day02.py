from collections import Counter

with open("day02.txt") as file:
    instructions = file.read().strip()

ordered_positions = ["r","o","y","g","b","v"]

def part1(instructions):
    distance_traveled = 0
    len_pos = len(ordered_positions)
    for instruction in instructions:
        current_position = distance_traveled % len_pos
        to_move = ordered_positions.index(instruction) - ordered_positions.index(ordered_positions[current_position])
        distance_traveled += to_move if to_move > 0 else len_pos + to_move
    return distance_traveled

def part2(instructions):
    counter = Counter(instructions)
    len_pos = len(ordered_positions)
    distance_traveled = counter["r"] * len_pos
    for i in range(len_pos - 1, 0, -1):
        instruction = ordered_positions[i]
        current_position = distance_traveled % len_pos
        to_move = ordered_positions.index(instruction) - ordered_positions.index(ordered_positions[current_position])
        if counter[instruction] > 1:
            distance_traveled += (counter[instruction] - 1) * len_pos
            distance_traveled += to_move if to_move > 0 else len_pos + to_move
        elif counter[instruction] == 1:
            distance_traveled += to_move if to_move > 0 else len_pos + to_move
    return distance_traveled

print(part1(instructions))
print(part2(instructions))