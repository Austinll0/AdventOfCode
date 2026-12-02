with open("Day02in.txt") as f:
    data = f.read().strip();

path = "roygbv";
position = 0;
dist = 0;
arr = [0] * 6
for i in range(len(data)):
    ch = data[i];
    val = path.find(ch);
    print(ch, val)
    if position < val:
        dist += val - position;
        position = val;
    elif position == val:
        dist += 6
    elif position > val:
        dist += (6-position) + val
        position = val
    arr[val] += 1
p2 = 0
for i in arr:
    p2 += i * 6
p2 -= 5
print(dist)
print(p2)
