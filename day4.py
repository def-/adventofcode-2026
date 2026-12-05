#!/usr/bin/env python3
import sys
s: int = 0
l: str = ""
def num(line: str) -> int:
    p: dict[str] = {i: ["?"]*i for i in range(1, len(line)+1)}
    for i, c in enumerate(line):
        if c != "?":
            for j in list(p.keys()):
                if p[j][i % j] != "?" and p[j][i % j] != c:
                    del p[j]
                else:
                    p[j][i % j] = c
    return min(p.keys())
for line in sys.stdin:
    line = line.strip()
    l += line
    s += num(line)
print(s) # part 1
print(num(l)) # part 2
