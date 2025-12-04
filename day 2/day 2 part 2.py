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
    result = set()
    
    
    for i in range(2,len(a)+1):
        if len(a) % i != 0: # if its odd then there are none
            continue
        inta = int(a)
        intb = int(b)
        a_half1 = a[:len(a)//i]
        b_half1 = b[:len(b)//i]
        
        for k in range(int(a_half1), int(b_half1)+1):
            if is_in_range(int(str(k)*i), inta, intb):
                # print(int(str(k)*i))
                result.add(int(str(k)*i))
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