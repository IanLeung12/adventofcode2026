import sys

sys.setrecursionlimit(100000)

with open("input.txt") as f:
    lines = f.read().split()
    lines = [list(line) for line in lines]
    m = len(lines)
    n = len(lines[0])
    remaining = 0
    above = {'F', '7','|'}
    below = {'L', 'J','|'}
    left = {'F', 'L','-'}
    right = {'J', '7','-'}
#     | takes 2 microseconds to print.
# - takes 3 microseconds to print.
# F takes 5 microseconds to print.
# 7 takes 7 microseconds to print.
# L takes 11 microseconds to print.
# J takes 13 microseconds to print. 
    times = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '#': 0,
        '.': 0,
    }
    for r in lines:
        for c in r:
            if c == '.':
                remaining += 1
    last = -1
    while last != remaining:
        last = remaining
        for i in range(m):
            for j in range(n):
                if lines[i][j] != '.': 
                    continue
                a = lines[i-1][j] if i > 0 else None
                b = lines[i+1][j] if i < m-1 else None
                l = lines[i][j-1] if j > 0 else None
                r = lines[i][j+1] if j < n-1 else None
                ab = a and a in above
                be = b and b in below
                le = l and l in left
                ri = r and r in right
                if (ab):
                    if be: 
                        lines[i][j] = "|" 
                        remaining -= 1
                        continue
                    elif le: 
                        lines[i][j] = "J"
                        remaining -= 1
                        continue
                    elif ri: 
                        lines[i][j] = "L"
                        remaining -= 1
                        continue
                if (be):
                    if le: 
                        lines[i][j] = "7"
                        remaining -= 1
                        continue
                    elif ri: 
                        lines[i][j] = "F"
                        remaining -= 1
                        continue
                if (le and ri):
                    lines[i][j] = '-'
                    remaining -= 1
                    continue
                ab = not a or a in "#LJ-"
                be = not b or b in "#F7-"
                le = not l or l in "#J7|"
                ri = not r or r in "#LF|"
                if (ab):
                    if be: 
                        lines[i][j] = "-" 
                        remaining -= 1
                        continue
                    elif le: 
                        lines[i][j] = "F"
                        remaining -= 1
                        continue
                    elif ri: 
                        lines[i][j] = "7"
                        remaining -= 1
                        continue
                if (be):
                    if le: 
                        lines[i][j] = "L"
                        remaining -= 1
                        continue
                    elif ri: 
                        lines[i][j] = "J"
                        remaining -= 1
                        continue
                if (le and ri):
                    lines[i][j] = '|'
                    remaining -= 1

    def score():
        time = 0
        for i in range(m):
            for j in range(n):
                c = lines[i][j]
                time += times[c] * (1 + i + j * 1000)
        print(time)
    score()

    # part 2
    seen = set()
    def dfs(i,j):
        a = lines[i-1][j] if i > 0 else None
        b = lines[i+1][j] if i < m-1 else None
        l = lines[i][j-1] if j > 0 else None
        r = lines[i][j+1] if j < n-1 else None
        seen.add((i,j))
        if a and a in above and (i-1,j) not in seen:
            return dfs(i-1,j)
        elif b and b in below and (i+1,j) not in seen:
            return dfs(i+1,j)
        elif l and l in left and (i,j-1) not in seen:
            return dfs(i,j-1) 
        elif r and r in right and (i,j+1) not in seen:
            return dfs(i,j+1)
        return (i,j)

    exits = {
        '|': [(-1, 0), (1, 0)],
        '-': [(0, -1), (0, 1)],
        'L': [(-1, 0), (0, 1)],
        'J': [(-1, 0), (0, -1)],
        '7': [(1, 0), (0, -1)],
        'F': [(1, 0), (0, 1)],
    }

    def joints(i, j) ->  list[tuple[int, int]]:
        return [(i + di, j + dj) for di, dj in exits[lines[i][j]]
                if 0 <= i + di < m and 0 <= j + dj < n and lines[i + di][j + dj] == '.']

    blocked = set()
    islands = []
    while True:
        before = remaining
        before_blocked = len(blocked)
        last = -1
        while last != remaining:
            last = remaining
            for i in range(m):
                for j in range(n):
                    if lines[i][j] != '.': 
                        continue
                    a = lines[i-1][j] if i > 0 else None
                    b = lines[i+1][j] if i < m-1 else None
                    l = lines[i][j-1] if j > 0 else None
                    r = lines[i][j+1] if j < n-1 else None
                    ab = a and a in above
                    be = b and b in below
                    le = l and l in left
                    ri = r and r in right
                    if (ab):
                        if be: 
                            lines[i][j] = "|" 
                            remaining -= 1
                            continue
                        elif le: 
                            lines[i][j] = "J"
                            remaining -= 1
                            continue
                        elif ri: 
                            lines[i][j] = "L"
                            remaining -= 1
                            continue
                    if (be):
                        if le: 
                            lines[i][j] = "7"
                            remaining -= 1
                            continue
                        elif ri: 
                            lines[i][j] = "F"
                            remaining -= 1
                            continue
                    if (le and ri):
                        lines[i][j] = '-'
                        remaining -= 1
                        continue
                    ab = not a or a in "#LJ-" or ((i,j),"U") in blocked
                    be = not b or b in "#F7-" or ((i,j),"D") in blocked
                    le = not l or l in "#J7|" or ((i,j),"L") in blocked
                    ri = not r or r in "#LF|" or ((i,j),"R") in blocked
                    if (ab):
                        if be: 
                            lines[i][j] = "-" 
                            remaining -= 1
                            continue
                        elif le: 
                            lines[i][j] = "F"
                            remaining -= 1
                            continue
                        elif ri: 
                            lines[i][j] = "7"
                            remaining -= 1
                            continue
                    if (be):
                        if le: 
                            lines[i][j] = "L"
                            remaining -= 1
                            continue
                        elif ri: 
                            lines[i][j] = "J"
                            remaining -= 1
                            continue
                    if (le and ri):
                        lines[i][j] = '|'
                        remaining -= 1

        seen = set()
        islands = []
        for i in range(m):
            for j in range(n):
                if (i,j) in seen:
                    continue
                c = lines[i][j]
                if c in ".#":
                    continue
                a = lines[i-1][j] if i > 0 else None
                b = lines[i+1][j] if i < m-1 else None
                l = lines[i][j-1] if j > 0 else None
                r = lines[i][j+1] if j < n-1 else None
                ab = a and a in above or False
                be = b and b in below or False
                le = l and l in left or False
                ri = r and r in right or False
                if sum([ab, be, le, ri]) <= 1:
                    islands.append(((i,j), dfs(i, j)))
        
        for i in islands:
            s, e = i
            js = joints(*s) if s == e else joints(*s) + joints(*e)
            if len(js) != 2:
                continue
            a, b = js
            di, dj = b[0] - a[0], b[1] - a[1]
            if abs(di) + abs(dj) == 1:
                d = {(-1, 0): 'U', (1, 0): 'D', (0, -1): 'L', (0, 1): 'R'}[(di, dj)]
                opp = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}[d]
                blocked.add((a, d))
                blocked.add((b, opp))

        if remaining == before and len(blocked) == before_blocked:
            break
    score()
        

    with open("output.txt", 'w') as f2:
        f2.writelines("".join(line) + "\n" for line in lines)

            

