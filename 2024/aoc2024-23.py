import os
from collections import defaultdict

graph = defaultdict(list)

with open(os.path.join('data', 'aoc23.txt')) as file:
    for line in map(str.rstrip, file):
        left, _, right = line.partition('-')
        graph[left].append(right)
        graph[right].append(left)

components = set()
for node in graph:
    for i, adj in enumerate(graph[node]):
        for other in graph[node][i+1:]:
            if other in graph[adj]:
                n1, n2, n3 = sorted((node, adj, other))
                components.add((n1, n2, n3))

total = sum(
    any(n.startswith('t') for n in comp)
    for comp in components
)
print(total)


def dfs(component):
    best = component[:]
    last = component[-1]
    for node in graph[last]:
        if node > last and all(node in graph[n] for n in component):
            component.append(node)
            candidate = dfs(component)
            component.pop()
            if len(candidate) > len(best):
                best = candidate

    return best


best = []
for node in graph:
    candidate = dfs([node])
    if len(candidate) > len(best):
        best = candidate

print(','.join(sorted(best)))
