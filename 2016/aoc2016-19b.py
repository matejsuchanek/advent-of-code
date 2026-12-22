import gc
import os

with open(os.path.join('data', 'aoc19.txt')) as file:
    input_int = int(next(file).rstrip())

elves = list(range(input_int))
iterator = elves[:]
iterator.pop()
gc.disable()

length = len(elves)

idx = 0
for _ in iterator:
    remove = idx + length // 2
    if length <= remove:
        remove -= length
    elves.pop(remove)
    length -= 1
    if idx <= remove:
        idx += 1
    if length <= idx:
        idx -= length

last = elves.pop()
print(last + 1)
