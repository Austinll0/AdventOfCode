import math
def sumNum(x):
    return int((x/2)*(x+1))
def getSet(pos):
    a = 1
    b = 1
    c = pos * 2
    sq = (b**2-4*a*c)**0.5
    x = (-b + abs(sq)) / (2*a)
    x = math.ceil(x)
    return x  
def lookBack(pos,L):
    numSet = getSet(pos)
    top = sumNum(numSet)
    offset = top - pos
    lookback = numSet + offset
    if lookback > L:
        lookback = lookBack(lookback-L,L)
    return lookback
def getStr(start,length,seed):
    s = ""
    L = len(seed)
    for i in range(length):
        pos = start + i - L
        pos = lookBack(pos,L)
        ch = seed[pos-1]
        s += ch
    return s
with open("Day08in.txt") as f:
    data = f.read().strip().split()

seed = data[1]
start = int(data[4])
length = int(data[-1])
harder = 100000000000000

print(getStr(start,length,seed))
print(getStr(start+harder,length,seed))
