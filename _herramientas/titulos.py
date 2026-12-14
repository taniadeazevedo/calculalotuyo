# Títulos, descripciones y preguntas pensados para cómo busca la gente (según Search Console, 22/10/2026):
# «calcular…», «calculadora…», con la cifra que responde en la descripción, para que se haga clic.
# Se lanza después de generar las páginas (regenerar.sh) y se puede repetir sin duplicar nada.
# Las cifras son de 2026: revisar en enero junto con las demás. Uso: python3 _herramientas/titulos.py
import json, os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))   # carpeta raíz de la web
FLECHA = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9l6 6 6-6"/></svg>'
limpio = lambda t: re.sub(r'<[^>]+>', '', t)

# Página → (título, descripción). Títulos de 60 caracteres como mucho; descripciones de 160.
TITULOS = {
    'guia-paro': ('Paro 2026: cuánto cobras, cuánto dura y requisitos',
                  'Cobras el 70 % de tu base los 6 primeros meses y el 60 % después (máximo 1.225 € sin hijos). Cuánto dura según lo cotizado y cómo pedirlo.'),
    'despido-objetivo': ('Despido objetivo 2026: calcula tu indemnización (20 días)',
                         '20 días por año trabajado, máximo 12 mensualidades. Con 2.000 € al mes y 10 años, unos 15.342 €. Calcula la tuya gratis en 1 minuto.'),
    'puentes-2027': ('Puentes 2027: los mejores de tu comunidad autónoma',
                     'Qué días pedir en 2027 para encadenar más días libres en tu comunidad, con los festivos oficiales del BOE. Elige tu comunidad y míralo en el calendario.'),
    'guias': ('Guías laborales 2026 en lenguaje claro: despido, paro…',
              '17 guías laborales de 2026 explicadas fácil: despido, finiquito, paro, nómina, baja médica, permisos, contratos, jornada y autónomos.'),
    'facturas': ('Calcular factura de autónomo 2026: IVA y retención IRPF',
                 'Calcula tu factura de autónomo: base, 21 % de IVA y 15 % de IRPF (7 % los primeros años). Con 1.000 € de base cobras 1.060 €. Gratis.'),
    'cuota-autonomos': ('Calcular cuota de autónomos 2026 según tus ingresos',
                        'Tu cuota de autónomos 2026 según lo que ganas: de 205,88 € a 607,35 € al mes, o 88,64 € con tarifa plana. Con 1.500 € netos al mes, 302,65 €.'),
    'pagas-extra': ('Calcular paga extra 2026: verano y Navidad',
                    'Calcula tu paga extra de verano o de Navidad 2026 y la parte que llevas generada si no has trabajado todo el periodo. En 14, 15 o 16 pagas.'),
    'irpf': ('Calcular IRPF 2026 y 2027: calculadora de retención',   # lo más buscado de la web (Search Console, 23/10/2026); 2027 desde el 10/12/2026
             'Calculadora de IRPF 2026 con el algoritmo de Hacienda y 2027 provisional, según el BOE. Con 30.000 € brutos, un 16,42 % en 2026. Con hijos y tabla por sueldo.'),
    'sueldo-neto': ('Calculadora sueldo neto 2026 y 2027: de bruto a neto',
                    'Tu sueldo neto a partir del bruto: 2026 con el algoritmo oficial y 2027 provisional, según el BOE. IRPF, Seguridad Social, 12 o 14 pagas e hijos.'),
    'iprem-2026': ('IPREM 2026 y 2027: 600 € al mes, tabla y para qué sirve',   # Bing 10/12/2026: 590 apariciones en posición 6 y solo 2 clics
                   'El IPREM está en 600 € al mes: 20 € al día, 7.200 € al año y 8.400 € con pagas extra. Qué pasa en 2027 y para qué sirve: paro, subsidios y ayudas.'),
    'guia-despido-disciplinario': ('Despido disciplinario 2026: ¿tiene paro? Causas y plazos',   # Trends 05/11/2026: «despido disciplinario tiene paro» +300 %
                                   'Sí, el despido disciplinario da derecho a paro si has cotizado 360 días. Causas, carta, audiencia previa, 20 días para reclamar y si hay indemnización.'),
    'vacaciones': ('Calculadora de vacaciones 2026: días que te corresponden',
                   'Calcula cuántos días de vacaciones te corresponden: 30 naturales al año, 2,5 por mes trabajado. Cuántos te quedan y cuánto valen en dinero.'),
}
# Página → preguntas nuevas (con las palabras de las búsquedas): van las primeras del acordeón y del marcado para Google
FAQS = {
    'facturas': [('¿Cómo se calcula una factura de autónomo?', 'Sobre el importe de tu trabajo (la base) se suma el <strong>21 % de IVA</strong> y, si el cliente es una empresa o un autónomo, se resta la <strong>retención de IRPF</strong> (15 %, o 7 % los tres primeros años). Con 1.000 € de base: 1.000 + 210 − 150 = <strong>1.060 €</strong> a cobrar.')],
    'cuota-autonomos': [('¿Cómo se calcula la cuota de autónomos en 2026?', 'Según tus <strong>rendimientos netos al mes</strong> (ingresos menos gastos, con un 7 % más de gastos si eres persona física), que te colocan en un tramo con una base mínima. La cuota es el <strong>31,5 %</strong> de esa base. Con 1.500 € netos al mes, la base es de 960,78 € y la cuota, <strong>302,65 €</strong>.')],
    'pagas-extra': [('¿Cómo se calcula la paga extra de verano?', 'Normalmente equivale a <strong>un mes de salario base</strong> (lo fija tu convenio) y se genera de enero a junio. Si no has trabajado esos 6 meses, cobras la parte proporcional: con 3 meses trabajados, <strong>la mitad</strong>.')],
    'vacaciones': [('¿Cómo se pagan las vacaciones no disfrutadas?', 'Solo se pueden cobrar <strong>al terminar el contrato</strong>, en el finiquito: días pendientes × tu <strong>salario diario</strong> (sueldo bruto anual con pagas extra ÷ 365). Con 2.000 € al mes en 14 pagas y 10 días pendientes: 28.000 ÷ 365 × 10 = <strong>767 €</strong> brutos.'),
                   ('¿Me pueden pagar las vacaciones en vez de disfrutarlas?', '<strong>No</strong> mientras sigues en la empresa: las vacaciones no se pueden cambiar por dinero (art. 38 del Estatuto). Solo se pagan las que te quedan cuando se acaba el contrato.'),
                   ('¿Cuántos días de vacaciones me corresponden si llevo 6 meses trabajando?', '<strong>15 días naturales</strong>. Las vacaciones se generan a razón de <strong>2,5 días por mes trabajado</strong> (30 al año), salvo que tu convenio dé más.')],
    'irpf': [
        ('¿Cuánto me retienen de IRPF en 2027?', 'Desde el 1 de enero de 2027 la retención <strong>baja para sueldos de menos de 23.171,89 € al año</strong>: la cuota se rebaja hasta 1.033,58 € (<a href="https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24120" target="_blank" rel="noopener">Real Decreto-ley 38/2026</a>). Con el salario mínimo de 2027, <strong>18.004 € al año, ya no te retienen nada</strong>; con 20.000 €, la retención pasa del 8,86 % al 7,03 % (sin hijos). Por encima de 23.172 € casi no cambia. Son cifras <strong>provisionales</strong>: aplicamos el texto del BOE, a falta de comprobarlo con el algoritmo de 2027 de la Agencia Tributaria.'),
        ('¿Cuáles son los tramos del IRPF en 2026?', 'En la nómina van del <strong>19 %</strong> (hasta 12.450 €) al <strong>47 %</strong> (más de 300.000 €), y cada tramo solo grava su parte del sueldo. Tienes la tabla completa y un ejemplo en <a href="tramos-irpf-2026">tramos del IRPF 2026</a>.'),
        ('¿Cómo se calcula el IRPF de la nómina?', 'Hacienda parte de tu <strong>sueldo bruto anual</strong> y le resta las cotizaciones a la Seguridad Social, <strong>2.000 € de gastos</strong> y, con sueldos bajos, una reducción por rendimientos del trabajo. A lo que queda le aplica la escala del IRPF y le descuenta la parte que corresponde a tu <strong>mínimo personal (5.550 €)</strong> y al de tus hijos. Ese impuesto dividido entre tu bruto es el <strong>porcentaje de retención</strong> de cada nómina.'),
        ('¿Esta calculadora de IRPF es la misma que la de Hacienda?', 'Usa el <strong>algoritmo oficial de retenciones de 2026</strong> que publica la Agencia Tributaria, el mismo que aplican las empresas en la nómina. Hacienda también tiene su simulador; aquí lo calculas en un minuto y con menos datos.'),
        ('¿Cómo calcular el IRPF si tengo hijos?', 'Cada hijo menor de 25 años que vive contigo aumenta el mínimo que no paga impuestos (<strong>2.400 € el primero, 2.700 € el segundo, 4.000 € el tercero y 4.500 € a partir del cuarto</strong>, la mitad si lo compartís los dos progenitores), así que te retienen menos. Indícalo en la calculadora.'),
        ('¿Vale para el País Vasco y Navarra?', '<strong>No.</strong> El País Vasco y Navarra tienen sus propias tablas de retención, que publican sus haciendas forales. Esta calculadora sigue las de la Agencia Tributaria, que se aplican en el resto de España.'),
    ],
    'sueldo-neto': [('¿Cuánto cobraré neto en 2027?', 'Con <strong>30.000 € brutos, casi lo mismo que en 2026</strong> (unos 3 € menos al año, porque la cotización del MEI sube del 0,15 % al 0,17 %). Con <strong>20.000 €, unos 362 € más al año</strong> por la rebaja de la retención. Y con el salario mínimo de 2027 (18.004 €) <strong>no te retienen IRPF</strong>: unos 16.830 € netos al año, 1.202 € de media en cada una de las 14 pagas. Son cifras <strong>provisionales</strong>, a falta de comprobarlas con el algoritmo de 2027 de la Agencia Tributaria.')],
    'finiquito': [('¿Cómo se calculan las vacaciones pendientes en el finiquito?', 'Se cuentan <strong>2,5 días por mes trabajado</strong> en el año, se restan los que ya has disfrutado y se pagan al <strong>salario diario</strong> (sueldo bruto anual con pagas extra ÷ 365). Con 28.000 € al año y 10 días pendientes, unos <strong>767 €</strong> brutos.'),
                  ('¿Las vacaciones no disfrutadas pagan IRPF?', '<strong>Sí</strong>: son salario, así que en el finiquito llevan retención de IRPF y Seguridad Social, a diferencia de la indemnización por despido.')],
    'despido-objetivo': [('¿Qué es un despido objetivo?', 'Es el despido por una causa que <strong>no depende de tu conducta</strong>: económica, técnica, organizativa o de producción, o por ineptitud o falta de adaptación al puesto (art. 52 del Estatuto). La empresa te tiene que dar una carta, <strong>15 días de preaviso</strong> y 20 días de sueldo por año trabajado. Da derecho a paro.'),
                         ('¿Qué tipos de despido hay?', '<strong>Disciplinario</strong> (por tu conducta: sin indemnización si es procedente), <strong>objetivo</strong> (20 días por año), <strong>colectivo o ERE</strong> (20 días por año como mínimo) y, si cualquiera de ellos no está justificado, <strong>improcedente</strong> (33 días por año). Todos dan derecho a paro.'),
                         ('¿Cuánto me corresponde por despido objetivo con 10 años?', '<strong>20 días de sueldo por año</strong>: 200 días en total. Con 2.000 € brutos al mes en 14 pagas, unos <strong>15.342 €</strong>.')],
}

def cabecera(s, titulo, desc):
    """Cambia el título y la descripción en todos los sitios donde salen (pestaña, Google, WhatsApp y marcado)."""
    s = re.sub(r'<title>.*?</title>', f'<title>{titulo}</title>', s, count=1)
    for prop in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(rf'(<meta {prop} content=")[^"]*', rf'\g<1>{titulo}', s, count=1)
    for prop in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        s = re.sub(rf'(<meta {prop} content=")[^"]*', rf'\g<1>{desc}', s, count=1)
    return re.sub(r'("@type": "WebApplication",\s*"name": ")[^"]*(",\s*"url": "[^"]*",\s*"description": ")[^"]*', rf'\g<1>{titulo}\g<2>{desc}', s, count=1)

def poner_faqs(s, faqs):
    for q, a in reversed(faqs):                                                    # al revés: cada una se pone delante, así quedan en el orden de la lista
        if q in s or '<div class="faq-item">' not in s: continue                 # página sin preguntas: no se inventa la sección
        item = f'<div class="faq-item"><button class="faq-q"><span>{q}</span>{FLECHA}</button><div class="faq-a"><p>{a}</p></div></div>\n'
        i = s.index('<div class="faq-item">')                                      # delante de la primera pregunta que ya hay
        s = s[:i] + item + s[i:]
        if '"mainEntity": [' in s:
            ld = json.dumps({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': limpio(a)}}, ensure_ascii=False)
            s = s.replace('"mainEntity": [', '"mainEntity": [\n  ' + ld + ',', 1)
    return s

cambiadas = 0
for pag in sorted(set(TITULOS) | set(FAQS)):
    f = f'{pag}.html'
    s = o = open(f, encoding='utf-8').read()
    if pag in TITULOS:
        t, d = TITULOS[pag]
        assert len(t) <= 60 and len(d) <= 160, (pag, len(t), len(d))
        s = cabecera(s, t, d)
    s = poner_faqs(s, FAQS.get(pag, []))
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); cambiadas += 1
print('títulos y preguntas actualizados en', cambiadas, 'páginas')
