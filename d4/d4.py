with open("./input.txt", encoding="utf-16") as f:
    arr = list(f)

    # part 1
    total = 0
    for bc in arr:
        bc = bc.strip()
        n = len(bc)
        for k in range(1, n + 1):
            ok = True
            for r in range(k): # iterate over positions modulo k, check equality
                seen = {c for c in bc[r::k] if c != "?"}
                if len(seen) > 1:
                    ok = False
                    break
            if ok:
                total += k
                break
    print(total)

    # part 2
    flat = "".join(line.strip() for line in arr)
    n = len(flat)
    total = 0
    # same thing with all lines joined
    for k in range(1, n + 1):
        ok = True
        for r in range(k):
            seen = {c for c in flat[r::k] if c != "?"}
            if len(seen) > 1:
                ok = False
                break
        if ok:
            total += k
            break
    print(total)
