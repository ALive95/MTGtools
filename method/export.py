import csv,sys
from build_info import tools,groups,T,K,O
from groups import S
out=sys.argv[1]
R=dict(D='Repeats another tool',V='Same job, done differently',U='No equivalent'); nm={t['k']:t['n'] for t in tools}; gn={g['k']:g['n'] for g in groups}
ST=dict(working='seen working',landing_only='landing or login page only',store_or_repo='store or code page only',no_link='no usable link')
with open(out+'/data/tools.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['tool','group','rating','three_ratings','what_it_does','comparison','closest_tools','posted','votes','comments','number_of_posts','site_check','ai_use_in_building','platforms','post_url'])
    for t in tools:
        x=T[t['k']]; w.writerow([t['n'],gn[t['g']],R[t['r']],' '.join(t['x']),t['w'],t['y'],'; '.join(nm[i] for i in t['t']),t['d'],t['v'],t['c'],len(x['posts']),ST[x['status']],x['ai'],'; '.join(x['platform']),t['u']])
with open(out+'/data/functions.csv','w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow(['group','tool','function','mentioned'])
    for g in groups:
        for t in [t for t in tools if t['g']==g['k']]:
            for l,ks in g['f']: w.writerow([g['n'],t['n'],l,'yes' if t['k'] in ks else ''])
m=[]; a=m.append
a('''# Tool overlap on r/MTGtools

30 December 2026

Half of the tools posted on r/MTGtools repeat another tool from the same sub: 53 out of 105. A further 38 do a job that another tool also does, but in a different enough way to be a real choice, and 14 have no equivalent. So it is too strong to say that most tools are redundant. It is accurate for collection trackers, where 13 of 16 are repeats.

The sub was created on 19 November 2026. The data covers its first six weeks, from 20 November to 30 December, so it describes a launch period and says little about long-term trends.

## Groups

| Group | Tools | Repeats | Same job, different way | No equivalent |
|---|---|---|---|---|''')
for g in groups:
    r=[t['r'] for t in tools if t['g']==g['k']]; a(f"| {g['n']} | {len(r)} | {r.count('D')} | {r.count('V')} | {r.count('U')} |")
a('| Total | 105 | 53 | 38 | 14 |\n')
a('''The two unreleased card scanners were first counted as a group of their own and were later moved into collection trackers.

## Timeline

Sixteen of the 17 groups had started by 30 November. Match trackers came last, on 7 December. Of the 53 repeats, 36 were posted after a tool that already did the job. That is 34% of all tools. The other 17 were posted before their equivalents or alongside them.

## Most built

These counts cover all 105 tools, whatever group they are in.

| Function | Tools |
|---|---|''')
from build_info import feats
for l,c in feats: a(f'| {l} | {c} |')
a('''
## Originality

Repeats have a median of 2 votes, and so do tools that do the same job differently. Tools with no equivalent have a median of 3. Comparing repeats with everything else posted in the same period, the difference is within chance (permutation test, p = 0.66).

The posting date matters more. The share of tool posts with 0 votes was 2% for 20–30 November, 24% for 1–15 December and 63% for 16–30 December. The data cannot say why.

SummonInk, a set of reusable e-ink tokens, has 71 votes and 98 comments. The next post has 21 votes.

## One-offs
''')
for t in tools:
    if t['r']=='U': a(f"- [{t['n']}]({t['u']}): {t['w']}")
a('''
## Names and AI

Eight tools have a name that starts with “Mana”. Two are called Cauldron and two Burrow, and there are also an Arcana, an Arcana Vault, an Arcanum Vault and an MTG Vault.

The disclosures of 50 tools say that AI wrote most of the code, and those of another 35 say that it helped. Among the 50, 24 are repeats (48%), about the same as in the whole sub.

## Group by group

A dot means that the author’s post or the tool’s own site mentions the function. An empty cell means that neither does.
''')
for g in groups:
    ts=[t for t in tools if t['g']==g['k']]; a(f"### {g['n']}\n\n{g['h']}. {g['p']}\n")
    if g['f']:
        a('| Tool | Rating | '+' | '.join(l for l,_ in g['f'])+' |'); a('|---|---|'+':-:|'*len(g['f']))
        for t in ts: a(f"| [{t['n']}]({t['u']}) | {R[t['r']]} | "+' | '.join('●' if t['k'] in ks else '' for _,ks in g['f'])+' |')
        a('')
    for t in ts: a(f"- {t['n']}: {t['w']} {t['y']}")
    a('')
a('''## Method

The Reddit export has 121 posts by 103 authors. Seven are discussion or moderator posts, or an idea with no tool behind it. The other 114 present 105 separate tools, because some tools were posted more than once and one post held seven.

Three AI raters, all of them Claude, judged each tool: two Sonnet agents, and Claude Opus, which led the work. A tool counts as a repeat when another tool in the sub does the same main job for the same kind of user and the difference is only looks, polish, platform, price, how it was built or side features. Two votes out of three decided. One tool, 1000cards, got three different ratings and was settled by hand as doing the same job differently.

The agents also opened each tool’s site once, without signing in or installing anything. They saw 60 tools working. Another 42 showed only a landing, login, store or code page, and three posts gave no usable link.

## Limits

- All three raters agreed on 85 tools. If a repeat needed all three votes there would be 40 (38%), and if one vote were enough there would be 57 (54%).
- The lead rater counted 42 repeats and the two agents 54 each. The agents agreed with each other on 96% of tools and with the lead on 81% and 84%. They run the same model, so their agreement is weaker evidence than it looks.
- No person has checked the ratings.
- The function tables were made by the lead rater alone. A tool may do more than its post and site mention.
- Only tools from this sub were compared. Set against Moxfield, ManaBox or EDHREC, more of them would probably count as repeats.
- Votes and comments are a snapshot. Reddit does not show scores below 0. Deleted and removed posts are missing.
- Some groups have only two or three tools, so one rating changes their picture.''')
t='\n'.join(m).replace("'",'’'); open(out+'/analysis.md','w',encoding='utf-8').write(t+'\n'); print(len(t),len(tools))
