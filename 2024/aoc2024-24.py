import os


def value_for(wire):
    if wire not in outputs:
        op, left, right = gates[wire]
        lv, rv = map(value_for, (left, right))

        if op == 'AND':
            val = min(lv, rv)
        elif op == 'OR':
            val = max(lv, rv)
        elif op == 'XOR':
            val = int(lv != rv)
        outputs[wire] = val

    return outputs[wire]


outputs = {}
gates = {}

with open(os.path.join('data', 'aoc24.txt')) as file:
    for line in map(str.rstrip, file):
        if not line:
            break
        wire, _, val = line.partition(': ')
        outputs[wire] = int(val)

    for line in map(str.rstrip, file):
        comb, _, out = line.partition(' -> ')
        left, op, right = comb.split()
        gates[out] = [op, left, right]

wires = sorted(wire for wire in gates if wire.startswith('z'))
values = [value_for(wire) for wire in wires]
acc = sum(val * pow(2, i) for i, val in enumerate(values))
print(acc)
