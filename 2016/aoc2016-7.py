import os
import re

alpha = re.compile('[a-z]+')
regex = re.compile(r'(.)(.)\2\1')

count = 0

with open(os.path.join('data', 'aoc7.txt')) as file:
    for line in file:
        inside = True
        has_outside = has_inside = False
        for block in alpha.finditer(line):
            inside = not inside
            match = regex.search(block[0])
            if match and match[1] != match[2]:
                if inside:
                    has_inside = True
                    break
                else:
                    has_outside = True
        if has_outside and not has_inside:
            count += 1

print(count)
