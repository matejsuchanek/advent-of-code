import os

init_discs = []
with open(os.path.join('data', 'aoc15.txt')) as file:
    for line in map(str.rstrip, file):
        split = line.split()
        init_discs.append(
            (int(split[3]), int(split[11][:-1]))
        )

for app in [[], [(11, 0)]]:
    dics = init_discs + app
    step = 0
    while True:
        add = False
        for i, disc in enumerate(discs, start=1):
            cur = (disc[1] + step + i) % disc[0]
            if cur > 0:
                add = True
                break
        if not add:
            break
        step += 1

    print(step)
