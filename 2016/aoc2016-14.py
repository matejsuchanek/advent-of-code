import os
import re
from common import md5

def strong_md5(string):
    for _ in range(2017):
        string = md5(string)
    return string


with open(os.path.join('data', 'aoc14.txt')) as file:
    salt = next(file).rstrip()

three = re.compile(r'(.)\1\1')
five = re.compile(r'(.)\1\1\1\1')

for hash_func in (md5, strong_md5):
    index = -1
    positions = []
    cache = {}
    while len(positions) < 64:
        index += 1

        if index not in cache:
            digest = hash_func(f'{salt}{index}')
        else:
            digest = cache.pop(index)

        three_match = three.search(digest)
        if three_match:
            for new_index in range(index+1, index+1001):
                if new_index not in cache:
                    cache[new_index] = hash_func(f'{salt}{new_index}')
                five_match = five.search(cache[new_index])
                if five_match and five_match[1] == three_match[1]:
                    positions.append(index)
                    break

    print(positions[-1])
