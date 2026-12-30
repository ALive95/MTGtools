# tool key | name | post numbers (chronological index) 
import json,re
RAW='''cardexplorer|MTG Card Explorer|2
vdeckbox|Virtual Deckbox|4
deckanalyzer|Deck Analyzer (cmce)|4
focuspocus|Focus Pocus|4
isitagc|Is it a Game Changer?|4
wsic|What Should I Cut?|4
eorf|Enabler or Finisher|4
podshuffler|Pod Shuffler|4
commandsync|CommandSync|5
setbinder|Set Binder|6
lairalert|Lair Alert|7
manadork|Mana Dork|8
itutorfor|ITutorFor|9,55
mtgdeckbrew|MTG Deck Brew|10,49
packone|Pack One|11
edhspace|EDHspace|12,31,39,50
manaweft|Manaweft|13
builtfrombulk|BuiltFromBulk|14,48,61,71
bracketgathering|Bracket: The Gathering|15
veiled|Veiled|16
mtgcollector|MTG Collector|17
spellchasm|Spell Chasm|18
arcanavault|Arcana Vault|19
cartonews|Carto.news|20
magicleague|Magic League|21
moxen|Moxen|22
cardtraderdeals|CardTraderDeals|23
edhere|EDHere|24
manabrew|Manabrew|25
manafold|Manafold|26,94
chucklemagic|ChuckleMagic|28
polyglot|Polyglot Sleeves|29
mtgcontent|MTGContent|30
spellsage|Spell Sage|32
trolleri|Trolleri|33
manaledger|Mana Ledger|34
managraph|ManaGraph|35
manacart|Mana Cart|36
zwipe|Zwipe|37
podbalance|PodBalance|38
arcanumvault|The Arcanum Vault|40
mtgburrow|MTG Burrow (mtgburrow.com)|41
mtgharmony|MTG Harmony|42
cauldronsim|Cauldron (cauldron-sim.com)|43
manateca|ManaTeca|44
edhsynergy|EDH Synergy|45
rulebook|mtg.slashdev.space rulebook|46
deckcheck|DeckCheck|47
mtgvault|MTG Vault|51
binderkeep|binderkeep|53
affinity|Affinity|54
tapps|Tapps Tracker|56,67,121
mydecklist|MyDecklist.app|57
leylines|Leylines|58
mtgagents|mtg-agents|59
commandtax|CommandTax|60
nexus|Nexus|62
arcanatoolkit|Arcana (Windows toolkit)|63
bulkpicker|Bulk Picker's Companion|64
cardkaki|CardKaki|65
decktech|DeckTech|66
sworn|Sworn|68,84
roundtale|RoundTale|69
mtgsl|MTG Super League|70
manytcg|ManyTCG|72,76
landside|Landside|73
burrow|Burrow (base44)|74
redactit|Redact It|77
decks32|32Decks|78
dailyart|Magic Daily Art|79
carts|Carts|80
packtutor|PackTutor|81
cardomancy|Cardomancy|82
sleeve|Sleeve|83,106
matchcompanion|MTG Match Companion|85
podkins|Podkins|86
hernanscanner|MTG scanner (hernan)|87
summonink|SummonInk|88
mtglabels|MTG Labels|89
rhystictutor|RhysticTutor|90
jankdb|JankDB|91
stackweaver|StackWeaver|92
cauldronprinter|Cauldron (token printer)|93
tcgpredictions|TCGPredictions|95
ironsmith|IronSmith|96
tcglightning|TCG Lightning|97
gressscanner|Gress US card scanner (demo)|98
brewnight|BrewNight|99
cathy|CATHY|100
tcghawk|TCG Hawk|101
edhtally|EDH Tally|102
spellstack|Spellstack scanner|103
hiddencards|MTGA Hidden Cards|104
dailypack|Dailypack|105
cards1000|1000cards daily game|107
deckstudio|Deckstudio e-ink deck box|108
cutcourt|Cut Court|109
mtgt3|mtgt3|110
pentatable|Pentatable|111
taplens|TapLens|112,113
deckdeduction|Daily Deck Deduction|114
tokentracker|Tapped-token tracker (iOS)|116
nullpriority|Null Priority|117
mtgradar|MTG Radar|118
scorwell|Scorwell|120'''
d=json.load(open('../data/reddit_r_MTGtools_2026-12-30.json',encoding='utf-8'))['posts']
s=sorted(d,key=lambda p:p['date'])
units=[];used=set()
for l in RAW.split('\n'):
    k,n,ps=l.split('|'); ps=[int(x) for x in ps.split(',')]; used|=set(ps)
    units.append(dict(key=k,name=n,posts=ps))
non=[(i+1,p['title']) for i,p in enumerate(s) if i+1 not in used]
if __name__=='__main__':
    print(len(units),'tools;',len(used),'posts with tools; no tool:'); [print(' ',x) for x in non]
    clean=lambda t:re.sub(r'\n{3,}','\n\n',re.sub(r'\[?\]?\(?https://(preview|i)\.redd\.it\S+','',t.replace('\\','')))
    for b in range(3):
        U=units[b::3]
        out=[]
        for u in U:
            out.append(f"\n\n######## TOOL key={u['key']} name={u['name']}")
            for i in u['posts']:
                p=s[i-1]; out.append(f"--- post {i} ({p['date'][:10]}) TITLE: {p['title']}\n{clean(p['text'])}")
        open(f'batch{b+1}.txt','w').write('\n'.join(out)); print(b+1,len(U),len('\n'.join(out)),[u['key'] for u in U])
    json.dump(units,open('units.json','w'),indent=1)
