#!/usr/bin/env python3
import sys
t: set[(int, int)] = set()
mx, my = 0, 0
for y, line in enumerate(sys.stdin):
    for x, c in enumerate(line.strip()):
        if c == "#":
            t.add((x, y))
            mx, my = max(mx, x+1), max(my, y+1)
print(sum((cx, cy) in t and (x, cy) in t and (cx, y) in t for x, y in t for cx, cy in zip(range(x+1, mx), range(y+1, my)))) # part 1
print(sum(((x+skew, y) in t and (x, cy-skew) in t and (cx-skew, cy) in t and (cx, y+skew) in t) for x in range(mx) for y in range(my) for cx, cy in zip(range(x+1, mx), range(y+1, my)) for skew in range(cx-x))) # part 2
