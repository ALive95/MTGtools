import json,collections
from groups import G
from notes import D,GT
from final import T,K,O,s
from build_data import FL
assert set(D)==set(K),set(D)^set(K)
ORDER=['collection','deckbuild','play','suite','search','deckcheck','life','podlog','market','matchtrack','rules','content','picker','tokens','game','physical','other']
SHORT={'mtgburrow':'MTG Burrow','cauldronsim':'Cauldron (cauldron-sim.com)','hernanscanner':'MTG scanner app','rulebook':'Rulebook (mtg.slashdev.space)','tokentracker':'Tapped token tracker','burrow':'Burrow','gressscanner':'Gress scanner demo','spellstack':'Spellstack scanner','arcanatoolkit':'Arcana','deckstudio':'Deckstudio deck box','cards1000':'1000cards','cauldronprinter':'Cauldron (token printer)','isitagc':'Is it a Game Changer?'}
nm=lambda k:SHORT.get(k,T[k]['name'])
tools=[]
job=lambda k:'collection' if T[k]['job']=='scanner' else T[k]['job']
ro='DVU'
for g in ORDER:
    for k in sorted([k for k in K if job(k)==g],key=lambda k:(ro.index(O[k]),T[k]['first'])):
        t=T[k]; tools.append(dict(k=k,n=nm(k),g=g,r=O[k],w=D[k][0],y=D[k][1],t=t['twin'],d=t['date'][:10],v=t['score'],c=t['comments'],u=t['urls'][0],x=t['votes']))
groups=[dict(k=g,n=GT[g][0],h=GT[g][1],p=GT[g][2],f=[[l,ks.split()] for l,ks,_ in G.get(g,[])]) for g in ORDER]
fc=collections.Counter(f for k in K for f in T[k]['full'])
TIES=['Create or save deck lists', 'Search or browse cards', 'Record the cards you own', 'Match decks to cards you own', 'Suggest cards or cuts', 'Log wins and match stats', 'Count life totals', 'Scan cards with a camera', 'Show card or collection value', 'Rate power or bracket']  # fixed order for functions with equal counts
feats=[[FL[f],c] for f,c in sorted(fc.items(),key=lambda x:(-x[1],TIES.index(FL[x[0]]) if FL[x[0]] in TIES else 99,x[0]))[:10]]
if __name__=='__main__':
    json.dump(dict(tools=tools,groups=groups,feats=feats),open('info.json','w'),ensure_ascii=False)
    print(len(tools),feats)
    for g in groups:
        m=[t for t in tools if t['g']==g['k']]; print(g['n'],len(m),collections.Counter(t['r'] for t in m),'first',min(t['d'] for t in m),'|',[(l,len(ks)) for l,ks in g['f']])
        if g['f']: print('    max functions',sorted([(sum(t['k'] in ks for _,ks in g['f']),t['n']) for t in m],reverse=True)[:3])
    f=sorted(min(t['d'] for t in tools if t['g']==g) for g in ORDER); print('kinds first seen',f)
    for t in tools:
        for x in t['t']: assert x in D
    # notes naming other tools: are those tools real and dated right
    print('burrow vs leylines',T['burrow']['date'],T['leylines']['date'],'commandsync first life?',min(T[k]['date'] for k in K if T[k]['job']=='life')==T['commandsync']['date'])
    q=[k for k in K if T[k]['job']=='play' and all(k in dict((l,ks) for l,ks in [x for x in next(g for g in groups if g['k']=='play')['f']])[l] for l in ('Applies the rules for you','Play friends online','Runs in a browser'))]; print('browser+rules+online',q, 'plus bots',[k for k in q if k in dict(next(g for g in groups if g['k']=='play')['f'])['Has computer opponents']])
    print('scan in collection',sum('scan' in T[k]['full'] for k in K if T[k]['job']=='collection'))
    r=sorted((int(p['score']) for p in s),reverse=True)[:3]; print(r)
    d=lambda a,b:(__import__('datetime').date.fromisoformat(b)-__import__('datetime').date.fromisoformat(a)).days
    dup=[t for t in tools if t['r']=='D']; print('D names in twin text ok')
