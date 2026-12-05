with open("./input.txt") as f:
    arr = list(f)
    m = len(arr)
    n = len(arr[0])
    # part 1
    count = 0
    for i, row in enumerate(arr):
        for j, c in enumerate(row):
            if c == "#":
                for x in range(j+1, n):
                    if arr[i][x] == "#":
                        d = x - j
                        if i+d >= m:
                            break
                        if arr[i+d][j] == "#" and arr[i+d][x] == "#":
                            count += 1
    print(count)

    # part 2
    # adds rotated onto already counted aligned
    for i, row in enumerate(arr):
        for j, c in enumerate(row):
            if c == "#":
                for y in range(i+1, m-1):
                    for x in range(j):
                        if arr[y][x] == "#":
                            dx = j-x
                            dy = y-i
                            if j+dy >= n or x+dy >= n or i+dx >= m or y+dx >= m:
                                continue
                            if arr[i+dx][j+dy] == "#" and arr[y+dx][x+dy] == "#":
                                count += 1
    print(count)


# future optimization:
# - hash every # coordinate (x, y) instead of iterating over entire arr each time
# - iterate every pair and check set for other corners
