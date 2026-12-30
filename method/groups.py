import json,re
from final import T,K,O,s
S={o['key']:o for b in (1,2,3) for o in json.load(open(f'site_batch{b}.json',encoding='utf-8'))}
G={
'collection':[
 ('Scans cards','mtgcollector arcanavault moxen manateca binderkeep packtutor cardomancy sleeve hernanscanner gressscanner spellstack',r'scan'),
 ('Shows what it is worth','mtgcollector moxen manaledger mtgburrow packtutor cardomancy sleeve hernanscanner jankdb setbinder',r'value|price'),
 ('Says where a card is kept','manateca mtgvault binderkeep mtgburrow jankdb setbinder',r'storage|binder|which binder|location'),
 ('Builds decks','arcanavault moxen manaledger manateca mtgvault packtutor cardomancy sleeve hernanscanner jankdb',r'deck'),
 ('Checks decks against your cards','arcanavault mtgburrow manateca mtgvault packtutor sleeve hernanscanner jankdb manaledger',r'you own|already own|missing|inventory comparison|using your collection|have already'),
 ('Want list','setbinder mtgburrow packtutor hernanscanner jankdb manateca manaledger',r'wish|want list|missing cards'),
 ('Price alerts','packtutor cardomancy sleeve hernanscanner manaledger',r'alert'),
 ('Trades or loans','mtgburrow jankdb packtutor',r'trad(e|ing)')],
'deckbuild':[
 ('Suggests cards','manadork mtgdeckbrew edhspace builtfrombulk spellchasm zwipe mtgagents decktech tcglightning brewnight',r'suggest|recommend|build|EDHREC|ranked'),
 ('Works from cards you own','mtgdeckbrew edhspace builtfrombulk spellchasm mtgagents tcglightning brewnight manadork',r'you own|your collection|collection|owned'),
 ('Finds combos','manadork edhspace mtgagents tcglightning brewnight',r'combo'),
 ('Tests the deck','manadork edhspace builtfrombulk mtgagents decktech brewnight',r'goldfish|playtest|practice|sample hands|opening'),
 ('Handles brackets','manadork edhspace builtfrombulk mtgagents brewnight',r'bracket'),
 ('AI helper built in','builtfrombulk mtgagents',r'\bAI\b'),
 ('Connects to your own AI','edhspace decktech tcglightning brewnight',r'MCP|Claude connection')],
'play':[
 ('Applies the rules for you','edhere manabrew cauldronsim stackweaver ironsmith mtgt3 pentatable nullpriority',r'rules|engine|Forge'),
 ('Has computer opponents','edhere manabrew chucklemagic cauldronsim stackweaver ironsmith mtgt3 pentatable',r'\bbots?\b|AI opponent|against the AI|vs AI|Forge AI|AI pilots'),
 ('Play friends online','manabrew landside stackweaver ironsmith mtgt3 pentatable nullpriority',r'online|friends|lobby|join|pod'),
 ('Runs in a browser','manabrew cauldronsim landside stackweaver ironsmith mtgt3 pentatable nullpriority',r'browser|web\b|site'),
 ('Drafts or sealed','edhere chucklemagic landside stackweaver pentatable',r'draft|sealed|packs'),
 ('Wrote its own rules engine','cauldronsim ironsmith mtgt3 nullpriority',r'from scratch|custom-made rules|separate rules engine|the engine treats')],
'search':[
 ('Understands plain English','manaweft leylines burrow',r'plain English|natural language|the way you.d say'),
 ('Searches the artwork','manaweft dailyart',r'painting|illustration'),
 ('Finds similar cards','cardexplorer manaweft managraph leylines burrow',r'similar'),
 ('Shows combos','cardexplorer leylines',r'combo'),
 ('Checks cards you own','cardexplorer leylines',r'collection'),
 ('Saves lists','itutorfor manaweft burrow hiddencards',r'\bsav|lists|favourites|list export'),
 ('Phone app','itutorfor dailyart',r'iOS|Android|Play')],
'suite':[
 ('Tracks your collection','manafold trolleri edhsynergy affinity manytcg tcghawk',r'collection|binders|owned'),
 ('Builds decks','manafold trolleri edhsynergy affinity mydecklist manytcg decks32',r'deck'),
 ('Scans cards','manafold trolleri affinity',r'scan'),
 ('Counts life','manafold trolleri affinity manytcg decks32',r'life'),
 ('Logs wins and stats','trolleri edhsynergy affinity manytcg decks32',r'stat|won|results'),
 ('Runs or lists events','edhsynergy mydecklist tcghawk',r'league|event|tournament'),
 ('Trades or loans','edhsynergy tcghawk',r'trad|borrow'),
 ('Finds combos','trolleri edhsynergy affinity',r'combo')],
'deckcheck':[
 ('Judges the bracket','podbalance deckcheck rhystictutor',r'bracket'),
 ('Checks the mana','deckanalyzer wsic deckcheck',r'mana'),
 ('Counts ramp, draw and removal','deckanalyzer wsic podbalance',r'removal'),
 ('Helps you cut to size','wsic deckcheck cutcourt',r'\bcut|get to 100'),
 ('Compares several decks','deckanalyzer podbalance deckcheck',r'compare|side by side'),
 ('Finds combos','podbalance rhystictutor',r'combo'),
 ('Looks at cards you own','deckcheck rhystictutor',r'own')],
'life':[
 ('Commander damage and poison','commandsync commandtax nexus podkins cauldronprinter cathy scorwell',r'damage[\s\S]*poison|poison[\s\S]*damage'),
 ('Runs in a browser','commandsync commandtax nexus podkins',r'browser|webapp'),
 ('Syncs several phones','commandsync commandtax nexus',r'sync|multiple devices'),
 ('Keeps match stats','commandsync nexus scorwell',r'stats|win rates'),
 ('Dice','commandsync commandtax cauldronprinter',r'dice|die roller'),
 ('Undo','commandtax cathy',r'undo'),
 ('Imports decks','commandsync cathy',r'import')],
'market':[
 ('Compares shops','lairalert manacart cardkaki',r'secondary markets|stores|participating'),
 ('Finds underpriced cards','cardtraderdeals',r'below the average'),
 ('Takes a whole deck list','manacart cardkaki',r'paste a (card|deck)'),
 ('Alerts','lairalert cardtraderdeals arcanumvault cardkaki',r'alert|notif|email'),
 ('Price history','arcanumvault bulkpicker',r'price history|chart|historical'),
 ('Covers sealed product','lairalert cardtraderdeals manacart arcanumvault tcgpredictions',r'sealed|packs|lair'),
 ('Works out pack odds','tcgpredictions',r'pull rate|odds')],
'game':[
 ('New puzzle every day','packone bracketgathering carts dailypack cards1000 deckdeduction',r'dail|every day'),
 ('Trains a playing skill','packone deckdeduction',r'learn|teach|skill'),
 ('Unlimited or practice mode','packone cards1000 deckdeduction',r'unlimited|infinite|practice'),
 ('Leaderboard','dailypack deckdeduction',r'leaderboard'),
 ('Share your result or puzzle','bracketgathering dailypack deckdeduction',r'shar')],
'podlog':[
 ('Records who won','magicleague roundtale mtgsl edhtally mtgradar',r'result|wins|won|rankings|report'),
 ('Standings or ratings','magicleague mtgsl edhtally mtgradar',r'ranking|standings|elo|league'),
 ('Counts life','magicleague roundtale edhtally mtgradar',r'life|vidas'),
 ('Arranges tables or pairings','podshuffler mtgsl mtgradar',r'pods|pairing|emparejamientos'),
 ('Schedules game days','magicleague mtgradar',r'schedule|organiza|eventos'),
 ('Friends can play as guests','roundtale edhtally',r'guest'),
 ('Finds players near you','mtgradar',r'near|cerca')],
'matchtrack':[
 ('Logs games by itself','tapps taplens',r'logged automatically|reads your games|follows your games|automatic match'),
 ('Win rate by opposing deck','tapps matchcompanion taplens',r'archetype|matchup'),
 ('Sideboard plans','tapps matchcompanion taplens',r'sideboard'),
 ('Draw odds','tapps taplens',r'draw odds'),
 ('Compares versions of a deck','arcanatoolkit matchcompanion',r'versions'),
 ('Tracks fees and store credit','matchcompanion',r'store credit')]}
def txt(k):
    t=' '.join(s[i-1]['title']+' '+s[i-1]['text'] for i in T[k]['posts'])+' SITE '+S[k]['evidence']
    if T[k]['posts']==[4]:
        name={'vdeckbox':'Virtual Deckbox','deckanalyzer':'Deck Analyzer','focuspocus':'Focus Pocus','isitagc':'Is it a Game','wsic':'What Should I Cut','eorf':'Enabler or','podshuffler':'Pod Shuffler'}[k]
        t=t[t.index('*'+name):]; t=t[:t.index('oneapp.dev')]+' SITE '+S[k]['evidence']
    return t
if __name__=='__main__':
    for g,fs in G.items():
        mem=[k for k in K if T[k]['job']==g or (g=='collection' and T[k]['job']=='scanner')]
        for lab,ks,rx in fs:
            ks=[x for x in ks.split() if not x.endswith(':0')]; assert set(ks)<=set(mem),(g,lab,set(ks)-set(mem))
            for k in mem:
                m=re.search(rx,txt(k),re.I)
                if k in ks and not m: print('YES without wording:',g,lab,k,S[k]['site_adds'])
                if k not in ks and m:
                    a=m.start();print('NO but wording:',g,lab,k,'|',txt(k)[max(0,a-60):a+70].replace('\n',' '))
