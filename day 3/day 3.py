with open("day 3/input") as f:
    text = f.read().strip()
summ = 0
for A in text.split("\n"):
    n = len(A)
    maximum = 0
    index = 0
    for char_i in range(0, n-1):
        if int(A[char_i]) > maximum:
            maximum = int(A[char_i])
            index = char_i
            
    second_maximum = 0
    second_index = 0
    for char_i in range(index+1, n):
        if int(A[char_i]) > second_maximum:
            second_maximum = int(A[char_i])
            second_index = char_i
    
    summ += (maximum*10+second_maximum)
    
print(summ)