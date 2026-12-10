from bisect import*
from glob import*
f,=glob('/input/*')
w=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):
  d[(i:=bisect(d,x-1)):i+1]=[x]
 print(len(d),file=w)