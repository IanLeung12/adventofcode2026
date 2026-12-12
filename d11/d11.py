import operator

with open("input.txt") as f:

    # part 1
    acc = 2026
    ops = {
            '-': operator.sub,
            '+': operator.add,
            '--': operator.add,
            '-+': operator.sub,
            '<': operator.lt,
            '>': operator.gt
        }
    for line in f:
        tokens = line.strip().split(" ")
        _, _, e1, op, e2, *rest = tokens
        res = 0
        if (e1 == "acc"):
            res = ops[op](acc, int(e2))
        else:
            res = ops[op](int(e1), acc)
        if (rest):
            _, _, op, e3 = rest
            if (not ops[op](acc, int(e3))):
                continue
        acc = res
    print(acc)

        # part 2
    f.seek(0)
    S = [(2026, 2026)]            # sorted, disjoint, inclusive (lo, hi) ranges
    for line in reversed(f.readlines()):
        _, _, e1, op, e2, *rest = line.split()
        if e1 == "acc":
            d = -int(e2) if op == '+' else int(e2)
            und = [(lo + d, hi + d) for lo, hi in S]
        elif op == '+':
            k = int(e1)
            und = [(lo - k, hi - k) for lo, hi in S]
        else:
            k = int(e1)
            und = [(k - hi, k - lo) for lo, hi in reversed(S)]

        if not rest:
            S = und
            continue

        c = int(rest[3])
        if rest[2] == '<':
            parts = [(lo, min(hi, c - 1)) for lo, hi in und if lo < c]    # line fired
            parts += [(max(lo, c), hi) for lo, hi in S if hi >= c]        # line skipped
        else:
            parts = [(max(lo, c + 1), hi) for lo, hi in und if hi > c]
            parts += [(lo, min(hi, c)) for lo, hi in S if lo <= c]

        parts.sort()
        S = []
        for lo, hi in parts:
            if S and lo <= S[-1][1] + 1:
                S[-1] = (S[-1][0], max(S[-1][1], hi))   # merge overlapping/adjacent
            else:
                S.append((lo, hi))

    print(sum(hi - lo + 1 for lo, hi in S))
