#!/usr/bin/env python3
import sys, collections
adj = collections.defaultdict(set)
for line in sys.stdin:
    f, t = line.split("-")
    for x in t.split(","):
        adj[int(f)].add(int(x))
        adj[int(x)].add(int(f))
def bfs(s: int) -> dict[int, int]:
    dist = {s: 0}
    q = collections.deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist
print(min(sorted(adj), key=lambda s: sum(bfs(s).values()))) # part 1

dists = [bfs(c) for c in adj if len(adj[c]) == 2]
u, v = [d[2026] - d[1] for s in (1, -1) for d in dists if d[3] - d[1] == s * 5 + 9]
print(f"{(u + v) // 2 + 47},{(u - v) // 2 + 30}") # part 2
