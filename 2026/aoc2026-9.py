import os

with open(os.path.join('data', 'aoc9.txt')) as file:
    lines_raw = [list(line.rstrip()) for line in file]

lines = []
lines.append(['#'] * (len(lines_raw[0]) + 2))
for line in lines_raw:
    lines.append(['#'] + line + ['#'])
lines.append(['#'] * (len(lines_raw[0]) + 2))

del lines_raw

microseconds = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

run_again = True
while run_again:
    run_again = False
    for i in range(1, len(lines)-1):
        for j in range(1, len(lines[i])-1):
            if lines[i][j] != '.':
                continue

            top = lines[i-1][j]
            bottom = lines[i+1][j]
            left = lines[i][j-1]
            right = lines[i][j+1]

            if top in '7F|' and bottom in 'JL|':
                lines[i][j] = '|'
                run_again = True
            elif left in '#|7J' and right in '#|FL':
                lines[i][j] = '|'
                run_again = True

            elif left in 'LF-' and right in '7J-':
                lines[i][j] = '-'
                run_again = True
            elif top in '#-JL' and bottom in '#-7F':
                lines[i][j] = '-'
                run_again = True

            elif right in '-7J' and bottom in '|JL':
                lines[i][j] = 'F'
                run_again = True
            elif left in '|#7J' and top in '-#JL':
                lines[i][j] = 'F'
                run_again = True

            elif left in '-FL' and bottom in '|JL':
                lines[i][j] = '7'
                run_again = True
            elif top in '-#JL' and right in '|#FL':
                lines[i][j] = '7'
                run_again = True

            elif top in '|7F' and right in '-7J':
                lines[i][j] = 'L'
                run_again = True
            elif left in '|#7J' and bottom in '-#7F':
                lines[i][j] = 'L'
                run_again = True

            elif top in '|7F' and left in '-FL':
                lines[i][j] = 'J'
                run_again = True
            elif bottom in '#-7F' and right in '|#FL':
                lines[i][j] = 'J'
                run_again = True

ms = 0
for i in range(1, len(lines)-1):
    for j in range(1, len(lines[i])-1):
        factor = microseconds.get(lines[i][j], 0)
        ms += factor * (i + 1000 * (j-1))

print(ms)
