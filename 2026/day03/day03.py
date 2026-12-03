with open("day03.txt", "r") as file:
    grid = [list(line) for line in file.read().splitlines()]


def find_squares(grid, row, col):
    squares = 0
    for i in range(col+1, len(grid[0])):
        if i < len(grid[0]) and grid[row][i] == "#":
            size = i - col
            if size + row < len(grid) and grid[row + size][col] == "#" and grid[row + size][i] == "#":
                squares += 1
    return squares


def part1(grid):
    columns = len(grid[0])
    rows = len(grid)
    squares = 0
    for row in range(rows):
        for col in range(columns):
            if grid[row][col] == "#":
                squares += find_squares(grid, row, col)
    return squares


def part2(grid):
    rows = len(grid)
    columns = len(grid[0])
    points = [
        (row, col)
        for row in range(rows)
        for col in range(columns)
        if grid[row][col] == "#"
    ]
    point_set = set(points)
    squares = set()
    for row, col in points:
        for row2, col2 in points:
            if (row, col) == (row2, col2):
                continue
            d_row, d_col = row2 - row, col2 - col
            row3, col3 = row2 - d_col, col2 + d_row
            row4, col4 = row - d_col, col + d_row
            if (row3, col3) in point_set and (row4, col4) in point_set:
                squares.add(frozenset([(row, col), (row2, col2), (row3, col3), (row4, col4)]))
    return len(squares)


print(part1(grid))
print(part2(grid))