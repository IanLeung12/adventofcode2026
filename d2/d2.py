from collections import Counter
s = open("./input.txt").read()

# part 1
pos = {c: i for i, c in enumerate("roygbv")}
cur = 'r'
total = 0
for c in s:
    total += (pos[c] - pos[cur]) % 6 if c != cur else 6
    cur = c
print(total)

# part 2
ct = Counter(s)
penalty = max(map("rvbgyo".index, set(s))) # greedy, penalty = idx(last elem in order)
total = len(s) * 6 - penalty
print(total)