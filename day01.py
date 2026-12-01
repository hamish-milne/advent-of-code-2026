from math import prod
ids = [int(x) for x in open('./day01.txt').readlines()]

counts = {}
for x in ids:
    if not counts.get(x):
        counts[x] = 0
    counts[x] += 1

sorted = list(counts.items())
sorted.sort(key=lambda a: a[1])
sortedIDs = [x[0] for x in sorted]
print(prod(sortedIDs[-3:]), prod(sortedIDs[:3]))
