import os
from collections import defaultdict
from math import sqrt

conn = defaultdict(set)

with open(os.path.join('data', 'aoc6.txt')) as file:
    for line in map(str.rstrip, file):
        left, others = line.split('-')
        left = int(left)
        for to in map(int, others.split(',')):
            conn[left].add(to)
            conn[to].add(left)

side = round(sqrt(len(conn)))

grid = []
for _ in range(side):
    grid.append([None] * side)

corners = set()
borders = set()
inside = set()
for node, conns in conn.items():
    if len(conns) == 2:
        corners.add(node)
    elif len(conns) == 3:
        borders.add(node)
    elif len(conns) == 4:
        inside.add(node)

top_left = min(corners)
corners.discard(top_left)

cur = top_left
around = [top_left]
already = {top_left}
for i in range(4):
    while True:
        select = (conn[cur] & borders) - already
        if not select:
            break
        new = min(select)
        select.discard(new)
        around.append(new)
        already.add(new)
        cur = new

    pool = {c for c in corners if cur in conn[c]}
    assert (i < 3) is bool(pool)
    if pool:
        cur = pool.pop()
        already.add(cur)
        around.append(cur)
        corners.discard(cur)

assert len(around) == 4*(side-1)

around_it = iter(around)
for i in range(side-1):
    grid[0][i] = next(around_it)
for i in range(side-1):
    grid[i][-1] = next(around_it)
for i in range(side-1):
    grid[-1][side-i-1] = next(around_it)
for i in range(side-1):
    grid[side-1-i][0] = next(around_it)

assert next(around_it, None) is None

for i in range(1, side-1):
    for j in range(1, side-1):
        indices = [(i-1, j), (i+1, j), (i, j-1), (i, j+1)]
        neigh = {
            grid[x][y]
            for x, y in indices
            if grid[x][y] is not None
        }
        pool = {node for node in inside if neigh <= conn[node] and node not in already}
        assert len(pool) == 1, f'{pool}'
        new = pool.pop()
        grid[i][j] = new
        already.add(new)

print(grid[side // 2][side // 2])

offset = {
    1: (47,30),
    2: (29,59),
    3: (56,35),
}
coords = {}
for x, row in enumerate(grid):
    for y, n in enumerate(row):
        coords[n] = (x, y)

for tr in [
    lambda x, y: (x, y),
    lambda x, y: (y, side - 1 - x),
    lambda x, y: (side - 1 - x, side - 1 - y),
    lambda x, y: (side - 1 - y, x),

    lambda x, y: (x, side - 1 - y),
    lambda x, y: (side - 1 - y, side - 1 - x),
    lambda x, y: (side - 1 - x, y),
    lambda x, y: (y, x),
]:
    new_x, new_y = tr(*coords[1])
    shift_x = offset[1][0] - new_x
    shift_y = offset[1][1] - new_y

    x2, y2 = tr(*coords[2])
    x2 += shift_x
    y2 += shift_y
    x3, y3 = tr(*coords[3])
    x3 += shift_x
    y3 += shift_y
    if (x2, y2) == offset[2] and (x3, y3) == offset[3]:
        X, Y = tr(*coords[2026])
        X += shift_x
        Y += shift_y
        print(f'{X},{Y}')
        break
