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
            trees.append([x,y])
        line = f.readline()
        y += 1
count = 0
count2 = 0;
for x1 in range(len(trees)):
    t1 = trees[x1]
    for x2 in range(x1+1,len(trees)):
        t2 = trees[x2]
        if t2[1] > t1[1]: break;
        delta = t2[0] - t1[0];
        t3 = [t1[0],t1[1]+delta]
        t4 = [t2[0],t1[1]+delta]
        if t3 in trees and t4 in trees: count += 1
for x1 in range(len(trees)):
    t1 = trees[x1]
    for x2 in range(x1+1,len(trees)):
        t2 = trees[x2]
        if t2[0] <= t1[0]: continue;
        dx = t2[0] - t1[0];
        dy = t2[1] - t1[1];
        t3 = [t1[0] - dy, t1[1] + dx]
        if t3 in trees:
            t4 = [t2[0]-dy,t2[1]+dx]
            if t4 in trees:
                count2 += 1
end = time.time()
print(count)
print(count2)
print("Time: ", end - start)
