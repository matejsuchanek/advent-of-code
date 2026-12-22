import heapq
import os
import re
from itertools import combinations


def is_acceptable(state):
    for elem in elements:
        chip_floor = state[f'M-{elem}']
        if chip_floor == state[f'G-{elem}']:
            continue
        if state['_gen_in_floor'][chip_floor]:
            return False

    return True


def h(state):
    return (
        state['_gen_in_floor'][1],
        state['_gen_in_floor'][2],
        state['_gen_in_floor'][3],
        state['_gen_in_floor'][4],
        sum(4 - state[key] for key in keys)
    )


regex = re.compile(r'\ban? ([a-z]+(?: generator|-compatible microchip))')
elementR = re.compile(r'([a-z]+)[ \-](.+)')

state = {
    '_elevator': 1,
    '_gen_in_floor': [None] + ([0] * 4),
}

elements = []

with open(os.path.join('data', 'aoc11.txt')) as file:
    for i, line in enumerate(map(str.rstrip, file), start=1):
        for stuff in regex.findall(line):
            match = elementR.match(stuff)
            if match[2] == 'generator':
                elements.append(match[1])
                state[f'G-{match[1]}'] = i
                state['_gen_in_floor'][i] += 1
            else:
                state[f'M-{match[1]}'] = i

#"""
for elem in ('elerium', 'dilithium'):
    elements.append(elem)
    state[f'G-{elem}'] = 1
    state[f'M-{elem}'] = 1
    state['_gen_in_floor'][1] += 1
#"""

elements.sort()
keys = sorted(key for key in state.keys() if not key.startswith('_'))
fp_keys = keys + ['_elevator']

counter = 0
queue = [(h(state), 0, counter, state)]
already = set()

max_steps = 0

while queue:
    _, steps, _, state = heapq.heappop(queue)
    #assert is_acceptable(state)
    if all(state[f'G-{elem}'] == state[f'M-{elem}'] == 4 for elem in elements):
        print(steps)
        break

    fp = tuple(state[key] for key in fp_keys)
    if fp in already:
        continue
    already.add(fp)

    elev_now = state['_elevator']
    same_floor = [stuff for stuff in keys if state[stuff] == elev_now]

    for elev in (elev_now+1, elev_now-1):
        if elev < 1 or elev > 4:
            continue

        for k in (1, 2):
            for pair in combinations(same_floor, k):
                new = dict(state)
                new['_elevator'] = elev
                new['_gen_in_floor'] = state['_gen_in_floor'][:]
                for stuff in pair:
                    new[stuff] = elev
                    if stuff.startswith('G-'):
                        new['_gen_in_floor'][elev_now] -= 1
                        new['_gen_in_floor'][elev] += 1
                if is_acceptable(new):
                    counter += 1
                    heapq.heappush(
                        queue,
                        (h(new), steps + 1, counter, new)
                    )
