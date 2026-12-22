import os

with open(os.path.join('data', 'aoc3.txt')) as file:
    triplets = [list(map(int, line.split())) for line in file]

valid = 0
for x, y, z in triplets:
    if x + y > z and y + z > x and z + x > y:
        valid += 1

print(valid)

valid = 0
for j in range(0, len(triplets), 3):
    x, y, z = triplets[j:j+3]
    for k in range(3):
        if x[k] + y[k] > z[k] and y[k] + z[k] > x[k] and z[k] + x[k] > y[k]:
            valid += 1

print(valid)
