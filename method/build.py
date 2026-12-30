"""Rebuilds the page and the tables from the raw ratings. Needs Python 3 with numpy and scipy.
Run it from this folder:  python build.py
The new page goes to build/index.html, so the index.html you may have edited is left alone.
Texts are in notes.py, function tables in groups.py, colours and fonts in themes.css and make_standalone.py."""
import os,subprocess,sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); os.makedirs('build/data',exist_ok=True)
for c in (['make_page.py'],['make_themes.py'],['make_standalone.py'],['export.py','build']): subprocess.run([sys.executable,'-X','utf8',*c],check=True)
