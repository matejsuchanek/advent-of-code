import os

grid = []

with open(os.path.join('data', 'aoc3.txt')) as file:
    for line in map(str.rstrip, file):
        grid.append(line)

squares = 0
for x, row in enumerate(grid):
    for y, c in enumerate(row):
        if c != '#':
            continue
        for n in range(y+1, len(row)):
            if row[n] != '#':
                continue
            side = n - y
            if (x + side) < len(grid) \
               and grid[x+side][y] == grid[x+side][n] == '#':
                squares += 1

print(squares)

squares = 0
for x, row in enumerate(grid):
    for y, c in enumerate(row):
        if c != '#':
            continue

        for m in range(x, len(grid)):
            for n in range(y+1, len(grid[x])):
                if grid[m][n] != '#':
                    continue
                diffx = m - x
                diffy = n - y
                if not (0 <= (m + diffy) < len(grid)):
                    continue
                if not (0 <= (n - diffx) < len(grid[m + diffy])):
                    continue
                if not (0 <= (x + diffy) < len(grid)):
                    continue
                if not (0 <= (y - diffx) < len(grid[x + diffy])):
                    continue
                if grid[m + diffy][n - diffx] == grid[x + diffy][y - diffx] == '#':
                    squares += 1

print(squares)
