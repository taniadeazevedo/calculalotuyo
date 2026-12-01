# Crea el Word y el PDF de las «otras versiones» de un modelo (campo variantes de modelos.py). No necesita python-docx:
# copia el Word del modelo principal y le cambia el texto. El PDF lo hace Google Chrome.
# Uso (solo cuando cambie un texto): python3 _herramientas/modelos/gen-variantes.py
import os, re, sys, zipfile
from html import escape
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from modelos import MODELOS
DESC = os.path.join(AQUI, '..', '..', 'descargas')
HUECO = re.compile(r'(\[[^\]]+\])')                                          # lo que va entre corchetes, en amarillo

def trozos(t, negrita):                                                      # texto → «runs» de Word
    b = '<w:b/>' if negrita else '<w:b w:val="0"/>'
    return ''.join(f'<w:r><w:rPr>{b}{"<w:highlight w:val=" + chr(34) + "yellow" + chr(34) + "/>" if HUECO.fullmatch(x) else ""}</w:rPr><w:t xml:space="preserve">{escape(x)}</w:t></w:r>' for x in HUECO.split(t) if x)

def cuerpo_word(doc):
    out = ''
    for tipo, val in doc:
        if tipo in ('datos', 'firma'):
            for i, l in enumerate(val):
                out += f'<w:p>{"" if i == len(val) - 1 else "<w:pPr><w:spacing w:after=" + chr(34) + "0" + chr(34) + "/></w:pPr>"}{trozos(l, False)}</w:p>'
        else:
            out += f'<w:p>{"" if tipo == "titulo" else "<w:pPr><w:jc w:val=" + chr(34) + "both" + chr(34) + "/></w:pPr>"}{trozos(val, tipo == "titulo")}</w:p>'
    return out

def word(base, doc, titulo, ruta):
    with zipfile.ZipFile(base) as z, zipfile.ZipFile(ruta, 'w', zipfile.ZIP_DEFLATED) as n:
        for i in z.infolist():
            d = z.read(i.filename)
            if i.filename == 'word/document.xml':
                s = d.decode('utf-8'); ini = s.index('<w:body>') + 8; fin = s.rindex('<w:sectPr')
                d = (s[:ini] + cuerpo_word(doc) + s[fin:]).encode('utf-8')
            if i.filename == 'docProps/core.xml':
                d = re.sub(r'<dc:title>.*?</dc:title>', f'<dc:title>{escape(titulo)}</dc:title>', d.decode('utf-8')).encode('utf-8')
            n.writestr(i, d)

if __name__ == '__main__':
    # las funciones del PDF, de gen-modelos.py, sin ejecutar lo que genera las páginas
    src = open(os.path.join(AQUI, 'gen-modelos.py'), encoding='utf-8').read().split('# ================================================================ Páginas')[0]
    g = {'__file__': os.path.join(AQUI, 'gen-modelos.py')}; exec(compile(src, 'gen-modelos', 'exec'), g)
    for m in MODELOS:
        for slug, nombre, _, doc in m.get('variantes', []):
            if doc is None: continue                                         # la crea otro script (gen-nomina-oficial.py)
            t = f'{m["corto"]}: {nombre.lower()}'
            word(os.path.join(DESC, m['slug'] + '.docx'), doc, t, os.path.join(DESC, slug + '.docx'))
            g['crear_pdf']({'slug': slug, 'corto': t, 'doc': doc}, os.path.abspath(os.path.join(DESC, slug + '.pdf')))
            print(slug)
