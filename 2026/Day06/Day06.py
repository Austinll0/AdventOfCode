import time
start = time.time()
class light:
    def __init__(self,k,v):
        self.n = k
        self.c = v
        self.lc = len(self.c)
        self.pos = None
    def edgeRight(self,dic):
        for val in self.c:
            if val == self.left.n: continue;
            new = dic[val]
            if new.lc == 4: continue;
            self.setRight(new)
            if new.lc == 2:
                for q in new.c:
                    if q == self.n: continue
                    new.setBot(dic[q])
                    new.bot.edgeBot(dic)
            else:    
                self.right.edgeRight(dic)
    def edgeBot(self,dic):
        for val in self.c:
            if val == self.top.n: continue;
            new = dic[val]
            if new.lc == 4: continue;
            self.setBot(new)
            if new.lc == 2:
                if self.pos[0] * self.pos[1] > 0: return
                for q in new.c:
                    if q == self.n: continue
                    new.setRight(dic[q])
                    new.right.edgeRight(dic)
            else:    
                self.bot.edgeBot(dic)
    def defineRow(self,dic):
        other = self.top.right
        new = set(self.c) & set(other.c)
        if len(new) > 1:
            new.remove(self.top.n)
        new = new.pop()
        new = dic[new]
        self.setRight(new)
        other.setBot(new)
        if new.lc < self.lc: 
            return
        else: new.defineRow(dic)
        try: 
            self.bot.defineRow(dic)
        except AttributeError: return
    def startPoint(self,dic):
        self.pos = (0,0)
        self.setRight(dic[self.c[0]])
        self.setBot(dic[self.c[1]])
        self.right.edgeRight(dic)
        self.bot.edgeBot(dic)
        self.bot.defineRow(dic)
    def setBot(self,l):
        self.bot = l
        self.bot.top = self
        self.bot.pos = (self.pos[0],self.pos[1]+1)
    def setRight(self,l):
        self.right = l
        self.right.left = self
        self.right.pos = (self.pos[0]+1,self.pos[1])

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
thingy = {}
for l in lines:
    l2 = l.split("-")
    l3 = l2[1].split(",")
    l4 = int(l2[0])
    l5 = [int(x) for x in l3]
    if l4 in thingy:
        thingy[l4].extend(l5)
    else: thingy[l4] = l5
    for n in l5:
        if n in thingy: thingy[n].append(l4)
        else: thingy[n] = [l4]
lights = {}
for k,v in thingy.items():
   lights[k] = light(k,v)
for k in lights.keys():
    l = lights[k]
    if l.lc == 2:
        l.startPoint(lights)  
        break
mid = int(len(lights)**0.5/2)
for k in lights.keys():
    if lights[k].pos == (mid,mid): print(k)

targets = [(47,30),(29,59),(56,35)]

goals = [];
goals.append(lights[1].pos)
goals.append(lights[2].pos)
goals.append(lights[3].pos)
goals.append(lights[2026].pos)

while slope(goals[0],goals[1]) != slope(targets[0],targets[1]):
    goals = rotate(goals)
if slope(goals[0],goals[2]) != slope(targets[0],targets[2]):
    goals = flip(goals)
while slope(goals[0],goals[1]) != slope(targets[0],targets[1]):
    goals = rotate(goals)
goals = translate(goals,targets)
end = time.time()
print(goals[3])
print("Time:",end-start,"s")
