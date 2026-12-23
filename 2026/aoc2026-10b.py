import os
from heapq import *
from math import prod


def prio(positions, step):
    return (
        step + max(
            abs(pos[0] - shel[0]) + abs(pos[1] - shel[1])
            for pos, shel in zip(positions, shelters)
        ),
        -step
    )


by_region = []

with open(os.path.join('data', 'aoc10.txt')) as file:
    while True:
        grid = []
        robots = []
        shelters = []
        instr = 0
        row = 0
        for line in map(str.rstrip, file):
            if not line:
                break
            grid.append(line)
            for y, c in enumerate(line):
                if c == '@':
                    robots.append((row, y))
                elif c == 'S':
                    shelters.append((row, y))
            row += 1

        if not grid:
            break

        start = tuple(robots)
        queue = [(prio(start, 0), 0, start)]
        already = set()
        while queue:
            _, step, positions = heappop(queue)
            if all(grid[x][y] == 'S' for x, y in positions):
                break
            if positions in already:
                continue
            already.add(positions)
            nstep = step + 1
            for dx, dy in [
                (0, -1),
                (0, +1),
                (-1, 0),
                (+1, 0),
            ]:
                new_positions = tuple(
                    (x+dx, y+dy)
                    if grid[x+dx][y+dy] != '#'
                    else (x, y)
                    for x, y in positions
                )
                if new_positions not in already:
                    heappush(queue, (prio(new_positions, nstep), nstep, new_positions))

        del queue
        by_region.append(step)

print(prod(by_region))
