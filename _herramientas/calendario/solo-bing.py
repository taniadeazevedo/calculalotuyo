# Calendarios de ciudades: fuera de Google, dentro de Bing (10/12/2026).
# Por qué: desde el 25/10/2026 Google casi no enseña la web (de ~300 impresiones al día a 0–2) justo después de
# publicar muchas páginas de plantilla. 52 calendarios de ciudades casi iguales entre sí son un tercio de la web
# que ve Google. En Bing, en cambio, traen visitas, así que solo se le dice a Google que no los cuente:
#   · <meta name="googlebot" content="noindex, follow">  → solo lo lee Google; Bing lo ignora y los sigue mostrando
#   · fuera del sitemap (a Bing se le avisa con IndexNow)
# Siguen indexables en Google: el calendario de España y los 19 de comunidades.
# PARA DESHACERLO: quitar la línea de este script en regenerar.sh y lanzar regenerar.sh.
# Uso: python3 _herramientas/calendario/solo-bing.py   (regenerar.sh lo lanza después de la poda, antes de sitemap-calendarios)
import glob, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))      # carpeta raíz de la web
META = '<meta name="googlebot" content="noindex, follow">'
COMUNIDADES = {'andalucia', 'aragon', 'asturias', 'baleares', 'canarias', 'cantabria', 'castilla-la-mancha',
               'castilla-y-leon', 'cataluna', 'ceuta', 'extremadura', 'galicia', 'la-rioja', 'madrid', 'melilla',
               'murcia', 'navarra', 'pais-vasco', 'valencia'}

sm = open('sitemap.xml', encoding='utf-8').read(); n = 0
for f in sorted(glob.glob('calendario-laboral-2027-*.html')):
    slug = f[:-5]
    if slug.replace('calendario-laboral-2027-', '') in COMUNIDADES: continue           # las comunidades se quedan en Google
    s = open(f, encoding='utf-8').read()
    if META not in s:
        s = s.replace('<meta name="viewport"', META + '\n    <meta name="viewport"', 1)  # la etiqueta solo para Google
        open(f, 'w', encoding='utf-8').write(s)
    sm = re.sub(rf'\s*<url><loc>https://calculalotuyo\.es/{re.escape(slug)}</loc>.*?</url>', '', sm)   # fuera del sitemap
    n += 1
open('sitemap.xml', 'w', encoding='utf-8').write(sm)
print(f'solo Bing: {n} calendarios de ciudades · sitemap: {sm.count("<loc>")} URLs')
