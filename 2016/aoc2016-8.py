import os

screen = [['.' for _ in range(50)] for _ in range(6)]

with open(os.path.join('data', 'aoc8.txt')) as file:
    for line in map(str.rstrip, file):
        split = line.split()
        if split[0] == 'rect':
            cols, rows = map(int, split[1].split('x'))
            for row in range(rows):
                for col in range(cols):
                    screen[row][col] = '#'

        elif split[1] == 'row':
            i = int(split[2][2:])
            screen[i] = screen[i][-int(split[4]):] + screen[i][:-int(split[4])]

        else:
            i = int(split[2][2:])
            for _ in range(int(split[4])):
                cache = screen[-1][i]
                for row in screen:
                    old = row[i]
                    row[i] = cache
                    cache = old

print(sum(line.count('#') for line in screen))
print('\n'.join(''.join(line) for line in screen))
