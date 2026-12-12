with open("input.txt") as f:
    arr = list(f)
    seed = arr[0].split()[-1]
    start =  int(arr[1].split()[-1]) + 100000000000000
    n = int(arr[2].split()[-1])

    s = seed
    i = 1
    s = s + s[0]
    while len(s) < start + n:
        s = s + s[i*2:i-1:-1]
        i += 1
    print(s[start-1:-1+start+n])