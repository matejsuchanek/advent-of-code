import os

ranges = []
with open(os.path.join('data', 'aoc20.txt')) as file:
    for line in map(str.rstrip, file):
        split = line.split('-')
        ranges.append((int(split[0]), int(split[1]) + 1))

i = 0
while True:
    for low, high in ranges:
        if low <= i < high:
            i = high
            break
    else:
        break
print(i)

i = 0
allowed = 0
while i < (2 ** 32):
    for low, high in ranges:
        if low <= i < high:
            i = high
            break
    else:
        i += 1
        allowed += 1

print(allowed)
