import os
from collections import deque
from heapq import *


def bfs(state, start):
    queue = deque()
    queue.append((start, 0))
    reachable = {}
    while queue:
        node, length = queue.popleft()
        if node in reachable:
            continue
        reachable[node] = length
        for dx, dy in [
            (0, -1),
            (0, +1),
            (-1, 0),
            (+1, 0),
        ]:
            new = (node[0] + dx, node[1] + dy)
            if new in walls:
                continue
            if not any(new in state[c] for c in 'ABCD'):
                queue.append((new, length+1))
    return reachable


walls = set()
amphipods = {}
a_to_cost = {'A': 1, 'B': 10, 'C': 100, 'D': 1000}

with open(os.path.join('data', 'aoc23.txt')) as file:
    for x, line in enumerate(map(str.rstrip, file)):
        for y, c in enumerate(line):
            if c == '#':
                walls.add((x, y))
            elif c in 'ABCD':
                amphipods.setdefault(c, []).append((x, y))

all_goals = sum(amphipods.values(), start=[])

x_pos = sorted({x for x, y in all_goals})
y_pos = sorted({y for x, y in all_goals})

del all_goals

c_to_y = dict(zip('ABCD', y_pos))
target = {
    c: [(x, y) for x in x_pos]
    for c, y in c_to_y.items()
}

x_hall = min(x_pos) - 1
x_bottom = max(x_pos)
stops = {
    (x_hall, y) for y in range(1, 12)
    if y not in c_to_y.values()
}

incr = 0
queue = [(0, incr, amphipods)]
already = set()

best = 0

while queue:
    cost, _, state = heappop(queue)
    if state == target:
        break

    t_state = tuple(sum((state[c] for c in 'ABCD'), start=[]))
    if t_state in already:
        continue
    already.add(t_state)

    pos_to_c = {
        pos: c
        for c in state
        for pos in state[c]
    }

    for c, nodes in state.items():
        for i, node in enumerate(nodes):
            reachable = bfs(state, node)
            if node[0] == x_hall:
                for x in range(x_bottom, x_hall, -1):
                    goto = (x, c_to_y[c])
                    if pos_to_c.get(goto) != c:
                        if goto in reachable:
                            new_state = dict(state)
                            new_state[c] = sorted(
                                [other for j, other in enumerate(nodes) if j != i]
                                + [goto]
                            )
                            new_cost = cost + a_to_cost[c] * reachable[goto]
                            incr += 1
                            heappush(
                                queue,
                                (new_cost, incr, new_state)
                            )
                        break
            else:
                for goto in stops & reachable.keys():
                    new_state = dict(state)
                    new_state[c] = sorted(
                        [other for j, other in enumerate(nodes) if j != i]
                        + [goto]
                    )
                    new_cost = cost + a_to_cost[c] * reachable[goto]
                    incr += 1
                    heappush(
                        queue,
                        (new_cost, incr, new_state)
                    )

print(cost)
