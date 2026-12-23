import os

codes = []

with open(os.path.join('data', 'aoc4.txt')) as file:
    for line in map(str.rstrip, file):
        codes.append(line)

codes.append(''.join(codes))

lengths = []
for code in codes:
    for i in range(1, len(code)+1):
        if all(
            len(set(code[start::i].replace('?', ''))) <= 1
            for start in range(i)
        ):
            lengths.append(i)
            break

last = lengths.pop()
total = sum(lengths)
print(total)
print(last)
