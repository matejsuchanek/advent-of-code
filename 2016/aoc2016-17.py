import os
from common import md5

with open(os.path.join('data', 'aoc17.txt')) as file:
    input_string = next(file).rstrip()

def move(pos, key):
    my_hash = md5(input_string + key)
    if pos == target:
        ways.append(key)
        return
    for i in range(4):
        if my_hash[i] not in 'bcdef':
            continue
        if i == 0:  #up
            new_pos = (pos[0], pos[1] - 1)
            new_key = key + 'U'
        elif i == 1:  #down
            new_pos = (pos[0], pos[1] + 1)
            new_key = key + 'D'
        elif i == 2:  #left
            new_pos = (pos[0] - 1, pos[1])
            new_key = key + 'L'
        elif i == 3:  #right
            new_pos = (pos[0] + 1, pos[1])
            new_key = key + 'R'
        if all(0 <= x < 4 for x in new_pos):
            move(new_pos, new_key)


target = (3, 3)

ways = []
move((0, 0), '')

print(min(ways, key=len))
print(len(max(ways, key=len)))
