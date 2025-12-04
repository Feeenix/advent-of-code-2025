with open("day 3/input") as f:
    text = f.read().strip()
summ = 0
for A in text.split("\n"):
    n = len(A)
    current_sum = 0
    digits = 12
    index = -1
    for k in range(digits):
        maximum = 0
        for char_i in range(index+1, n-digits+1+k):
            if int(A[char_i]) > maximum:
                maximum = int(A[char_i])
                index = char_i
        current_sum += maximum*10**(digits-k-1)
    print(current_sum)
    summ += current_sum
    # second_maximum = 0
    # second_index = 0
    # for char_i in range(index+1, n):
    #     if int(A[char_i]) > second_maximum:
    #         second_maximum = int(A[char_i])
    #         second_index = char_i
    
    # summ += (maximum*10+second_maximum)
    
print(summ)