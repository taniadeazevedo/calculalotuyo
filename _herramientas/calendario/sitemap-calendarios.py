# Mete en el sitemap los calendarios de ciudades y comunidades que sean indexables y falten (30/11/2026).
# Uso: python3 _herramientas/calendario/sitemap-calendarios.py   (regenerar.sh lo lanza después de la poda)
import glob, os
from datetime import date
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))      # carpeta raíz de la web
s = open('sitemap.xml', encoding='utf-8').read(); n = 0
for f in sorted(glob.glob('calendario-laboral-2027-*.html')):
    slug = f[:-5]
    if 'noindex' in open(f, encoding='utf-8').read() or f'/{slug}<' in s: continue   # no indexable, o ya está
    s = s.replace('</urlset>', f'    <url><loc>https://calculalotuyo.es/{slug}</loc><lastmod>{date.today()}</lastmod><priority>0.8</priority></url>\n</urlset>'); n += 1
open('sitemap.xml', 'w', encoding='utf-8').write(s)
print(f'calendarios añadidos al sitemap: {n} · total {s.count("<loc>")} URLs')
