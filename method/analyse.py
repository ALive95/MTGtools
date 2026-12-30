import json,collections,random,itertools
import numpy as np
from units import units,s
R={}
for b,(x,y) in {1:(1,3),2:(1,2),3:(2,3)}.items():
    for r,a in (('A',x),('B',y)):
        for o in json.load(open(f'code_batch{b}_agent{a}.json',encoding='utf-8')): R.setdefault(o['key'],{})[r]=o
S={o['key']:o for b in (1,2,3) for o in json.load(open(f'site_batch{b}.json',encoding='utf-8'))}
L=json.load(open('lead_primary.json',encoding='utf-8')); F=list(R['tapps']['A']['features'])
# adjudicated disagreements, decided against the post text (1 = tool has it)
ADJ={('edhspace','bracket'):0,('edhspace','wantlist'):0,('edhere','token_tool'):0,('podkins','token_tool'):0,('cutcourt','deck_edit'):0,('isitagc','bracket'):0,('lairalert','wantlist'):0,('mtgdeckbrew','price_compare'):1,('manaweft','news'):0,('manabrew','deck_edit'):1,('manabrew','goldfish'):0,('manacart','card_search'):0,('arcanumvault','wantlist'):0,('bulkpicker','value'):1,('rhystictutor','value'):1,('rhystictutor','llm_inside'):1,('cauldronprinter','engine'):0,('mtgt3','goldfish'):0,('commandsync','card_search'):0,('manafold','bracket'):0,('zwipe','card_search'):0,('deckcheck','value'):1,('decks32','deck_edit'):1,('decks32','bracket'):0,('deckstudio','bracket'):0}
T={}
for u in units:
    k=u['key'];a,b=R[k]['A'],R[k]['B'];used=0
    text=set()
    for f in F:
        x,y=a['features'][f],b['features'][f]
        if x!=y: x=ADJ[(k,f)]
        if x: text.add(f)
    c=collections.Counter([a['primary'],b['primary'],L[k]]).most_common(1)[0][0]
    if k=='manaledger': c='collection' # job only visible on its Steam page
    P=[s[i-1] for i in u['posts']]
    ai=a['ai_built'] if a['ai_built']==b['ai_built'] else 'unclear' if 'unclear' in (a['ai_built'],b['ai_built']) else 'some'
    T[k]=dict(key=k,name=u['name'],job=c,text=text,full=text|set(S[k]['site_adds'])-set(S[k]['site_missing']),first=u['posts'][0],date=P[0]['date'],posts=u['posts'],urls=[p['url'] for p in P],score=int(P[0]['score']),comments=int(P[0]['comments']),author=P[0]['author'],ai=ai,status=S[k]['status'],diff=a['differentiator'],summary=a['summary'],platform=sorted(set(a['platform'])|set(b['platform'])))
K=list(T)
def covered(k,fs,same=True,earlier=False,minf=2,bundle=False):
    x=T[k][fs]
    if len(x)<minf: return []
    return [j for j in K if j!=k and (not same or T[j]['job']==T[k]['job']) and x<=T[j][fs] and (not earlier or T[j]['first']<T[k]['first'])]
if __name__=='__main__':
    C=collections.Counter(t['job'] for t in T.values()); n=len(K); print(n,C.most_common())
    print('jobs',len(C),'tools with >=1 same job',sum(c for c in C.values() if c>1),'>=5 others',sum(c for c in C.values() if c>=6))
    print('effective number of jobs (inverse Simpson)',1/sum((c/n)**2 for c in C.values()))
    for fs in ('text','full'):
        print('==',fs,'mean feats',np.mean([len(t[fs]) for t in T.values()]),'median',np.median([len(t[fs]) for t in T.values()]))
        fc=collections.Counter(f for t in T.values() for f in t[fs]); print(fc.most_common())
        el=[k for k in K if len(T[k][fs])>=2]
        for lab,kw in (('same job',dict()),('any job',dict(same=False)),('same job earlier',dict(earlier=True)),('any job earlier',dict(same=False,earlier=True))):
            cv=[k for k in K if covered(k,fs,**kw)]
            print(f'  covered {lab}: {len(cv)} of {len(el)} eligible / {n}')
            if lab in('same job','any job') : print('    ',[(k,covered(k,fs,**kw)[:4]) for k in cv])
        # jaccard NN
        J=lambda a,b: len(a&b)/len(a|b) if a|b else 0
        nn={k:max(((J(T[k][fs],T[j][fs]),j) for j in K if j!=k)) for k in K}
        v=[nn[k][0] for k in el]; print('  NN jaccard median',np.median(v),'>=.5',sum(x>=.5 for x in v),'>=.75',sum(x>=.75 for x in v),'=1',sum(x==1 for x in v))
        # null: shuffle features across eligible tools preserving each tool's count and approx prevalence (curveball)
        rng=random.Random(1); obs=sum(bool(covered(k,fs,same=False)) for k in el); M0=[set(T[k][fs]) for k in K]; res=[]
        for r in range(200):
            M=[set(x) for x in M0]
            for _ in range(1500):
                a,b=rng.sample(range(n),2); oa=list(M[a]-M[b]);ob=list(M[b]-M[a]);pool=oa+ob;rng.shuffle(pool);c=M[a]&M[b];M[a]=c|set(pool[:len(oa)]);M[b]=c|set(pool[len(oa):])
            res.append(sum(any(i!=j and M[i]<=M[j] for j in range(n)) for i in range(n) if len(M[i])>=2))
        print('  any-job covered obs',obs,'null mean',np.mean(res),'range',np.percentile(res,[2.5,97.5]))
    print('own_cards tools',sum('own_cards' in t['full'] for t in T.values()))
    print('--by job, order:'); 
    for j,c in C.most_common(): print(j,c,[(k,len(T[k]['full']),T[k]['score']) for k in K if T[k]['job']==j])
    # time
    seen=collections.Counter();late=[]
    for k in sorted(K,key=lambda k:(T[k]['first'],K.index(k))): late.append((k,seen[T[k]['job']],T[k]['score'],T[k]['comments'],T[k]['date'][:10])); seen[T[k]['job']]+=1
    print('first of kind',sum(x[1]==0 for x in late),'>=3 before',sum(x[1]>=3 for x in late))
    for a in range(0,105,35): b=late[a:a+35]; print(b[0][4],b[-1][4],'first of kind',sum(x[1]==0 for x in b),'med score',np.median([x[2] for x in b]),'zero',sum(x[2]==0 for x in b))
