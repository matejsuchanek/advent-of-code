import os

with open(os.path.join('data', 'aoc16.txt')) as file:
    input_string = list(map(int, next(file).rstrip()))

for max_len in (272, 35_651_584):
    string = input_string[:]
    while len(string) < max_len:
        app = [1 - i for i in reversed(string)]
        string.append(0)
        string.extend(app)
        del app

    del string[max_len:]

    while len(string) % 2 == 0:
        string = [
            int(string[i] == string[i+1])
            for i in range(0, len(string), 2)
        ]

    print(''.join(map(str, string)))
