import itertools
import os


def scramble(password):
    for line in lines:
        split = line.split()
        if split[0] == 'swap':
            if split[1] == 'letter':
                first = password.index(split[2])
            else:
                first = int(split[2])
            if split[4] == 'letter':
                second = password.index(split[5])
            else:
                second = int(split[5])
            temp = password[second]
            password[second] = password[first]
            password[first] = temp
        elif split[0] == 'move':
            fr = int(split[2])
            to = int(split[5])
            password.insert(to, password.pop(fr))
        elif split[0] == 'rotate':
            if split[1] == 'based':
                direct = 'right'
                times = 1 + password.index(split[-1])
                if times > 4:
                    times += 1
            else:
                direct = split[1]
                times = int(split[2])
            if direct == 'left':
                for x in range(times):
                    password.append(password.pop(0))
            elif direct == 'right':
                for x in range(times):
                    password.insert(0, password.pop())
        elif split[0] == 'reverse':
            start, end = map(int, (split[2], split[4]))
            password[start:end + 1] = list(reversed(password[start:end + 1]))
    return password


with open(os.path.join('data', 'aoc21.txt')) as file:
    lines = list(map(str.rstrip, file))

print(''.join(scramble(list('abcdefgh'))))

for password in itertools.permutations('abcdefgh'):
    if list('fbgdceah') == scramble(list(password)):
        print(''.join(password))
        break
