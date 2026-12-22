import os
from collections import deque

toggles = {'.': '#', '#': '.'}
total_ind = 0

with open(os.path.join('data', 'aoc10.txt')) as file:
    for line in file
        lights, *buttons, joltage = line.split()

        configs = [
            [int(x) for x in wiring.strip('()').split(',')]
            for wiring in buttons
        ]

        lights = list(lights.strip('[]'))
        joltage = [int(x) for x in joltage.strip('{}').split(',')]

        queue = deque()
        queue.append((0, ['.'] * len(lights)))
        already = set()
        while queue:
            step, cur = queue.popleft()
            if tuple(cur) in already:
                continue
            already.add(tuple(cur))
            if cur == lights:
                total_ind += step
                break
            for cfg in configs:
                state = list(cur)
                for i in cfg:
                    state[i] = toggles[state[i]]
                queue.append((step + 1, state))

print(total_ind)
