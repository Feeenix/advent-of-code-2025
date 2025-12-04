with open("day 2/input") as f:
    text = f.read().strip()
    



def split_range(a:str,b:str):
    # turns 8-150 into 8-9, 10-99, 100-150
    out = []
    while len(a) < len(b):
        out.append((a, len(a)*"9"))
        a = "1"+"0"*len(a)
    out.append((a, b))
    return out


invalids = []

def is_in_range(a, low,high):
    aa = (a)
    return aa >= (low) and aa <= (high)


def find_invalids(a="1200",b="8000"): # where len(a) == len(b)
    if len(a) % 2 == 1: # if its odd then there are none
        return []
    inta = int(a)
    intb = int(b)
    a_half1 = a[:len(a)//2]
    a_half2 = a[len(a)//2:]
    
    b_half1 = b[:len(b)//2]
    b_half2 = b[len(b)//2:]
    result = []
    for k in range(int(a_half1), int(b_half1)+1):
        if is_in_range(k*10**(len(a)//2)+k, inta, intb):
            result.append(k*10**(len(a)//2)+k)
    return result    
    
    
    
# find_invalids()
    

    



# print(split_range("8","1500"))

sum_ = 0
for rang in text.split(","):
    low,high = rang.split("-")
    for a,b in split_range(low,high):
        result = find_invalids(a,b)
        sum_ += sum( result)
print(sum_)


         
# print(list(find_invalids(a,b) for a,b in split_range("1","15000")))







