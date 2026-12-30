import json,collections,re
import numpy as np
from analyse import T,covered,s,R
from ov import L,A,kap
from scipy.stats import spearmanr,mannwhitneyu
K=list(T); O={}
for k in K:
    r=[L[k]['rating'],A[1][k]['rating'],A[3][k]['rating']]; c=collections.Counter(r).most_common()
    O[k]=c[0][0] if c[0][1]>=2 else 'V'
    tw=collections.Counter(t for x in (L[k]['twin'],A[1][k]['twin'],A[3][k]['twin']) for t in x)
    T[k]['rating']=O[k]; T[k]['twin']=[t for t,_ in tw.most_common(3)] if O[k]!='U' else []; T[k]['votes']=''.join(r)
    T[k]['reason']=next((A[n][k]['reason'] for n in (1,3) if A[n][k]['rating']==O[k]),'')
if __name__=='__main__':
    c=collections.Counter(O.values());print(c,{x:round(v/105*100,1) for x,v in c.items()},'unanimous',sum(len(set(T[k]['votes']))==1 for k in K),'no majority',[k for k in K if len(set(T[k]['votes']))==3])
    print('D unanimous',sum(T[k]['votes']=='DDD' for k in K),'at least one D',sum('D' in T[k]['votes'] for k in K))
    J=collections.defaultdict(collections.Counter)
    for k in K: J[T[k]['job']][O[k]]+=1
    for j,x in sorted(J.items(),key=lambda z:-sum(z[1].values())): print(f'  {j:11}',sum(x.values()),dict(x),[k for k in K if T[k]['job']==j and O[k]=='D'])
    # hyp 2: any-tool collection
    oc=[k for k in K if 'own_cards' in T[k]['full']]; print('own_cards',len(oc),collections.Counter(T[k]['job'] for k in oc),'text only',sum('own_cards' in T[k]['text'] for k in K))
    print('core bundles: collection+deck_edit',sum({'own_cards','deck_edit'}<=T[k]['full'] for k in K),'life+gamelog',sum({'life_counter','game_log'}<=T[k]['full'] for k in K))
    # sensitivity bundle Bahamut
    B={'vdeckbox','deckanalyzer','focuspocus','isitagc','wsic','eorf','podshuffler'}; r=[O[k] for k in K if k not in B]; print('without 7-in-1 post',collections.Counter(r),len(r),r.count('D')/len(r))
    w=[k for k in K if T[k]['status']=='working']; print('only seen working',len(w),collections.Counter(O[k] for k in w))
    # duplicates at launch: twin already posted (D with an earlier twin)
    order={k:(T[k]['first'],i) for i,k in enumerate(K)}
    e=[k for k in K if O[k]=='D' and any(order[t]<order[k] for t in T[k]['twin'])]; print('D with earlier twin',len(e),'of',c['D'])
    # by thirds / time
    so=sorted(K,key=lambda k:order[k]); 
    wk=collections.defaultdict(collections.Counter)
    for k in so: 
        d=T[k]['date'][:10]; w_='1 Nov 21-30' if d<'2026-12' else '2 Dec 1-15' if d<'2026-12-16' else '3 Dec 16-30'; wk[w_][O[k]]+=1; wk[w_]['n']+=1; wk[w_]['zero']+=T[k]['score']==0; wk[w_].setdefault('sc',[]) if False else None
    print(dict(wk))
    for p in sorted(wk): ks=[k for k in so if ('1' if T[k]['date'][:10]<'2026-12' else '2' if T[k]['date'][:10]<'2026-12-16' else '3')==p[0]]; print(p,'median score',np.median([T[k]['score'] for k in ks]),'new to sub (no earlier twin or U)',sum(1 for k in ks if not(O[k]=='D' and any(order[t]<order[k] for t in T[k]['twin']))))
    # reception: one row per distinct first post
    rows={}
    for k in K: rows.setdefault(T[k]['first'],[]).append(k)
    one=[v[0] for v in rows.values() if len(v)==1]
    for r in 'DVU': x=[T[k]['score'] for k in one if O[k]==r]; y=[T[k]['comments'] for k in one if O[k]==r]; print(r,len(x),'score median',np.median(x),'mean',np.mean(x),'zero share',np.mean([a==0 for a in x]),'comments median',np.median(y))
    d=[T[k]['score'] for k in one if O[k]=='D'];nd=[T[k]['score'] for k in one if O[k]!='D'];print('MWU D vs not',mannwhitneyu(d,nd)); 
    print('score vs date',spearmanr([T[k]['first'] for k in one],[T[k]['score'] for k in one]))
    # within-period test
    import random
    rng=random.Random(0); per=lambda k:'1' if T[k]['date'][:10]<'2026-12' else '2' if T[k]['date'][:10]<'2026-12-16' else '3'
    def stat(lab): 
        tot=0
        for p in '123':
            a=[T[k]['score'] for k in one if per(k)==p and lab[k]=='D'];b=[T[k]['score'] for k in one if per(k)==p and lab[k]!='D']
            tot+=sum((x>y)-(x<y) for x in a for y in b)/(len(a)*len(b))
        return tot/3
    ob=stat(O);cnt=0
    for _ in range(4000):
        lab={}
        for p in '123': ks=[k for k in one if per(k)==p]; v=[O[k] for k in ks]; rng.shuffle(v); lab.update(zip(ks,v))
        cnt+=abs(stat(lab))>=abs(ob)
    print('within-period effect (Cliffs delta D vs non-D)',ob,'p',cnt/4000)
    al=[(int(p['score']),int(p['comments']),p['title'][:60]) for p in s]; print('all posts zero',sum(x[0]==0 for x in al),'of',len(al)); print(sorted(al,reverse=True)[:8]); print(sorted(al,key=lambda x:-x[1])[:8])
    print('AI',collections.Counter(T[k]['ai'] for k in K)); 
    dis=[bool(re.search(r'AI[ -]?(declaration|disclosure)|use of AI',p['text'],re.I)) for p in s]; print('posts with AI disclosure',sum(dis)); 
    print('platform',collections.Counter(x for k in K for x in T[k]['platform']),'web',sum('web' in T[k]['platform'] for k in K))
    print('says free',sum(bool(re.search(r'\bfree\b|gratis',' '.join(s[i-1]['text']+s[i-1]['title'] for i in T[k]['posts']),re.I)) for k in K))
    print('mana names',[T[k]['name'] for k in K if re.match('mana',T[k]['name'],re.I)])
    f=collections.Counter(x for k in K for x in T[k]['full']); print(f.most_common())
    print('repeat posts',sum(len(T[k]['posts'])-1 for k in K),[(k,len(T[k]['posts'])) for k in K if len(T[k]['posts'])>1])
    print('U',[k for k in K if O[k]=='U'])
    tc=collections.Counter(t for k in K if O[k]=='D' for t in T[k]['twin'] if O[t]=='D' or 1); print('most named twins',tc.most_common(12))
    for k in K: 
        if O[k]=='D': print(k,T[k]['votes'],T[k]['twin'],T[k]['reason'])
