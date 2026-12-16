import glob,re
f,=glob.glob('/input/*');o=open(f.replace('in','out'),'w')
for m in re.split('\d.*',open(f).read())[2:]:
 w=m.find('\n',1);d={m.find('S'):0};m+='#'*w;q=[*d]
 for v in q:
  for u in v+1,v-1,v+w,v-w:
   if(u in d)^(m[u]>'#'):d[u]=d[v]+1;q+=u,
 print(d.get(m.find('E'),-1),file=o)