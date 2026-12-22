import os

with open(os.path.join('data', 'aoc18.txt')) as file:
    input_string = next(file).rstrip()

traps = {'^^.', '.^^', '^..', '..^'}
length = len(input_string)

for top in (40, 400_000):
    plan = []
    plan.append(list(input_string))
    for i in range(1, top):
        plan.append([])
        for j in range(length):
            schema = '.' if j == 0 else plan[i-1][j-1]
            schema += plan[i-1][j]
            schema += plan[i-1][j+1] if j + 1 < length else '.'
            plan[i].append('^' if schema in traps else '.')

    print(sum(line.count('.') for line in plan))
