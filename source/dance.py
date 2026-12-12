import math
F=24
seq=[0,1,2,3,4,5,6,7, 6,4,3,5,0,2,1,4, 5,0,3,2,4,7,6,1, 1,6,2,7,0,4,3,5]
notes=[(j*.5+.25,i) for j,i in enumerate(seq)]
for j in range(8):notes.append((8.25+j*.5+.25,[7,6,4,1,2,3,0,5][j]))
for j in range(8):notes.append((12.25+j*.5,7-seq[24+j]))
for i in range(8):notes.append((16.45+.095*i,i))
def lift(t,i):
 ss=[0]
 for a,k in notes:
  if k!=i:continue
  x=t-a;d=.23 if x<0 else (.73 if a<16 else 1.25)
  if abs(x)<d:ss.append((.5+.5*math.cos(math.pi*x/d))*(40 if a<16 else 34))
 return max(ss)
