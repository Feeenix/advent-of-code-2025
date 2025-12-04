with open("day 1/input") as f:
    text = f.read().strip()

pos = 50
count = 0
for line in text.split("\n"):
    sign = 1 if line[0] == "R" else -1
    rest = int(line[1:])
    value = rest*sign
    pos += value
    pos %= 100
    count += pos == 0
print(count)
    