import os
from collections import deque


def every_other(queue):
    ret = False
    for x in queue:
        ret = not ret
        if ret:
            yield x


with open(os.path.join('data', 'aoc19.txt')) as file:
    input_int = int(next(file).rstrip())

elves = deque(range(input_int))
length = len(elves)

while length > 1:
    elves = deque(every_other(elves))
    if length % 2 == 1:
        elves.popleft()
    length = len(elves)

print(elves.pop() + 1)
