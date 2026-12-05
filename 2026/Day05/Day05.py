def octal(num):
    return int(oct(num)[2:])
def append(A,num):
    return num*10 + A
def mult(A,num):
    return A*num
def div(A,num):
    return int(num/A)
def replace(A,B,num):
    return int(str(num).replace(A,B))
def back(num):
    return int(num/10)
def chooseFunc(line):
    if line == "oct":
        return lambda x: octal(x)
    if line == "bksp":
        return lambda x: back(x)
    if line[0] == "*":
        return lambda x: mult(int(line[1]),x)
    if line[0] == "/":
        return lambda x: div(int(line[1]),x)
    if len(line) == 1:
        return lambda x: append(int(line),x)
    return lambda x: replace(line[0],line[3],x)

def recurse(buttons,val,nums):
    new = set()
    for b in buttons:
        temp = b(val)
        if temp > 9999: continue
        new.add(b(val))
    taketwo = new - nums
    print(taketwo)
    nums.update(new)
    for i in taketwo:
        recurse(buttons,i,nums)

def getEmAll(buttons):
    numbers = {0}
    new = {0}
    while(new):
        i = new.pop()
        for b in buttons:
            j = b(i)
            if j > 9999: continue
            if j in numbers: continue;
            numbers.add(j)
            new.add(j)
    return numbers

with open("Day05in.txt") as f:
    buttons = [chooseFunc(x.strip("[]")) for x in f.read().strip().split()]

l = len(buttons)
nums = set()
for i in range(l):
    val1 = buttons[i](0)
    nums.add(val1)
    for j in range(l):
        val2 = buttons[j](val1)
        nums.add(val2)
        for k in range(l):
            val3 = buttons[k](val2)
            nums.add(val3)
out = sum([x for x in nums]) 
p2 = getEmAll(buttons)
out2 = sum([x for x in p2])
print(out)
print(out2)
