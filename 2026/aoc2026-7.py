import os

pos = {}
locations = {}

with open(os.path.join('data', 'aoc7.txt')) as file:
    for line in map(str.rstrip, file):
        what, _, where = line.partition(' is ')
        locations[what] = where


def locate(what):
    if what not in pos:
        where = locations[what]
        if where.startswith('at '):
            x, y = map(int, where.removeprefix('at ').split(','))
            pos[what] = (x, y)
        elif where.startswith('between '):
            left, right = where.removeprefix('between ').split(' and ')
            leftx, lefty = locate(left)
            rightx, righty = locate(right)
            pos[what] = ((leftx + rightx) // 2, (lefty + righty) // 2)
        elif ' from ' in where:
            diff, other = where.split(' from ')
            dx, dy = map(int, diff.split(','))
            x, y = locate(other)
            pos[what] = (x+dx, y+dy)

    return pos[what]

x, y = locate('SHOVEL')
print(f'{x},{y}')
