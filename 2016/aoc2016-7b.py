import os

with open(os.path.join('data', 'aoc7.txt')) as file:
    print(
        sum(
            [
                any(
                    line[i] == line[i+2]
                    and line[i] != line[i+1]
                    and line[:i].count('[') == line[:i].count(']')
                    and any(
                        line[j] == line[i+1]
                        and line[j+1] == line[i]
                        and line[j+2] == line[i+1]
                        and line[:j].count('[') > line[:j].count(']')
                        for j in range(line.index('[') + 1, line.rindex(']') - 1)
                    )
                    for i in range(len(line) - 2)
                )
                for line in map(str.rstrip, file)
            ]
        )
    )
