prog = open('./day02.txt').read().strip()
wp = 'roygbv'
d = 0
col = 0
for c in prog:
    nextCol = wp.find(c)
    step = nextCol - col
    if step <= 0:
        step += len(wp)
    d += step
    col = nextCol
print(d)

counts = dict((wp.find(x), 0) for x in wp)
for c in prog:
    counts[wp.find(c)] += 1
d2 = counts[0] * len(wp)
prevCol = 0
col = len(wp) - 1
while col > 0:
    if counts[col] <= 0:
        col -= 1
        continue
    step = col - prevCol
    if step <= 0:
        step += len(wp)
    d2 += step
    d2 += (counts[col] - 1) * len(wp)
    prevCol = col
    col -= 1
print(d2)
