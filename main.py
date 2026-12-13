import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
a=open(i+'/'+os.listdir(i)[0]).read().split()[1:]
while a:
 R,C=map(int,a[:2]);del a[:2]
 g='#'.join(a[:R]+['#'*C]);del a[:R]
 s,t=map(g.find,'ES');d=0;v=F={s}
 while F and t not in F:F={j for x in F for j in(x-1,x+1,x-C-1,x+C+1)if g[j]>'#'}-v;v|=F;d+=1
 print(d*(t in F)or-1,file=open(o+'/'+os.listdir(i)[0][:-2]+'out','a'))