import os

from common import md5

with open(os.path.join('data', 'aoc5.txt')) as file:
    input_string = next(file).rstrip()

i = 0
password = ''
for _ in range(8):
    while True:
        my_hash = md5(f'{input_string}{i}')
        i += 1
        if my_hash.startswith('00000'):
            password += my_hash[5]
            break

print(password)

i = 2_000_000
door = [None] * 8
while any(x is None for x in door):
    while True:
        my_hash = md5(f'{input_string}{i}')
        i += 1
        if my_hash.startswith('00000'):
            x, y = my_hash[5], my_hash[6]
            if x.isdigit() and int(x) < len(door) and door[int(x)] is None:
                door[int(x)] = y
                break

print(''.join(door))
