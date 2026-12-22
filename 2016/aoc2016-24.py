import os

from heapq import heappush, heappop


def dfs(node, cost, already, ret):
    if len(already) == top:
        return cost + (dist[node, 0] if ret else 0)
    already.add(node)
    sub = []
    for n in range(1, top + 1):
        if n not in already:
            sub.append(dfs(n, cost + dist[node, n], already, ret))
    already.remove(node)
    return min(sub)


positions = {}
grid = []
with open(os.path.join('data', 'aoc24.txt')) as file:
    for r, line in enumerate(map(str.rstrip, file)):
        for i, c in enumerate(line):
            if c.isdigit():
                positions[int(c)] = (r, i)
        grid.append(line)

top = max(positions)
dist = {}
for n in range(top + 1):
    start = positions[n]
    for tgt in range(n + 1, top + 1):
        end = positions[tgt]
        heap = [(0, start)]
        already = set()
        while True:
            d, pos = heappop(heap)
            if pos == end:
                break
            if pos in already:
                continue
            already.add(pos)
            adj = [
                (pos[0], pos[1] + 1),
                (pos[0], pos[1] - 1),
                (pos[0] + 1, pos[1]),
                (pos[0] - 1, pos[1]),
            ]
            for loc in adj:
                (x, y) = loc
                c = grid[x][y]
                if c == '.' or c.isdigit():
                    if loc not in already:
                        heappush(heap, (d + 1, loc))

        dist[n, tgt] = dist[tgt, n] = d

print(dfs(0, 0, set(), False))
print(dfs(0, 0, set(), True))
