from math import ceil
lines = [x.strip() for x in open('./day04.txt').readlines()]
# lines = [
# 'rgbrgbrgbr',
# '?rv',
# 'o??v???y',
# '??bg?v??',
# '??b?????',
# '???',
# ]

def matches(mask: str, inst: str):
    for i in range(len(mask)):
        if mask[i] != '?' and mask[i] != inst[i % len(inst)]:
            return False
    return True

def inst_for_size(mask: str, size: int):
    out = [None] * size
    for i in range(len(mask)):
        if mask[i] == '?':
            continue
        idx = i % size
        if out[idx] != mask[i] and out[idx] is not None:
            return False
        out[idx] = mask[i]
    return ''.join(ch or 'r' for ch in out)

def calc_inst(mask: str):
    for l in range(len(mask)):
        c = inst_for_size(mask, l + 1)
        if c == False:
            continue
        return c

total = 0
for line in lines:
    c = calc_inst(line)
    # print(line + ' -> ' + c)
    total += len(c)
print(total)

part2 = calc_inst(''.join(lines))
print(len(part2))
