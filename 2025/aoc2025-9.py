import os

moves = [
    (+1, 0),
    (-1, 0),
    (0, +1),
    (0, -1),
]

tiles = []
best = 0

with open(os.path.join('data', 'aoc9.txt')) as file:
    for line in map(str.rstrip, file):
        x, y = map(int, line.split(','))
        for other in tiles:
            area = (abs(other[0] - x) + 1) * (abs(other[1] - y) + 1)
            if area > best:
                best = area
        
        tiles.append((x, y))

print(best)

