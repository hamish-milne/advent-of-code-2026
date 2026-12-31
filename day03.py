from itertools import combinations
lines = [x.strip() for x in open('./day03.txt').readlines()]
# lines = [
# "#######",
# "#######",
# "#######",
# "#######",
# "#######",
# "#######",
# "#######",
# ]
width = len(lines[0])

coords = [
    (x,y) for y in range(len(lines)) for x in range(width) if lines[y][x] == '#'
]
coordsSet = set(coords)
coords.sort(key=lambda c: c[0]*1000 + c[1]);

squaresAll = 0
squaresAligned = 0
for c1, c2 in combinations(coords, 2):
    b1 = c1
    b2 = c2
    if c2[0] < c1[0] or (c2[0] == c1[0] and c2[1] < c1[1]):
        b1 = c2
        b2 = c1
    dx = c2[0] - c1[0]
    dy = -(c2[1] - c1[1])
    if dy < 0:
        continue
    m1 = (c1[0]+dy, c1[1]+dx)
    m2 = (c2[0]+dy, c2[1]+dx)
    if m1 in coordsSet and m2 in coordsSet:
        squaresAll += 1
        if dy*dx == 0:
            squaresAligned += 1
print(squaresAligned, squaresAll)
