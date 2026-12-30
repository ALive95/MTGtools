import json,re
t=open('template.html',encoding='utf-8').read(); page=open('build/base.html',encoding='utf-8').read()
data=re.search(r'const DATA=(.*?);\nconst \$',page,re.S).group(1)
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:60],t.count(a)); t=t.replace(a,b)
r('<title>MTG tools overlap</title>','<title>Infographic theme previews</title>')
t=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="claude:search" content="Two design previews of an interactive infographic about how much Magic: The Gathering tools on r/MTGtools repeat each other. Buttons at the top switch the same page between a risograph print look in pink, blue and yellow and a 1990s fantasy trading card look with parchment panels.">',t)
r('family=Archivo:wght@400;500;600;800&display=swap','family=Anton&family=Work+Sans:wght@400;500;600;700&family=Grenze:wght@600;700&family=Ruda:wght@400;600;700&display=swap')
r('<html lang="en">','<html lang="en" data-look="riso">')
r('</style></head><body>','</style><style>\n'+open('themes.css',encoding='utf-8').read()+'</style></head><body>\n<nav class="sw" aria-label="Theme"><button data-look-to="riso" aria-pressed="true">Risograph print</button><button data-look-to="card" aria-pressed="false">Fantasy card</button></nav>')
r('<div class="t"><h1>','<div class="top"><div><h1>'); 
r('which tools come closest.</p></div>','which tools come closest.</p></div><div class="pic" id="pic" aria-hidden="true"></div></div>')
r('<section class="soft"><div class="two">','<section class="soft two-band"><div class="two">')
r("const inG=","""const shape={D:'<rect x="26" y="34" width="42" height="58" rx="3" fill="var(--k1)"/><rect x="36" y="46" width="42" height="58" rx="3" fill="var(--k2)" style="mix-blend-mode:multiply"/>',V:'<rect x="29" y="38" width="46" height="64" rx="3" fill="var(--k1)"/><path d="M29 102V38h46z" fill="var(--k2)"/>',U:'<path d="M52 34l9 24 26 1-20 16 7 25-22-14-22 14 7-25-20-16 26-1z" fill="var(--k1)"/>'};
const K={riso:{D:['#ff4fa3','#ffe01f'],V:['#1b7fc7','#f8f5ee'],U:['#1f2a6b','#1f2a6b']},card:{D:['#7d1b18','#d9574b'],V:['#174377','#7fb2ea'],U:['#8a5c0c','#8a5c0c']}};
const look=()=>document.documentElement.dataset.look;
const big=(r)=>{const L=look(),[a,b]=K[L][r],s=`style="--k1:${a};--k2:${b}"`;return L==='riso'
?`<svg viewBox="0 0 104 146" ${s}><rect width="104" height="146" rx="6" fill="var(--${r})"/><defs><pattern id="h${r}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="3.5" cy="3.5" r="1.9" fill="#f8f5ee"/></pattern></defs><rect y="${r==='V'?0:92}" width="104" height="54" fill="url(#h${r})"/></svg>`
:`<svg viewBox="0 0 104 146" ${s}><rect width="104" height="146" rx="7" fill="#0f0805"/><rect x="5" y="5" width="94" height="136" rx="4" fill="var(--${r})"/><rect x="5" y="5" width="94" height="136" rx="4" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="1.5"/><rect x="11" y="10" width="54" height="7" rx="2" fill="#fff3d6" opacity=".9"/><rect x="11" y="22" width="82" height="66" fill="#f2cf88" stroke="#0f0805" stroke-width="2"/><g transform="translate(9 -6) scale(.82)">${shape[r]}</g><rect x="11" y="94" width="82" height="39" fill="#f1e2ba" stroke="#0f0805" stroke-width="2"/><path d="M17 104h66M17 112h70M17 120h48" stroke="#7a5b3a" stroke-width="2.4"/></svg>`;};
const inG=""")
r("$('#info').classList.toggle('has',!!s);","$('#info').className=s?'has r'+s.r:'';")
r("""`<div class="tag"><i class="card ${s.r}" aria-hidden="true"></i>${R[s.r]}</div><h3>${esc(s.n)}</h3><p class="m">""","""`<h3>${esc(s.n)}</h3><div class="tag"><i class="card ${s.r}" aria-hidden="true"></i>${R[s.r]}</div><div class="box"><p class="m">""")
r("""rel="noopener">Read the post on Reddit</a>`""","""rel="noopener">Read the post on Reddit</a></div>`""")
r("""`<h3>Details</h3><p>Tap""","""`<h3>Details</h3><div class="box"><p>Tap""")
r("${pick(['podkins','moxen','redactit','manabrew'])}`;","${pick(['podkins','moxen','redactit','manabrew'])}</div>`;")
r("info();group();paint();\n}","""const dress=(l)=>{document.documentElement.dataset.look=l;document.querySelectorAll('.sw button').forEach((b)=>b.setAttribute('aria-pressed',b.dataset.lookTo===l));$('#pic').innerHTML=['V','U','D'].map(big).join('');info();};
document.querySelectorAll('.sw button').forEach((b)=>b.addEventListener('click',()=>{dress(b.dataset.lookTo);history.replaceState(null,'','#'+b.dataset.lookTo);}));
dress(location.hash==='#card'?'card':'riso');group();paint();
}""")
r("const m=q?T.filter","const m=q?T.filter")
t=t.replace("if(q)$('#info .body').innerHTML=m.length?`<p>","if(q)$('#info .body').innerHTML=m.length?`<div class=\"box\"><p>").replace("chart.</p>':''}`:'<p>Nothing matches that. Try a shorter word.</p>'","chart.</p>':''}</div>`:'<div class=\"box\"><p>Nothing matches that. Try a shorter word.</p></div>'")
t=t.replace('/*DATA*/',data); open('build/themes.html','w',encoding='utf-8').write(t); print(len(t))
