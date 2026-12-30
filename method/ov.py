import json,collections,re
from analyse import T,covered
L=json.load(open('lead_overlap.json',encoding='utf-8'))
A={n:{o['key']:o for o in json.load(open(f'overlap_agent{n}.json',encoding='utf-8'))} for n in (1,3)}
def kap(p,w=False):
    c='DVU';n=len(p);i=lambda x:c.index(x)
    d=(lambda a,b:abs(i(a)-i(b))) if w else (lambda a,b:a!=b)
    o=sum(d(a,b) for a,b in p)/n; X=collections.Counter(a for a,_ in p);Y=collections.Counter(b for _,b in p)
    e=sum(X[a]*Y[b]*d(a,b) for a in c for b in c)/n/n; return round(1-o/e,2),round(sum(a==b for a,b in p)/n,2)
if __name__=='__main__':
    for n in A: print(n,collections.Counter(o['rating'] for o in A[n].values()),'vs lead',kap([(L[k]['rating'],A[n][k]['rating']) for k in T]),'weighted',kap([(L[k]['rating'],A[n][k]['rating']) for k in T],True))
    print('1v3',kap([(A[1][k]['rating'],A[3][k]['rating']) for k in T]),kap([(A[1][k]['rating'],A[3][k]['rating']) for k in T],True))
    for k in T:
        r=[L[k]['rating'],A[1][k]['rating'],A[3][k]['rating']]
        if len(set(r))>1: print(k,''.join(r),L[k]['twin'],'|',A[1][k]['twin'],A[1][k]['reason'],'|',A[3][k]['twin'],A[3][k]['reason'])
