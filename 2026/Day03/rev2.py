import time
start = time.time()
trees = []
with open("Day03in.txt") as f:
    line = f.readline();
    y = 0;
    while(line):
        for x in range(len(line)):
           ch = line[x]; 
           if ch == "#":
            trees.append((x,y))
        line = f.readline()
        y += 1
trees = set(trees)
count = 0
count2 = 0;
while trees:
    t1 = trees.pop()
    for t2 in trees:
        dx = t2[0] - t1[0];
        dy = t2[1] - t1[1];
        t3 = (t1[0] - dy, t1[1] + dx)
        t4 = (t2[0] - dy, t2[1] + dx)
        if t3 in trees and t4 in trees:
            if dx*dy == 0: count += 1
            count2 += 1
end = time.time()
print(count)
print(count2)
print("Time: ", end-start)
