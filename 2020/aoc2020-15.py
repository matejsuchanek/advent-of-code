import os

with open(os.path.join('data', 'aoc15.txt')) as file:
    init = [int(x) for x in next(file).rstrip().split(',')]

turns = {y: x for x, y in enumerate(init)}

last = init[-1]
del turns[last]

for t in range(len(turns), 30_000_000-1):  # 2020-1
    if last not in turns:
        turns[last] = t
        last = 0
    else:
        tmp = t - turns[last]
        turns[last] = t
        last = tmp

print(last)
