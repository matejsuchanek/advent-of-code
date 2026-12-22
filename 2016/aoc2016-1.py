import os

with open(os.path.join('data', 'aoc1.txt')) as file:
    steps = next(file).split(', ')

locations = {(0, 0)}
x, y = 0, 0

current_face = 'N'
dirs = ['N', 'E', 'S', 'W']
dir_index = 0
first = None

for i in steps:
    if i.startswith('L'):
        dir_index -= 1
    else:
        dir_index += 1
    dir_index %= 4

    current_face = dirs[dir_index]
    add = int(i[1:])
    multiply = -1 if current_face in ['S', 'W'] else 1

    if current_face in ['N', 'S']:
        for _ in range(add):
            x += multiply
            if (x, y) in locations and not first:
                first = (x, y)
            locations.add((x, y))
    else:
        for _ in range(add):
            y += multiply
            if (x, y) in locations and not first:
                first = (x, y)
            locations.add((x, y))

print(abs(x) + abs(y))
print(abs(first[0]) + abs(first[1]))
