import os

with open(os.path.join('data', 'aoc8.txt')) as file:
    seed = next(file).removeprefix('Seed:').strip()
    start = int(next(file).removeprefix('Password start:').strip())
    length = int(next(file).removeprefix('Password length:').strip())

password = seed

step = 1
while len(password[start:start+length]) < length:
    password += password[step-1:2*step-1][::-1]
    step += 1

print(password[start-1:start+length-1])
