with open("Day02in.txt") as f:
    data = f.read().strip();

path = "roygbv";
position = 0;
dist = 0;

for ch in data:
    val = path.find(ch);
    delta = (val - position) % 6
    dist += delta + (delta == 0) * 6
    position = val

p2 = len(data) * 6 - 5

print(dist)
print(p2)
