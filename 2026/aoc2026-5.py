import os
from collections import deque
from itertools import product

with open(os.path.join('data', 'aoc5.txt')) as file:
    buttons = [b[1:-1] for b in next(file).split()]

def to_int(digits):
    acc = 0
    for d in digits:
        acc = acc * 10 + d
    return acc


def to_digits(val):
    invert = []
    while val:
        val, mod = divmod(val, 10)
        invert.append(mod)
    return invert[::-1]


def push(val, b):
    if b.isdigit():
        val = 10 * val + int(b)
    elif b[0] == '*':
        val *= int(b[1:])
    elif b[0] == '/':
        val //= int(b[1:])
    elif b[1:-1] == '->':
        left, right = map(int, b.split('->'))
        digits = to_digits(val)
        if not digits:
            digits.append(0)
        val = to_int([right if d == left else d for d in digits])
    elif b == 'oct':
        val = to_int(list(map(int, f'{val:o}')))
    elif b == 'bksp':
        val //= 10
    return val


unique = {0}

for i in range(1, 4):
    for seq in product(buttons, repeat=i):
        val = 0
        for b in seq:
            val = push(val, b)
        unique.add(val)

print(sum(unique))

already = {0}
queue = deque([0])
while queue:
    val = queue.popleft()
    for b in buttons:
        new = push(val, b)
        if new in already:
            continue
        if new > 9999:
            continue
        queue.append(new)
        already.add(new)

print(sum(already))
