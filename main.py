import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(i)[0];a=iter(open(i+'/'+n).read().split())
for _ in range(int(next(a))):
 r=int(next(a));c=int(next(a));s='#'+'#'.join(next(a)for _ in range(r))+'#'*(c+1);S,E=map(s.find,'SE');v=f={E};d=0
 while S not in f and f:d+=1;f={y for x in f for y in(x-1,x+1,x-c-1,x+c+1)if s[y]>'#'}-v;v|=f
 print(f and d or-1,file=open(o+'/'+n[:-2]+'out','a'))
