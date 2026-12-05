#!/usr/bin/env python3
import sys
fns = []
for line in sys.stdin:
    for w in line.strip().split(" "):
        w = w.strip("[]")
        if w == "oct":
            fns.append(lambda x: int(oct(x)[2:]))
        elif w == "bksp":
            fns.append(lambda x: x // 10)
        elif w[0] == "*":
            fns.append(lambda x, w=w: x * int(w[1]))
        elif w[0] == "/":
            fns.append(lambda x, w=w: x // int(w[1]))
        elif w[1:3] == "->":
            fns.append(lambda x, w=w: int(str(x).replace(w[0], w[3])))
        elif len(w) == 1:
            fns.append(lambda x, w=w: x * 10 + int(w[0]))
        else:
            raise ValueError(w)
print(sum({fn3(fn2(fn1(0))) for fn1 in fns for fn2 in fns for fn3 in fns})) # part 1
s: set() = set()
v: list[int] = [0]
while v:
    x = v.pop()
    for fn in fns:
        n = fn(x)
        if n not in s and n < 10_000:
            s.add(n)
            values.append(n)
print(sum(s)) # part 2
