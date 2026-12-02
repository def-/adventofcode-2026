#!/usr/bin/env python3
import sys, collections, math
c = collections.Counter()
for line in sys.stdin:
    c[int(line.strip())] += 1
print(math.prod([x for x, y in c.most_common(3)])) # part 1
print(math.prod([x for x, y in c.most_common()[-3:]])) # part 2
