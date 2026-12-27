import os
from collections import deque


def iter_next(node):
    (x, y), keys = node
    for dx, dy in dirs:
        new_x, new_y = x + dx, y + dy
        if not (0 <= new_x < len(maze)):
            continue
        if not (0 <= new_y < len(maze[new_x])):
            continue
        obj = maze[new_x][new_y]
        if obj in ('.', '@'):
            yield (new_x, new_y), keys
        elif obj in KEYS:
            if obj not in keys:
                yield (new_x, new_y), ''.join(sorted(keys + obj))
            else:
                yield (new_x, new_y), keys
        elif obj in DOORS:
            if obj.lower() in keys:
                yield (new_x, new_y), keys


KEYS = set('abcdefghijklmnopqrstuvwxyz')
DOORS = set('abcdefghijklmnopqrstuvwxyz'.upper())

dirs = [(0, 1), (1, 0), (-1, 0), (0, -1)]

queue = deque()
closed = set()

all_keys = set()
maze = []
with open(os.path.join('data', 'aoc18.txt')) as file:
    for x, line in enumerate(map(str.strip, file)):
        maze.append(list(line))
        all_keys.update(KEYS & set(line))
        i = line.find('@')
        if i > -1:
            start = x, i

queue.append((0, (start, '')))
closed.add((start, ''))

all_keys = ''.join(sorted(all_keys))

while queue:
    step, node = queue.popleft()
    _, keys = node
    if keys == all_keys:
        print(step)
        break
    for next_ in iter_next(node):
        if next_ not in closed:
            queue.append((step + 1, next_))
            closed.add(next_)

