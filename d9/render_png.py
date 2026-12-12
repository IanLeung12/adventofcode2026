import sys
from PIL import Image, ImageDraw

S = 8  # pixels per cell

# which edges each pipe connects to: (up, down, left, right)
dirs = {
    '|': (1, 1, 0, 0),
    '-': (0, 0, 1, 1),
    'L': (1, 0, 0, 1),
    'J': (1, 0, 1, 0),
    '7': (0, 1, 1, 0),
    'F': (0, 1, 0, 1),
}

path = sys.argv[1] if len(sys.argv) > 1 else "output.txt"
with open(path) as f:
    lines = f.read().split()

m, n = len(lines), len(lines[0])
img = Image.new("RGB", (n * S, m * S), "white")
d = ImageDraw.Draw(img)

for i, row in enumerate(lines):
    for j, c in enumerate(row):
        x, y = j * S, i * S
        cx, cy = x + S // 2, y + S // 2
        if c == '#':
            d.rectangle([x, y, x + S - 1, y + S - 1], fill="gray")
        elif c == '.':
            d.point((cx, cy), fill="red")
        elif c in dirs:
            u, dn, l, r = dirs[c]
            a, b = cx - 1, cx  # 2px band, same pixels for every arm
            p, q = cy - 1, cy
            if u: d.rectangle([a, y, b, q], fill="black")
            if dn: d.rectangle([a, p, b, y + S - 1], fill="black")
            if l: d.rectangle([x, p, b, q], fill="black")
            if r: d.rectangle([a, p, x + S - 1, q], fill="black")

out = path.rsplit(".", 1)[0] + ".png"
img.save(out)
print("saved", out)
