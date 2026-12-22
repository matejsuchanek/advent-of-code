import os

with open(os.path.join('data', 'aoc23.txt')) as file:
    lines = [line.rstrip().split() for line in file]

i = 0
for a in [7]:
    regs = {'a': a}
    while i < len(lines):
        i = max(0, i)
        split = lines[i]
        if split[0] == 'tgl':
            if i + regs[split[1]] >= len(lines):
                i += 1
                continue
            split1 = lines[i + regs[split[1]]]
            if len(split1) > 2:
                if split1[0] == 'jnz':
                    split1[0] = 'cpy'
                else:
                    split1[0] = 'jnz'
            else:
                if split1[0] == 'inc':
                    split1[0] = 'dec'
                else:
                    split1[0] = 'inc'
            lines[i + regs[split[1]]] = split1[:]
        elif split[0] == 'cpy':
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
                val = regs[split[1]]
            else:
                val = int(split[1])
            if val:
                i += int(regs[split[2]] if split[2] in regs else split[2])
                continue
        i += 1
    print(regs['a'])
