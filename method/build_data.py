import json,datetime
from final import T,K,O,A,L,s
JOB=dict(collection='Collection tracker',scanner='Card scanner only',deckbuild='Deck builder',deckcheck='Deck checking and tuning',life='Life counter',podlog='Playgroup log and leagues',play='Play Magic on screen',search='Card and art search',market='Prices and shopping',game='Puzzle or daily game',matchtrack='Match tracker (digital, competitive)',rules='Rules help',tokens='Tokens',picker='Commander or deck picker',content='News and content',physical='Printables and accessories',suite='All-in-one suite',other='Other')
RAT=dict(D='Duplicate',V='Variation',U='Distinct'); ST=dict(working='Seen working',landing_only='Landing or login page',store_or_repo='Store or code page',no_link='No link in post')
M=['own_cards','scan','value','deck_edit','from_owned','wantlist','alerts','trade']
FL=dict(deck_edit='Create or save deck lists',card_search='Search or browse cards',own_cards='Record the cards you own',from_owned='Match decks to cards you own',suggest='Suggest cards or cuts',game_log='Log wins and match stats',life_counter='Count life totals',scan='Scan cards with a camera',value='Show card or collection value',bracket='Rate power or bracket',combos='Find combos',draft='Draft, sealed or pack opening',wantlist='Want list',llm_inside='AI model inside the product',news='News or metagame',goldfish='Solo playtesting',rules_help='Rules help',events='Events, leagues or player finder',engine='Rules engine or bot',quiz='Quiz or puzzle',price_compare='Compare prices or find deals',online_play='Play with others online',alerts='Price or release alerts',trade='Trade or lend cards',mcp='Connect your own AI (MCP)',plain_english='Plain-English card search',token_tool='Token display')
FIX={'cards1000':'Guess a card from its art; 32Decks lists a similar daily guessing game.'}
idx={k:i for i,k in enumerate(K)}
def earlier(k): return any(T[t]['first']<T[k]['first'] for t in T[k]['twin'])
rows=[]
for k in K:
    t=T[k]; d=t['date'][:10]
    r=dict(tool=t['name'],job=JOB[t['job']],rating=RAT[O[k]],votes=' '.join(t['votes']),closest=', '.join(T[x]['name'] for x in t['twin']),why=FIX.get(k) or t['reason'],what=t['summary'],site=ST[t['status']],posted=d,score=t['score'],comments=t['comments'],posts=len(t['posts']),after_equivalent='Yes' if O[k]=='D' and earlier(k) else 'No',features='; '.join(FL[f] for f in FL if f in t['full']),built_with_ai=t['ai'],url=t['urls'][0])
    for m in M: r['has_'+m]='Yes' if m in t['full'] else ''
    rows.append(r); assert r['why'],k
tp={i:k for k in K for i in T[k]['posts']}
posts=[dict(n=i,title=p['title'],posted=p['date'][:10],score=int(p['score']),comments=int(p['comments']),kind='Tool' if i in tp else 'Discussion',period='20–30 Nov' if p['date']<'2026-12' else '1–15 Dec' if p['date']<'2026-12-16' else '16–30 Dec',url=p['url']) for i,p in enumerate(s,1)]
import collections
fc=collections.Counter(f for k in K for f in T[k]['full']); feats=[dict(feature=FL[f],tools=c) for f,c in fc.most_common()]
code=lambda f:dict(label=f,value=open(f).read(),type='code',lang='python')
def dump(n,rows,files): json.dump(dict(rows=rows,meta=[code(f) for f in files]+[dict(label='Input',value='Reddit export of r/MTGtools, saved 30 Dec 2026')]),open(f'dash/{n}.json','w'),ensure_ascii=False)
if __name__=='__main__':
    dump('tools',rows,['analyse.py','ov.py','final.py','build_data.py']); dump('posts',posts,['build_data.py']); dump('features',feats,['build_data.py'])
    print(len(rows),len(posts),sum(r['after_equivalent']=='Yes' for r in rows),[ (r['tool'],r['what'],'|',r['why']) for r in rows if r['rating']=='Distinct'])
    print(datetime.datetime.now(datetime.timezone.utc).isoformat())
