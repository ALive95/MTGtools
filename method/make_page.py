import json,re
import build_info as b
from build_data import posts
def c(x):
    if isinstance(x,str): return x if x.startswith('http') else x.replace("'", '’')
    if isinstance(x,list): return [c(i) for i in x]
    if isinstance(x,dict): return {k:c(v) for k,v in x.items()}
    return x
z=[]
for p in ('20–30 Nov','1–15 Dec','16–30 Dec'):
    q=[x for x in posts if x['kind']=='Tool' and x['period']==p]; z.append([p,int(100*sum(x['score']==0 for x in q)/len(q)+.5)])
d=c(dict(tools=[{k:v for k,v in t.items() if k not in('x','v','c')} for t in b.tools],groups=b.groups,feats=b.feats,zero=z))
h=open('template.html',encoding='utf-8').read().replace('/*DATA*/',json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('},{','},\n{'))
open('build/base.html','w',encoding='utf-8').write(h); print(len(h),z)
