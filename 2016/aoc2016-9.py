import os

with open(os.path.join('data', 'aoc9.txt')) as input_string:
    input_string = next(input_string).rstrip()

index = 0
while input_string.find('(', index) > -1:
    index = input_string.index('(', index)
    close = input_string.index(')', index)
    length, times = map(int, input_string[index+1:close].split('x'))
    new_string = input_string[close+1:close+length+1] * times
    input_string = input_string[:index] + new_string + input_string[close+length+1:]
    index += len(new_string)

print(len(input_string))


def decompress(text):
    if '(' not in text:
        return len(text)

    i = size = 0
    while text.find('(', i) > -1:
        if text[i] != '(':
            step = text.index('(', i) - i
            size += step
            i += step
        close = text.index(')', i)
        length, times = map(int, text[i + 1:close].split('x'))
        i = close + length + 1
        size += decompress(text[close + 1:i]) * times

    return size


print(decompress(input_string))
