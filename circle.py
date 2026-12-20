import math
class cse:
    def __init__(self,r):
        self.r=r
    def mech(self):
        return math.pi*self.r**2
a=float(input())
c=cse(a)
print(c.mech())