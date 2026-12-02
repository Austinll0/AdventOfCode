class present:
    def __init__(self,lines):
        self.points = []
        for i in range(3):
            for j in range(3):
                if lines[i][j] == '#':
                    self.points.append( [i,j])
    def __repr__(self):
        out = "";
        for i in range(3):
            line = "";
            for j in range(3):
                if [i,j] in self.points: line+="#"
                else: line += "."
            out += line + "\n"
        return out
            
presents = []
with open("Day12ex.txt","r") as f:
    for i in range(5):
        f.readline();
        plines = [f.readline() for i in range(3)]
        presents.append(present(plines))
        f.readline()

for p in presents: print(p)
