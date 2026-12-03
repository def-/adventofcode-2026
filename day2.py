#!/usr/bin/env python3
import sys, collections
w: str = "roygbv"
def dist(line: str) -> int:
    p: int = 0
    for c in line.strip():
        p += 1
        while c != w[p % len(w)]:
            p += 1
    return p
for line in sys.stdin:
    line = line.strip()
    print(dist(line)) # part 1
    d = collections.Counter(line)
    print(dist("".join([x * d[x] for x in w[0] + w[:0:-1]]))) # part 2
