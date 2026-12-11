# Considerable recoding to do I guess
# instead of positions in the dic being (x,y), have it be y*l+x
# don't put walls in the dic
# instead of saving what they are in the dictionary, instead have every position be an array of translations, so if position (0,0) has no north,  it's array will be (0,0), (1,0), (0,-1), (-1,0)


import time
import heapq
from collections import deque
def hashPos(x,y,L):
    return y*L+x
def unhashPos(h,L):
    x = h % L
    y = int(h/L)
    return (x,y)
def getPos(arr):
    out = {}
    H = len(arr)
    W = len(arr[0])
    out["H"] = H
    out["W"] = W
    for i in range(len(arr)):
        for j in range(len(arr[i])):
            if arr[i][j] == "#": continue
            h = hashPos(j,i,W)
            dirs = []
            deltas = [(0,-1),(1,0),(0,1),(-1,0)]
            for d in deltas:
                x = j + d[0]
                y = i + d[1]
                if arr[y][x] == "#": dirs.append(h)
                else: dirs.append(hashPos(x,y,W))
                out[h] = dirs
    return out

def BFS(pts,start,goals):
    seen = {start}
    todo = deque([(start,0)])
    while todo:
        pos,depth = todo.popleft()
        if pos in goals: return [pos,depth]
        for i in range(4):
            dirs = pts[pos]
            check = dirs[i]
            if check == pos: continue
            if check in seen: continue
            seen.add(check)
            todo.append((check,depth+1))
def Astar(pts,starts,goals):
    seen = {starts:0}
    todo = []
    distances = {}
    heapq.heappush(todo,(0,(starts,1)))
    while todo:
        prio,temp = heapq.heappop(todo)
        pos = temp[0]
        depth = temp[1]
        for i in range(4):
            newPos = []
            for p in pos:
                n = pts[p][i]
                newPos.append(n)
            newPos = tuple(newPos)
            dist = 0
            for i in range(len(newPos)):
                p = newPos[i]
                g = goals[i]
                if p in distances:
                    d = distances[p]
                else:
                    d = BFS(pts,p,goals)
                    d = d[1]
                    distances[p] = d
                if d > dist: dist = d
            if dist == 0: return depth
            if newPos in seen:
                if seen[newPos] <= depth: continue
            seen[newPos] = depth
            #todo.append((newPos,depth+1))
            prio = depth + dist
            heapq.heappush(todo,(prio,(newPos,depth+1)))


def solve(arr):
    L = len(arr[0])
    pts = getPos(arr)
    out = 0
    goals = []
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] == "S":
                goals.append(hashPos(j,i,L))
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] == "@":
                h = hashPos(j,i,L)
                shelter = BFS(pts,h,goals)
                out += shelter[1]
    return out
def solve2(arr):
    pts = getPos(arr)
    L = len(arr[0])
    out = 0
    goals = []
    starts = []
    shelters = []
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] == "@":
                starts.append(hashPos(j,i,L))
            if arr[i][j] == "S":
                shelters.append(hashPos(j,i,L))
    for s in starts:
        shelter = BFS(pts,s,shelters)
        goals.append(shelter[0])
    return Astar(pts,tuple(starts),goals) 


with open("Day10in.txt") as f:
    data = f.read().strip().split("\n\n")
p1 = 1
p2 = 1
for d in data:
    d = d.split("\n")
    p1 *= solve(d) 
    num = solve2(d)
    p2 *= num
    print(num)
print(p1)
print(p2)
