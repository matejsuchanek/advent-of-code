import os
from collections import deque
from math import prod

by_region = []

with open(os.path.join('data', 'aoc10.txt')) as file:
    while True:
        grid = []
        robots = []
        instr = 0
        row = 0
        for line in map(str.rstrip, file):
            if not line:
                break
            grid.append(line)
            for y, c in enumerate(line):
                if c == '@':
                    robots.append((row, y))
            row += 1

        if not grid:
            break

        for start in robots:
            queue = deque()
            queue.append((0, start))
            already = set()
            while queue:
                step, (x, y) = queue.popleft()
                if grid[x][y] == 'S':
                    break
                if (x, y) in already:
                    continue
                already.add((x, y))
                for nx, ny in [
                    (x, y-1),
                    (x, y+1),
                    (x-1, y),
                    (x+1, y),
                ]:
                    if grid[nx][ny] != '#':
                        queue.append((step + 1, (nx, ny)))

            instr += step

        by_region.append(instr)

print(prod(by_region))
