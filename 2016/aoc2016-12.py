import os

with open(os.path.join('data', 'aoc12.txt')) as file:
    triplets = [line.rstrip().split() for line in file]

for c in (0, 1):
    regs = {'a': 0, 'b': 0, 'c': c, 'd': 0}
    i = 0
    while i < len(triplets):
        split = triplets[i]
        if split[0] == 'cpy':
            if split[1] in regs:
                regs[split[2]] = regs[split[1]]
            else:
                regs[split[2]] = int(split[1])
        elif split[0] == 'inc':
            regs[split[1]] += 1
        elif split[0] == 'dec':
            regs[split[1]] -= 1
        elif split[0] == 'jnz':
            if split[1] in regs:
                if regs[split[1]] != 0:
                    i += int(split[2])
                    continue
            else:
                if int(split[1]) != 0:
                    i += int(split[2])
                    continue
        i += 1

    print(regs['a'])
