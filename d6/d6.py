from collections import deque
import math
import re

s = open("./input.txt").read()
nums = re.split(r'[-,\n ]', s)
nums = {int(x) for x in nums if x.isnumeric()}
n = len(nums)
sn = int(math.sqrt(n))
print(n) # 1681 total nums -> square length is 41 -> center is idx (20,20)

# build adj matrix
lines = s.split()
adj = [[] for _ in range(max(nums) + 1)]
for l in lines:
    pts = re.split(r'[-, ]', l)
    pts = [int(x) for x in pts]
    for i in range(1, len(pts)):
        adj[pts[i]].append(pts[0])
        adj[pts[0]].append(pts[i])

# part 1
# bfs for point with distance 20 from edge
dist = [-1] * len(adj)
queue = deque()
    
for num in nums:
    if len(adj[num]) < 4:
        dist[num] = 0
        queue.append(num)

while queue:
    cur = queue.popleft()
    for o in adj[cur]:
        if dist[o] == -1:
            dist[o] = dist[cur] + 1
            if dist[o] == 20:
                print(o)
                queue.clear()
                break
            queue.append(o)

# part 2
# desmos ts
print(dist[1], dist[2], dist[3], dist[2026])
edges = set()
for num in nums:
    if len(adj[num]) == 2:
        edges.add(num)
print(edges)
for i in edges:
    queue = deque()
    queue.append(i)
    dist = [-1] * len(adj)
    while queue:
        cur = queue.popleft()
        for o in adj[cur]:
            if dist[o] == -1:
                dist[o] = dist[cur] + 1
                if o == 2026: 
                    print(f"{i}->{o} = {dist[o]}")
                queue.append(o)
queue = deque()
queue.append(2026)
dist = [-1] * len(adj)
while queue:
    cur = queue.popleft()
    for o in adj[cur]:
        if dist[o] == -1:
            dist[o] = dist[cur] + 1
            if o in {1,2,3}: 
                print(f"{2026}->{o} = {dist[o]}")
            queue.append(o)

# solved in desmos using these values, see image & tex

