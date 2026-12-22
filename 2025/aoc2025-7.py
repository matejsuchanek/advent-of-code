import os
from collections import defaultdict

splitters = defaultdict(set)

with open(os.path.join('data', 'aoc7.txt')) as file:
    for x, line in enumerate(map(str.rstrip, file)):
        for y, c in enumerate(line):
            if c == 'S':
                layer = x
                beams = {y: 1}
            elif c == '^':
                splitters[x].add(y)

splits = 0

for i in range(layer + 1, max(splitters) + 1):
    next_beams = defaultdict(lambda: 0)
    for beam, count in beams.items():
        if beam in splitters[i]:
            next_beams[beam - 1] += count
            next_beams[beam + 1] += count
            splits += 1
        else:
            next_beams[beam] += count
    beams = next_beams

print(splits)
print(sum(beams.values()))
