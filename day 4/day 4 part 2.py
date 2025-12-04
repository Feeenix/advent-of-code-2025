

with open("day 4/input") as f:
    text = f.read().strip()
# lines = text.split("\n")
lines = [list(line) for line in text.split("\n")]

height = len(lines)
width = len(lines[0])


def getchar(y,x):
    if y < 0: return 0    
    if y >= height: return 0    
    if x < 0: return 0    
    if x >= width: return 0
    return 1 if lines[y][x] == "@" else 0



count = 0
while True:
    removes = 0
    for y,line in enumerate(lines):
        for x,char in enumerate(line):
            # getchar(y-1, x-1)to (y+1, x+1)
            if getchar(y,x) == 0:
                continue
            that = [getchar(j+y,x+i)  for i in range(-1,2) for j in range(-1,2) if not (i== 0 and j==0)]
            if sum(that) < 4:
                count+=1
                removes += 1
                lines[y][x] = "x"
    print(removes)
    if removes == 0:
        break

print(count)



