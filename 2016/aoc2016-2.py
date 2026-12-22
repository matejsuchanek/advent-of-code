import os

for schema, (x, y) in [
    (
        [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
        ],
        (1, 1)
    ),
    (
        [
            [None,  None,   1,      None,   None],
            [None,  2,      3,      4,      None],
            [5,     6,      7,      8,      9],
            [None,  'A',    'B',    'C',    None],
            [None,  None,   'D',    None,   None],
        ],
        (0, 2)
    ),
]:
    buttons = []
    with open(os.path.join('data', 'aoc2.txt')) as file:
        for line in map(str.rstrip, file):
            for char in line:
                if char == 'U':
                    pos = (x, y-1)
                elif char == 'D':
                    pos = (x, y+1)
                elif char == 'L':
                    pos = (x-1, y)
                elif char == 'R':
                    pos = (x+1, y)
                if all(0 <= i < len(schema) for i in pos):
                    if schema[pos[1]][pos[0]] is not None:
                        x, y = pos
            buttons.append((x, y))

    print(''.join(str(schema[b][a]) for a, b in buttons))
