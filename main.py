from bisect import*
from glob import*
r=open(f:=glob('input/*')[0]);next(r)
for n,s in zip(r,r):
 t=[]
 for x in map(int,s.split()):t[(i:=bisect(t,x-1)):i+1]=[x]
 print(len(t),file=open(f.replace('in','out'),'a'))