
from collections import Counter
import heapq

with open("day01.txt") as file:
    counter = Counter(map(int, file))
    print(counter)

def part1(counter, top_x=3):
    top = heapq.nlargest(top_x, counter.items(), key=lambda x: x[1])
    return product(word for word, _ in top)


def part2(counter, bottom_x=3):
    bottom = heapq.nsmallest(bottom_x, counter.items(), key=lambda x: x[1])
    return product(word for word, _ in bottom)


def product(values):
    result = 1
    for value in values:
        result *= value
    return result




print(part1(counter))
print(part2(counter))
