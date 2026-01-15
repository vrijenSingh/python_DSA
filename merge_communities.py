class UnionFind:
    def __init__(self, n:int):
        self.parent = [i for i in range(n)]
        self.size = [1]*(n)
    
    def find(self, x:int)->int:
        if x == self.parent[x]:
            return x
        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x:int, y:int)->None:
        rep_x, rep_y = self.find(x), self.find(y)
        if rep_x != rep_y:
            if self.size[rep_x] > self.size[rep_y]:
                self.size[rep_x] += self.size[rep_y]
                self.parent[rep_y] = rep_x
            else:
                self.size[rep_y] += self.size[rep_x]
                self.parent[rep_x] = rep_y

    def get_size(self, x:int)->int:
        return self.size[self.find(x)]
        
class MergeCommunities:
    def __init__(self, n:int):
        self.uf = UnionFind(n)
    
    def merge(self, x:int, y:int):
        self.uf.union(x,y)
    
    def get_community_size(self, x:int)->int:
        return self.uf.get_size(x)
    

raw_input = input()
#print(raw_input)
nq = raw_input.split(" ")
n = int(nq[0])
q = int(nq[1])
mc = MergeCommunities(n)
for i in range(int(q)):
    line = input()
    values = line.split(" ")
    if values[0] == "Q":
        #print(int(values[1]))
        print(mc.get_community_size(int(values[1])-1))
    if values[0] == "M":
        mc.merge(int(values[1]) -1, int(values[2]) -1)
        #print(int(values[1]), int(values[2]))