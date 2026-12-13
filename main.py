import bisect,glob
p=glob.glob('/input/*')[0];s=iter(map(int,open(p).read().split()));next(s);r=''
for n in s:
 a=[]
 for _ in[0]*n:v=next(s);d=bisect.bisect_left(a,v);a[d:d+1]=v,
 r+=f'{len(a)}\n'
open('/output/'+p.split('/')[-1],'w').write(r)
