import os
from itertools import cycle
from collections import Counter

seq = 'roygbv'

with open(os.path.join('data', 'aoc2.txt')) as file:
    prog = next(file).strip()

dist = 0
iseq = cycle(seq)
next(iseq)
for c in prog:
    cur = 0
    while True:
        cur += 1
        if next(iseq) == c:
            break
    dist += cur

print(dist)

multiset = Counter(prog)
steps = list(range(6, 0, -1))
pos = 0
dist = 0
for _ in range(len(prog)):
    for i in steps:
        c = seq[(pos + i) % 6]
        if multiset[c] > 0:
            dist += i
            pos += i
            multiset[c] -= 1
            break

print(dist)
