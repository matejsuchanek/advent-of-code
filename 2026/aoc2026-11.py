import os
import re

regex = re.compile(r'-?\d+')
is_digit = lambda x: bool(regex.fullmatch(x))

lines = []
acc = 2026

with open(os.path.join('data', 'aoc11.txt')) as file:
    for line in map(str.rstrip, file):
        lines.append(line)
        ops = line.split()
        if ops[2] == 'acc' and ops[3] == '+' and is_digit(ops[4]):
            new_value = acc + int(ops[4])
        elif is_digit(ops[2]) and ops[3] == '-' and ops[4] == 'acc':
            new_value = int(ops[2]) - acc

        if len(ops) == 9 and ops[5] == 'if' and ops[6] == 'acc' and ops[7] in '<>' and is_digit(ops[8]):
            if ops[7] == '<' and acc < int(ops[8]):
                acc = new_value
            elif ops[7] == '>' and acc > int(ops[8]):
                acc = new_value
        else:
            acc = new_value

print(acc)

