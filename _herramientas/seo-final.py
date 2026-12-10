# Último paso después de generar páginas (lo lanza regenerar.sh):
#  1) cada página usa la imagen para compartir de su sección (og-calendario, og-sueldo, og-paro, og-despido)
#  2) las calculadoras llevan el marcado WebApplication (Google sabe que son herramientas gratis)
import glob, html as H, json, os, re
import json as _json
# La autora, como la quiere Google para los artículos y guías (E-E-A-T): persona real, con su página y sus perfiles
AUTORA = _json.dumps({"@type": "Person", "name": "Tania de Azevedo", "url": "https://calculalotuyo.es/sobre-el-proyecto",
                      "jobTitle": "Desarrolladora web", "address": {"@type": "PostalAddress", "addressLocality": "Bilbao", "addressCountry": "ES"},
                      "sameAs": ["https://taniadeazevedo.es/", "https://www.instagram.com/calculalotuyo/"]}, ensure_ascii=False)
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

# ---- 1) Imagen de cada sección: la primera regla que encaja gana
SECCIONES = [
    ('og-calendario.png', r'^(dias-laborables|puentes-2027|calendario-laboral-2027.*|semana-santa-2027|dias-laborables-2027|trabajar-en-festivo)$'),
    ('og-sueldo.png', r'^(sueldo-neto|irpf|paga-extra-navidad-2026|sueldo-funcionario-2026|neto-a-bruto|sueldo-bruto-a-neto-2026|\d+-euros-brutos-en-netos|guia-sueldo-neto|guia-nomina)$'),
    ('og-paro.png', r'^(paro|guia-paro|tabla-paro-2026|paro-maximo-minimo-2026|cuanto-paro-me-corresponde|paro-con-\d+-euros)$'),
    ('og-despido.png', r'^(despido-improcedente|despido-objetivo|ere|guia-despido|guia-despido-disciplinario|tabla-indemnizacion-despido|indemnizacion-despido-\d+-anos)$'),
]
# ---- 2) Calculadoras (las 16 laborales y las 2 del calendario)
CALCULADORAS = ['despido-improcedente', 'despido-objetivo', 'ere', 'finiquito', 'paro', 'sueldo-neto', 'irpf', 'horas-extra',
                'pagas-extra', 'vacaciones', 'subida-ipc', 'cuota-autonomos', 'facturas', 'baja-medica', 'reduccion-jornada',
                'neto-a-bruto', 'dias-laborables', 'puentes-2027', 'jubilacion', 'obligado-a-declarar-renta', 'loteria-navidad-hacienda', 'subida-alquiler', 'jubilacion-flexible', 'coste-trabajador', 'sueldo-por-horas', 'calculadora-iva', 'consumo-radiador-electrico']

VERSION_OG = 2                                  # súbelo cuando cambien las imágenes para compartir (logo nuevo: 2, 21/10/2026)
cambiadas = 0
for f in glob.glob('*.html'):
    nombre = f[:-5]
    s = o = open(f, encoding='utf-8').read()
    img = next((i for i, patron in SECCIONES if re.match(patron, nombre)), 'og-image.png')
    s = re.sub(r'(https://calculalotuyo\.es/)og-[a-z]+\.png(?:\?v=\d+)?', rf'\g<1>{img}?v={VERSION_OG}', s)      # og:image y twitter:image (con ?v=: al cambiar la imagen, WhatsApp y las redes la vuelven a bajar)
    s = re.sub(r'logo-512\.png(?:\?v=\d+)?', f'logo-512.png?v={VERSION_OG}', s)   # logo de los datos para Google
    # Iconos que pide Google para los resultados (múltiplos de 48 px) y favicon.ico: se añaden tras el de 32 px si faltan
    if 'favicon-48.png' not in s:
        s = re.sub(r'(\n(\s*)<link rel="icon" type="image/png" sizes="32x32" href="(/?)favicon-32\.png[^"]*">)',
                   lambda m: m.group(1) + f'\n{m.group(2)}<link rel="icon" type="image/png" sizes="48x48" href="{m.group(3)}favicon-48.png">\n{m.group(2)}<link rel="icon" type="image/png" sizes="96x96" href="{m.group(3)}favicon-96.png">\n{m.group(2)}<link rel="icon" href="{m.group(3)}favicon.ico" sizes="any">', s, count=1)
    s = re.sub(r'(favicon\.svg|favicon-32\.png|favicon-48\.png|favicon-96\.png|favicon\.ico|apple-touch-icon\.png)(?:\?v=\d+)?"', rf'\1?v={VERSION_OG}"', s)   # el logo de la pestaña, del móvil y de la cabecera: que no se quede el antiguo guardado
    fuera = re.search(r'name="robots" content="[^"]*noindex', s)   # noindex para todos (el de solo Google no cuenta: esas páginas siguen en Bing)
    # Autora con nombre (28/10/2026, aprobado por Tania): firma visible y, para Google, una persona en vez de una organización
    if not fuera:
        s = s.replace('Por <a href="sobre-el-proyecto">CalculaLoTuyo</a>', 'Por <a href="sobre-el-proyecto">Tania de Azevedo</a>')            # guías
        s = re.sub(r'(<p class="hero-meta">.*?<a href="sobre-el-proyecto">)CalculaLoTuyo(</a>)', r'\1Tania de Azevedo\2', s, count=1, flags=re.S)   # «Revisado el… · ✍️»
        s = s.replace('<strong><a href="sobre-el-proyecto">CalculaLoTuyo</a></strong><br>Publicado', '<strong><a href="sobre-el-proyecto">Tania de Azevedo</a></strong><br>Publicado')   # artículos
        s = re.sub(r'"(author|founder)": \{\s*"@type": "Organization",\s*"name": "CalculaLoTuyo",\s*"url": "[^"]*"\s*\}', lambda m: f'"{m.group(1)}": ' + AUTORA, s)
    # AdSense: mientras Google revisa la web (24/10/2026), el código va en la cabecera de TODAS las páginas, como pide
    # Google para «conectar el sitio». Cuando aprueben la cuenta se puede volver a la carga al primer gesto
    # (más rápida) poniendo EN_CABECERA = False: entonces se quita y lo carga site.js.
    EN_CABECERA = True
    ADS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4853214655991551" crossorigin="anonymous"></script>'
    s = re.sub(r'\n\s*<script async src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js\?client=ca-pub-\d+" crossorigin="anonymous"></script>', '', s)
    if EN_CABECERA and not fuera and '</head>' in s:
        s = s.replace('</head>', '    ' + ADS + '\n</head>', 1)
    if 'name="robots"' not in s:                       # imágenes grandes en Google Discover y en las búsquedas
        s = s.replace('<meta name="viewport"', '<meta name="robots" content="max-image-preview:large">\n    <meta name="viewport"', 1)
    if nombre in CALCULADORAS and '"WebApplication"' not in s:
        titulo = H.unescape(re.search(r'<title>(.*?)</title>', s).group(1))
        desc = H.unescape(re.search(r'name="description" content="(.*?)"', s).group(1))
        ld = json.dumps({'@context': 'https://schema.org', '@type': 'WebApplication', 'name': titulo, 'url': f'https://calculalotuyo.es/{nombre}',
                         'description': desc, 'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Cualquiera (navegador web)',
                         'inLanguage': 'es-ES', 'isAccessibleForFree': True, 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR'},
                         'author': {'@type': 'Organization', 'name': 'CalculaLoTuyo', 'url': 'https://calculalotuyo.es/'}}, ensure_ascii=False, indent=1)
        s = s.replace('</head>', f'    <script type="application/ld+json">\n{ld}\n    </script>\n</head>', 1)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); cambiadas += 1
print('páginas actualizadas:', cambiadas)
