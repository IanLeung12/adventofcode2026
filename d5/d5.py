s = open("./input.txt").read()
btns = s.strip("\n").replace("[", "").replace("]", "").split(" ")
print(btns)

# part 1, brute force
cur = ["0"]
nxt = set()
total = set()
total.add("0")
for i in range(3):
    nxt = set()
    for n in cur:
        if n == "":
            continue
        for b in btns:
            match b:
                case "oct":
                    nxt.add(f"{int(n):o}")
                case "bksp":
                    nxt.add(n[:-1])
                case x if x.isnumeric():
                    nxt.add(str(int(n + x)))
                case x if x[0] == "*":
                    nxt.add(str(int(n) * int(x[1:])))
                case x if x[0] == "/":
                    nxt.add(str(int(n) // int(x[1:])))
                case x if x[1] == "-":
                    a, c = x.split("->")
                    nxt.add(n.replace(a, c))
    cur = nxt
    total.update(nxt)
count = sum(int(x) for x in total if x.isnumeric())
print(count)

# part 2, maintain seen
seen = {"0", ""}
stack = ["0"]
while len(stack) > 0:
    n = stack.pop()
    for b in btns:
        res = ""
        match b:
            case "oct":
                res = f"{int(n):o}"
            case "bksp":
                res = n[:-1]
            case x if x.isnumeric():
                res = str(int(n + x))
            case x if x[0] == "*":
                res = str(int(n) * int(x[1:]))
            case x if x[0] == "/":
                res = str(int(n) // int(x[1:]))
            case x if x[1] == "-":
                a, c = x.split("->")
                res = n.replace(a, c)
        if len(res) > 4:
            continue
        if res not in seen:
            seen.add(res)
            stack.append(res)

count = sum(int(x) for x in seen if x.isnumeric())
print(count)