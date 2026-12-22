import os
from collections import deque

with open(os.path.join('data', 'aoc13.txt')) as file:
    number = int(next(file).rstrip())

target = (31, 39)

queue = deque()
queue.append(
    ((1, 1), 0)
)
visited = {}
while queue:
    pos, steps = queue.popleft()
    if pos == target:
        break
    if pos in visited:
        continue
    visited[pos] = steps
    for dx, dy in [
        (-1, 0),
        (+1, 0),
        (0, -1),
        (0, +1),
    ]:
        x, y = new = (pos[0]+dx, pos[1]+dy)
        if x < 0 or y < 0:
            continue
        ones = f'{x*x + 3*x + 2*x*y + y + y*y + number:b}'.count('1')
        if ones % 2 == 0:
            queue.append((new, steps+1))

print(steps)
print(sum(val <= 50 for val in visited.values()))
