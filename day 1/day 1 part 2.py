with open("day 1/input") as f:
    text = f.read().strip()

pos = 50
count = 0
for line in text.split("\n"):
    sign = 1 if line[0] == "R" else -1
    rest = int(line[1:])
    print()
    print(line, pos)
    count += rest // 100
    # if rest // 100 >0:
        # print("added",rest // 100, "to count")
    rest %= 100


    value = rest*sign
    prevpos = pos
    pos += value
    
    
    while prevpos > 0 and pos <0:
        # print("crossed from right to left")
        pos += 100
        count += 1
    while prevpos < 100 and pos > 100:
        # print("crossed from left to right")
        pos -= 100
        count += 1
    if pos % 100 == 0:
        # print("landed at 0")
        count += 1
    pos %= 100
    print(pos)
        
        
    print()    
print(count)
    