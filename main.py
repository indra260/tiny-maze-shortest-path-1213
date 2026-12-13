import glob,re
a,=glob.glob('/input/*');o=open('/output'+a[6:-2]+'out','w')
for m in re.split(r'\d.*\n',open(a).read())[2:]:
 g='#'*(w:=m.find('\n')+1)+'#'.join(m.split())+'#'*w;d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]>'#'and y not in d:d[y]=d[x]+1;q+=y,
 print(d.get(g.find('E'),-1),file=o)