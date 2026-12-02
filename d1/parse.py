from collections import Counter
with open("./input.txt", "r", encoding="utf-16") as f:
    arr = []
    for line in f:
        arr.append(int(line))
    count = Counter(arr)
    kv = [(v,k) for k,v in count.items()]
    kv.sort()
    print(kv[0], kv[1], kv[2], kv[3])
    print(kv[0][1] * kv[1][1] * kv[2][1])