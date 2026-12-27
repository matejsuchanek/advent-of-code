import os
import re
from math import inf, isinf, prod


def div_plus_mod(num, div):
    if div == 0:
        return inf
    else:
        return num // div + (num % div > 0)


regex = re.compile(r'Each ([a-z]+) robot costs ([^.]+)')
bots_order = ['ore', 'clay', 'obsidian', 'geode']

results_by_max = {24: {}, 32: {}}

with open(os.path.join('data', 'aoc19.txt')) as file:
    for line in file:
        for max_epoch in results_by_max.keys():
            bp_text, bot_text = line.rstrip().split(': ', 1)
            bp_id = int(bp_text.split()[-1])
            if max_epoch == 32 and bp_id > 3:
                continue

            bots = dict.fromkeys(bots_order, 0)
            resources = dict.fromkeys(bots_order, 0)
            bot_resource = {}
            top_per_minute = dict.fromkeys(bots_order, 0)
            for match in regex.finditer(bot_text):
                bot = match[1]
                bot_resource[bot] = {}
                for amount, what in map(str.split, match[2].split(' and ')):
                    bot_resource[bot][what] = int(amount)
                    top_per_minute[what] += int(amount)

            bots['ore'] = 1
            top_per_minute['geode'] = inf

            stack = [
                (0, resources, bots)
            ]
            best = -1
            while stack:
                epoch, resources, bots = stack.pop()
                if epoch == max_epoch:
                    best = max(best, resources['geode'])
                    continue

                can_get = resources['geode']
                can_get += sum(bots['geode'] + i for i in range(max_epoch - epoch))
                if can_get < best:
                    continue

                for bot in bots_order:
                    if top_per_minute[bot] <= bots[bot]:
                        continue

                    advance = max(
                        div_plus_mod(
                            max(0, amount - resources[what]),
                            bots[what]
                        )
                        for what, amount in bot_resource[bot].items()
                    )
                    if isinf(advance):
                        continue

                    new_epoch = epoch + advance + 1
                    if new_epoch > max_epoch:
                        advance = max_epoch - epoch
                        new_resources = {
                            res: resources[res] + bots[res] * advance
                            for res in bots
                        }
                        stack.append((max_epoch, new_resources, bots))
                    else:
                        new_bots = dict(bots)
                        new_resources = {
                            res: resources[res] + new_bots[res] * (advance + 1) - bot_resource[bot].get(res, 0)
                            for res in bots
                        }
                        new_bots[bot] += 1
                        stack.append((new_epoch, new_resources, new_bots))

            assert best > -1
            print(bp_id, best)
            results_by_max[max_epoch][bp_id] = best

print(sum(bp * g for bp, g in results_by_max[24].items()))
print(prod(results_by_max[32].values()))
