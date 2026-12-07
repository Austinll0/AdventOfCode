import time
start = time.time()
def BFS(dic,start,goal):
    check = [[0,start]]
    seen = set()
    seen.add(start)
    while check[0][0] < goal:
        current = check.pop(0)
        depth = current[0]
        cons = dic[current[1]]
        for c in cons:
            if c in seen: continue
            seen.add(c)
            check.append([depth+1,c])
    final = set([x[1] for x in check])
    return final
def BFSFind(dic,start,goal):
    check = [[0,start]]
    seen = set()
    seen.add(start)
    while check[0][1] != goal:
        current = check.pop(0)
        depth = current[0]
        cons = dic[current[1]]
        for c in cons:
            if c in seen: continue
            seen.add(c)
            check.append([depth+1,c])
    depth = check.pop(0)[0]
    return depth
def findManhattan(d1,d2,L):
    if d1 == 0: return [0,0]
    if d2 == 0: return [L,0]
    i = (L + d2 - d1) / 2;
    x = L - i;
    y = d2 - i;
    return [int(x),int(y)]

def doStuff(c1,c2,goal,dic,L):
    d1 = BFSFind(dic,c1,goal)
    d2 = BFSFind(dic,c2,goal)
    return findManhattan(d1,d2,L)

def slope(a,b):
    dx = a[0] - b[0]
    dy = a[1] - b[1]
    return dx,dy
def rotate(points):
    new = [];
    for p in points:
        x = p[0]; y = p[1]
        new.append([-y,x])
    return new
def intercept(a,b):
    s = slope(a,b)
    s = s[1]/s[0]
    return b[1]-s*b[0]
def flip(points):
    new = []
    for p in points:
        new.append([p[0],-p[1]])
    return new
def translate(a,b):
    s = slope(a[0],b[0])
    new = []
    for p in a:
        x = p[0] - s[0]
        y = p[1] - s[1]
        new.append([x,y])
    return new
with open("Day06in.txt") as f:
    lines = f.read().strip().split()
lights = {}
for l in lines:
    l2 = l.split("-")
    l3 = l2[1].split(",")
    l4 = int(l2[0])
    l5 = [int(x) for x in l3]
    if l4 in lights:
        lights[l4].extend(l5)
    else: lights[l4] = l5
    for n in l5:
        if n in lights: lights[n].append(l4)
        else: lights[n] = [l4]

mid = int(len(lights)**0.5/2)
edges = []
for k in lights.keys():
    if len(lights[k]) == 2:
        edges.append(k)
part1 = BFS(lights,edges[0],mid*2) & BFS(lights,edges[1],mid*2)

starts = [edges[0]]
if BFSFind(lights,edges[0],edges[1]): starts.append(edges[1])
else: starts.append(edges[2])

targets = [(47,30),(29,59),(56,35)]
toFind = [1,2,3,2026]
points = [doStuff(starts[0],starts[1],x,lights,mid*2) for x in toFind]
while slope(points[0],points[1]) != slope(targets[0],targets[1]):
    points = rotate(points)

points = translate(points,targets)
end = time.time()
print(part1.pop())
print(points[3])
print("time:",end-start,"s")
