from collections import deque, defaultdict
import logging


s = open("input.txt").read()

lines = s.split("\n")

mp = {}
bmp = defaultdict(list)
pmp = {}
def parse(line):
    tokens = line.split()
    if tokens[0] in pmp:
        return pmp[tokens[0]]
    if tokens[-2] == "from":
        delta = tokens[-3].split(",")
        other = parse(mp[tokens[-1]])  
        pmp[tokens[0]] = (other[0] + int(delta[0]), other[1] + int(delta[1]))
        return pmp[tokens[0]]
    elif tokens[-2] == "at":
        pos = tokens[-1].split(",")
        pmp[tokens[0]] = (int(pos[0]), int(pos[1]))
        return pmp[tokens[0]]
    else:
        p1 = parse(mp[tokens[-3]])
        p2 = parse(mp[tokens[-1]])
        x = (p1[0] + p2[0])//2
        y = (p1[1] + p2[1])//2
        pmp[tokens[0]] = (x,y)
        return (x,y)

shovel = ""
for line in lines:
    token = line.split()[0]
    mp[token] = line
    print(line)
    tokens = line.split()
    bmp[tokens[0]].append(line)
    if tokens[-2] in "fromat":
        bmp[tokens[-1]].append(line)
    else:
        bmp[tokens[-1]].append(line)
        bmp[tokens[-3]].append(line)

# part 1
print(f"SHOVEL: {parse(mp["SHOVEL"])}")

# part 2
print(f"X: {parse(mp["X"])}")


