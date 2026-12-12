import sys

sys.stdout.reconfigure(encoding="utf-8")

glyphs = {
    '|': '│',
    '-': '─',
    'L': '└',
    'J': '┘',
    '7': '┐',
    'F': '┌',
    '#': '█',
    '.': ' ',
}

path = sys.argv[1] if len(sys.argv) > 1 else "output.txt"
with open(path) as f:
    lines = f.read().split()
    with open("output2.txt", 'w', encoding="utf-8") as f2:
        f2.writelines("".join(glyphs.get(c, c) for c in line) + "\n" for line in lines)

