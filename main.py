import json as j,os,re
D=os.getenv
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()]
I=D('MAKEFUN_INPUT_DIR','/input')
O=D('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
n,m,h,g=j.load(open(I+'/'+f,'rb')).values()
w={x.lower()for x in W(g)if len(x)>2}
R=set()
L=''
for t in h:
 if t[0]=='u'and w&{x.lower()for x in W(t[6:])if len(x)>2}:
  R.update(N(t[6:]))
 elif t[0]=='c':L=t[11:]
r=f'Oh {n}, {M[m]}!'
if R:r+=f" I remember {', '.join(sorted(R))}."
if L and W(r.lower())==W(L.lower()):r+=' again'
open(O+'/'+f[:-3]+'.out','w').write(j.dumps({'reply':r,'remember':N(g)[:10]}))