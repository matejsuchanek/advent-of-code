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

