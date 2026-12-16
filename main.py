import re,glob
f,=glob.glob('/input/*');o=open('/output'+f[6:-2]+'out','w')
for m in re.split('\d.*',open(f).read())[2:]:
 w=m.find('\n',1);m+='#'*w;d={m.find('S'):0};q=[*d]
 for v in q:
  for u in v+1,v-1,v+w,v-w:
   if m[u]>'#'and u not in d:d[u]=d[v]+1;q+=u,
 print(d.get(m.find('E'),-1),file=o)