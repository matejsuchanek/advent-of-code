import os
from collections import defaultdict
from functools import lru_cache


@lru_cache(maxsize=None)
def dfs(node, to):
    if node == to:
        return 1
    else:
        return sum(dfs(n, to) for n in inverse[node])


inverse = defaultdict(list)

with open(os.path.join('data', 'aoc11.txt')) as file:
    for line in map(str.rstrip, file):
        start, nodes = line.split(': ')
        for node in nodes.split():
            inverse[node].append(start)

total = dfs('out', to='you')
print(total)

total = (
    dfs('out', to='dac')
    * dfs('dac', to='fft')
    * dfs('fft', to='svr')
) + (
    dfs('out', to='fft')
    * dfs('fft', to='dac')
    * dfs('dac', to='svr')
)

print(total)
