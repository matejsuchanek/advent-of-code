import os
from collections import defaultdict

counters = defaultdict(lambda: defaultdict(int))

with open(os.path.join('data', 'aoc6.txt')) as file:
    for line in map(str.rstrip, file):
        for i, c in enumerate(line):
            counters[i][c] += 1

most_common = ''.join(
    max(counter, key=counter.get)
    for counter in counters.values()
)
print(most_common)

least_common = ''.join(
    min(counter, key=counter.get)
    for counter in counters.values()
)
print(least_common)
