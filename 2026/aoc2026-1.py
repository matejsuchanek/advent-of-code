import os
from collections import defaultdict

numbers = []

with open(os.path.join('data', 'aoc1.txt')) as file:
    for line in file:
        numbers.append(int(line))

count = defaultdict(int)
for num in numbers:
    count[num] += 1

in_order = sorted(count, key=count.get)
print(in_order[-3] * in_order[-2] * in_order[-1])
print(in_order[0] * in_order[1] * in_order[2])
