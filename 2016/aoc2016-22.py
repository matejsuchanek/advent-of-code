import itertools
import os
import re
from collections import deque

lineR = re.compile(r'node-x(\d+)-y(\d+)\s*(\d+)T\s*(\d+)T\s*(\d+)T')

data = {}
moves = [
    (0, -1),
    (0, +1),
    (+1, 0),
    (-1, 0),
]

with open(os.path.join('data', 'aoc22.txt')) as file:
    for line in file:
        if match := lineR.search(line):
            x, y, size, used, avail = map(int, match.groups())
            data[x, y] = {
                'size': size,
                'used': used,
                'avail': avail,
            }

nodes = list(data.keys())

viable = 0
for a, b in itertools.permutations(nodes, 2):
    if 0 < data[a]['used'] <= data[b]['avail']:
        viable += 1

print(viable)

