import re
t=open('build/themes.html',encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a[:70],t.count(a)); t=t.replace(a,b)
t=re.sub(r'<nav class="sw".*?</nav>\n?','',t,flags=re.S)
t='\n'.join(l for l in t.split('\n') if not re.match(r'(:root)?\[data-look=riso\]|\.sw[ {]',l))
r("document.querySelectorAll('.sw button').forEach((b)=>b.setAttribute('aria-pressed',b.dataset.lookTo===l));",'')
t=re.sub(r"\ndocument\.querySelectorAll\('\.sw button'\)\.forEach\(\(b\)=>b\.addEventListener[^\n]*",'',t)
r("dress(location.hash==='#card'?'card':'riso');","dress('card');"); r('data-look="riso"','data-look="card"')
r('<title>Infographic theme previews</title>','<title>r/MTGtools overlap</title>')
t=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="description" content="How much the 105 tools posted on r/MTGtools repeat each other: an interactive infographic.">',t)
r('family=Anton&family=Work+Sans:wght@400;500;600;700&family=Grenze','family=Grenze')
# one place to change the fonts
t=re.sub(r"/\* Uses the reader's own.*?\*/\n@font-face\{[^}]*\}\n",'',t,flags=re.S)
r('font-family:"Card title","Beleren2016","Beleren 2016","Beleren","Beleren Bold",Grenze,Georgia,serif;','font-family:var(--title-font);')
r('font-family:Ruda,Verdana,sans-serif}','font-family:var(--text-font)}')
i=t.index('<style>'); t=t[:i]+'''<style>
/* ===== FONTS: change them here =====
   The browser uses the first font in each list that it can find.
   Names with spaces need quotation marks. Keep the commas and the final semicolon. */
:root{
  --title-font: "Beleren", "Beleren2016", "Beleren Bold", "Installed Beleren", "Grenze", Georgia, serif;
  --text-font: "Ruda", Verdana, sans-serif;
}
/* Finds a copy of Beleren installed on the visitor's own computer. The font itself is not in this file. */
@font-face{font-family:"Installed Beleren";font-weight:700;src:local("Beleren2016-Bold"),local("Beleren2016 Bold"),local("Beleren-Bold"),local("Beleren Bold"),local("Beleren")}
</style>
'''+t[i:]
open('build/index.html','w',encoding='utf-8').write(t); print(len(t),'riso' in t.split('<script>')[0],t.count('<nav'))
