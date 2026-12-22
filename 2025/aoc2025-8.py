import math
import os

circuits = {}
distances = {}

with open(os.path.join('data', 'aoc8.txt')) as file:
    for line in map(str.rstrip, file):
        x, y, z = map(int, line.split(','))
        t = (x, y, z)

        for other in circuits:
            distances[t, other] = sum(pow(t[i] - other[i], 2) for i in range(3))

        circuits[t] = {t}

queue = sorted(distances, key=distances.get)

for i, pair in enumerate(queue):
    if i == 1000:
        lengths = {id(circ): len(circ) for circ in circuits.values()}
        res = math.prod(sorted(lengths.values())[-3:])
        print(res)
        del lengths

    first_c, second_c = map(circuits.get, pair)
    if first_c is not second_c:
        first, second = pair
        new = circuits[first] | circuits[second]
        if len(new) == len(circuits):
            print(first[0] * second[0])
            break
        for box in new:
            circuits[box] = new
