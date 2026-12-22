import os
from collections import defaultdict

bots = defaultdict(list)
outputs = defaultdict(list)

lines = []
with open(os.path.join('data', 'aoc10.txt')) as file:
    for line in map(str.rstrip, file):
        lines.append(line)
        if line.startswith('value'):
            split = line.split()
            bot = split.pop()
            bots[bot].append(int(split[1]))

stop = False
while not stop:
    for line in lines:
        if line.startswith('bot'):
            split = line.split()
            bot = split[1]
            if bot in bots and len(bots[bot]) == 2:
                chips = bots.pop(bot)
                low, high = min(chips), max(chips)
                if high == 61 and low == 17:
                    print(bot)
                if split[5] == 'bot':
                    bots[split[6]].append(low)
                else:
                    outputs[split[6]].append(low)

                if split[-2] == 'bot':
                    bots[split[-1]].append(high)
                else:
                    outputs[split[-1]].append(high)

                if all(outputs.get(x, False) for x in '012'):
                    print(outputs['0'][0] * outputs['1'][0] * outputs['2'][0])
                    stop = True
                    break
