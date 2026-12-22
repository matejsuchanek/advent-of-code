import os
import re

alpha = 'abcdefghijklmnopqrstuvwxyz'
regex = re.compile(r'([a-z\-]+)\-(\d+)\[([a-z]+)\]')

real = 0
the_id = None

with open(os.path.join('data', 'aoc4.txt')) as file:
    for line in map(str.rstrip, file):
        match = regex.fullmatch(line)
        groups = match.groups()

        name = groups[0].replace('-', '')
        sector_id = int(groups[1])
        checksum = groups[2]

        counter = dict.fromkeys(alpha, 0)
        for c in name:
            counter[c] += 1

        letters = sorted([
            (-counter[letter], letter)
            for letter in set(name)
        ])

        if checksum == ''.join(x[1] for x in letters[:5]):
            real += sector_id
            real_name = ''.join(
                alpha[(alpha.index(c) + sector_id) % len(alpha)]
                if c in alpha
                else c
                for c in groups[0].replace('-', ' ')
            )
            if 'north' in real_name:
                the_id = sector_id

print(real)
print(the_id)
