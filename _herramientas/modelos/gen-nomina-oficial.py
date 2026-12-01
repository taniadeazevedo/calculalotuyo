# Crea «plantilla-nomina-modelo-oficial» (Excel con fórmulas y PDF en blanco): el recibo individual de salarios del Ministerio
# (Orden ESS/2098/2014, BOE-A-2014-11637) con los tipos de 2026 (Orden PJC/297/2026, BOE-A-2026-7296).
# No necesita openpyxl: escribe el .xlsx a mano (es un zip con archivos XML) y guarda también el resultado de cada fórmula,
# para que se vea en el móvil y en las vistas previas sin abrir Excel.
# Cada enero: cambiar TIPOS y BASE_MAX.   Uso: python3 _herramientas/modelos/gen-nomina-oficial.py
import os, re, subprocess, tempfile, zipfile
from html import escape
AQUI = os.path.dirname(os.path.abspath(__file__)); DESC = os.path.abspath(os.path.join(AQUI, '..', '..', 'descargas'))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
BASE_MAX = 5101.20
# (concepto, celda del trabajador, celda de la empresa, tipo trabajador, tipo empresa)
TIPOS = [('Contingencias comunes', .047, .236), ('MEI', .0015, .0075), ('Desempleo, indefinido', .0155, .055), ('Desempleo, temporal', .016, .067),
         ('Formación profesional', .001, .006), ('Fondo de Garantía Salarial (FOGASA)', None, .002), ('Horas extraordinarias (normales)', .047, .236)]

# ---------------------------------------------------------------- contenido: {hoja: {celda: (valor o '=fórmula', estilo)}}
# Estilos: 0 normal · 1 título · 2 cabecera · 3 euros · 4 euros editable (amarillo) · 5 % editable · 6 % · 7 texto editable · 8 negrita · 9 euros negrita · 10 nota · 11 entero editable
A, N, filasA = {}, {}, 16
A['A1'] = ('Ajustes de la nómina', 1); A['A2'] = ('Cambia solo las celdas amarillas. El resto se calcula solo en la hoja «Nómina».', 10)
for f, (k, v, st) in enumerate([('Tipo de contrato (Indefinido o Temporal)', 'Indefinido', 7), ('¿Pagas extra prorrateadas cada mes? (SI o NO)', 'NO', 7),
                                ('Pagas extra al año', 2, 11), ('Retención de IRPF', .12, 5), ('AT y EP, a cargo de la empresa (según la actividad)', .015, 5)], 4):
    A[f'A{f}'] = (k, 0); A[f'B{f}'] = (v, st)
A['A10'] = ('Tipos de cotización de 2026', 2); A['B10'] = ('Trabajador', 2); A['C10'] = ('Empresa', 2)
for f, (k, t, e) in enumerate(TIPOS, 11):
    A[f'A{f}'] = (k, 0)
    if t is not None: A[f'B{f}'] = (t, 6)
    A[f'C{f}'] = (e, 6)
A['A18'] = ('Base máxima de cotización al mes', 0); A['B18'] = (BASE_MAX, 3)
A['A20'] = ('Fuente: Orden PJC/297/2026 (BOE-A-2026-7296). Los tipos cambian cada año.', 10)
TEMP = 'UPPER(Ajustes!B4)="TEMPORAL"'

r = 1
def pon(f, c, v, st=0): N[f'{c}{f}'] = (v, st)
pon(1, 'A', 'RECIBO INDIVIDUAL JUSTIFICATIVO DEL PAGO DE SALARIOS', 1)
for f, (a, b) in enumerate([('Empresa', 'Trabajador'), ('Domicilio', 'NIF'), ('CIF', 'Núm. afil. Seguridad Social'), ('CCC', 'Grupo profesional'), ('Periodo de liquidación', 'Grupo de cotización'), ('Total días', '')], 3):
    pon(f, 'A', a, 8); pon(f, 'B', '', 7)
    if b: pon(f, 'C', b, 8); pon(f, 'D', '', 7)
def cab(f, t, b='', c='', d=''):
    for col, x in zip('ABCD', (t, b, c, d)): pon(f, col, x, 2)
cab(10, 'I. DEVENGOS', '', 'Importe', 'Totales')
pon(11, 'A', '1. Percepciones salariales', 8)
DEV = [(12, 'Salario base', 1500), (13, 'Complementos salariales', 0), (14, 'Horas extraordinarias', 0), (15, 'Horas complementarias (tiempo parcial)', 0),
       (16, 'Gratificaciones extraordinarias (pagas extra)', 0), (17, 'Salario en especie', 0)]
for f, k, v in DEV: pon(f, 'A', '   ' + k); pon(f, 'C', v, 4)
pon(18, 'A', '2. Percepciones no salariales', 8)
for f, k in [(19, 'Indemnizaciones o suplidos'), (20, 'Prestaciones e indemnizaciones de la Seguridad Social'), (21, 'Indemnizaciones por traslados, suspensiones o despidos'), (22, 'Otras percepciones no salariales')]:
    pon(f, 'A', '   ' + k); pon(f, 'C', 0, 4)
pon(23, 'A', 'A. TOTAL DEVENGADO', 8); pon(23, 'D', '=SUM(C12:C17)+SUM(C19:C22)', 9)
cab(25, 'II. DEDUCCIONES', '%', 'Importe', 'Totales')
pon(26, 'A', '1. Aportación del trabajador a la Seguridad Social', 8)
for f, k, tipo, base in [(27, 'Contingencias comunes', '=Ajustes!B11', 'C48'), (28, 'Mecanismo de Equidad Intergeneracional (MEI)', '=Ajustes!B12', 'C48'),
                         (29, 'Desempleo', f'=IF({TEMP},Ajustes!B14,Ajustes!B13)', 'C51'), (30, 'Formación profesional', '=Ajustes!B15', 'C51'), (31, 'Horas extraordinarias', '=Ajustes!B17', 'C55')]:
    pon(f, 'A', '   ' + k); pon(f, 'B', tipo, 6); pon(f, 'C', f'=ROUND({base}*B{f},2)', 3)
pon(32, 'A', '   Total aportaciones', 8); pon(32, 'D', '=SUM(C27:C31)', 9)
pon(33, 'A', '2. Impuesto sobre la renta (IRPF)'); pon(33, 'B', '=Ajustes!B7', 6); pon(33, 'D', '=ROUND(C56*B33,2)', 3)
pon(34, 'A', '3. Anticipos'); pon(34, 'D', 0, 4)
pon(35, 'A', '4. Valor de los productos recibidos en especie'); pon(35, 'D', '=C17', 3)
pon(36, 'A', '5. Otras deducciones'); pon(36, 'D', 0, 4)
pon(37, 'A', 'B. TOTAL A DEDUCIR', 8); pon(37, 'D', '=D32+D33+D34+D35+D36', 9)
pon(39, 'A', 'LÍQUIDO TOTAL A PERCIBIR (A − B)', 1); pon(39, 'D', '=D23-D37', 12)
pon(41, 'A', 'Firma y sello de la empresa', 8); pon(41, 'C', 'Recibí', 8)
cab(44, 'BASES Y APORTACIÓN DE LA EMPRESA', 'Tipo', 'Base', 'Empresa')
pon(45, 'A', '1. Contingencias comunes', 8)
pon(46, 'A', '   Importe remuneración mensual'); pon(46, 'C', '=C12+C13+C15+C17', 3)
pon(47, 'A', '   Importe prorrata pagas extraordinarias'); pon(47, 'C', '=IF(UPPER(Ajustes!B5)="SI",C16,(C12+C13)*Ajustes!B6/12)', 3)
pon(48, 'A', '   Total contingencias comunes'); pon(48, 'B', '=Ajustes!C11', 6); pon(48, 'C', '=MIN(C46+C47,Ajustes!B18)', 3); pon(48, 'D', '=ROUND(C48*B48,2)', 3)
pon(49, 'A', '   MEI'); pon(49, 'B', '=Ajustes!C12', 6); pon(49, 'C', '=C48', 3); pon(49, 'D', '=ROUND(C49*B49,2)', 3)
pon(50, 'A', '2. Contingencias profesionales y recaudación conjunta', 8)
for f, k, t in [(51, 'AT y EP', '=Ajustes!B8'), (52, 'Desempleo', f'=IF({TEMP},Ajustes!C14,Ajustes!C13)'), (53, 'Formación profesional', '=Ajustes!C15'), (54, 'Fondo de Garantía Salarial', '=Ajustes!C16')]:
    pon(f, 'A', '   ' + k); pon(f, 'B', t, 6); pon(f, 'C', '=MIN(C46+C47+C14,Ajustes!B18)' if f == 51 else '=C51', 3); pon(f, 'D', f'=ROUND(C{f}*B{f},2)', 3)
pon(55, 'A', '3. Cotización adicional horas extraordinarias'); pon(55, 'B', '=Ajustes!C17', 6); pon(55, 'C', '=C14', 3); pon(55, 'D', '=ROUND(C55*B55,2)', 3)
pon(56, 'A', '4. Base sujeta a retención del IRPF'); pon(56, 'C', '=SUM(C12:C17)+C20', 3)
pon(57, 'A', 'Total aportación de la empresa', 8); pon(57, 'D', '=D48+D49+SUM(D51:D55)', 9)
pon(59, 'A', 'Plantilla orientativa de calculalotuyo.es. No calcula bajas, embargos, atrasos, horas extra por fuerza mayor ni la cuota de solidaridad.', 10)
HOJAS = {'Nómina': N, 'Ajustes': A}

# ---------------------------------------------------------------- calculadora de fórmulas (para guardar los resultados)
def calcular(H, cambios={}):
    memo = {}
    def val(h, c):
        if (h, c) in cambios: return cambios[(h, c)]
        if (h, c) in memo: return memo[(h, c)]
        v = H[h].get(c, ('', 0))[0]
        if isinstance(v, str) and v.startswith('='): v = ev(h, v[1:])
        memo[(h, c)] = v; return v
    def ev(h, f):
        f = re.sub(r'(?<![<>=])=(?!=)', '==', f)
        f = re.sub(r'\b([A-D])(\d+):\1(\d+)\b', lambda m: '[' + ','.join(f'N_("{h}","{m[1]}{i}")' for i in range(int(m[2]), int(m[3]) + 1)) + ']', f)
        f = re.sub(r'Ajustes!([A-D]\d+)', r'N_("Ajustes","\1")', f)
        f = re.sub(r'(?<!["\w])([A-D]\d+)(?!["\w])', lambda m: f'N_("{h}","{m[1]}")', f)
        from decimal import Decimal, ROUND_HALF_UP
        return eval(f, {'N_': val, 'SUM': sum, 'MIN': min, 'UPPER': lambda s: str(s).upper(), 'IF': lambda a, b, c: b if a else c,
                        'ROUND': lambda x, n: float(Decimal(repr(round(x, 9))).quantize(Decimal(1).scaleb(-n), ROUND_HALF_UP))})
    return lambda h, c: val(h, c)

# ---------------------------------------------------------------- XML del Excel
def xml_hoja(h, anchos, val, validaciones='', alto=True):
    filas = {}
    for c, (v, st) in HOJAS[h].items(): filas.setdefault(int(c[1:]), []).append((c, v, st))
    out = ''
    for f in sorted(filas):
        cel = ''
        for c, v, st in sorted(filas[f]):
            if isinstance(v, str) and v.startswith('='):
                x = val(h, c); cel += f'<c r="{c}" s="{st}"><f>{escape(v[1:], quote=False)}</f><v>{x!r}</v></c>'
            elif isinstance(v, str): cel += f'<c r="{c}" s="{st}" t="inlineStr"><is><t xml:space="preserve">{escape(v, quote=False)}</t></is></c>' if v else f'<c r="{c}" s="{st}"/>'
            else: cel += f'<c r="{c}" s="{st}"><v>{v!r}</v></c>'
        out += f'<row r="{f}">{cel}</row>'
    cols = ''.join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(anchos, 1))
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr>'
            f'<sheetViews><sheetView showGridLines="0" workbookViewId="0"/></sheetViews><sheetFormatPr defaultRowHeight="15"/><cols>{cols}</cols><sheetData>{out}</sheetData>{validaciones}'
            '<pageMargins left="0.5" right="0.5" top="0.5" bottom="0.5" header="0.3" footer="0.3"/><pageSetup paperSize="9" orientation="portrait" fitToWidth="1" fitToHeight="1"/></worksheet>')

ESTILOS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><numFmts count="1"><numFmt numFmtId="164" formatCode="#,##0.00\\ &quot;€&quot;"/></numFmts>
<fonts count="4"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="13"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font><font><i/><sz val="9"/><color rgb="FF6B7280"/><name val="Calibri"/></font></fonts>
<fills count="4"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FFEEF2FF"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFFEF08A"/></patternFill></fill></fills>
<borders count="2"><border/><border><left/><right/><top/><bottom style="thin"><color rgb="FFD1D5DB"/></bottom></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
<cellXfs count="13">%s</cellXfs></styleSheet>''' % ''.join(f'<xf numFmtId="{n}" fontId="{f}" fillId="{r}" borderId="{b}" xfId="0" applyNumberFormat="1" applyFont="1" applyFill="1" applyBorder="1"/>' for n, f, r, b in
   [(0, 0, 0, 0), (0, 1, 0, 0), (0, 2, 2, 0), (164, 0, 0, 1), (164, 0, 3, 1), (10, 0, 3, 1), (10, 0, 0, 1), (49, 0, 3, 1), (0, 2, 0, 0), (164, 2, 0, 1), (0, 3, 0, 0), (1, 0, 3, 1), (164, 1, 2, 0)])

def excel(ruta):
    val = calcular(HOJAS)
    dv = '<dataValidations count="2"><dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="B4"><formula1>"Indefinido,Temporal"</formula1></dataValidation><dataValidation type="list" allowBlank="1" showErrorMessage="1" sqref="B5"><formula1>"SI,NO"</formula1></dataValidation></dataValidations>'
    P = 'http://schemas.openxmlformats.org/package/2006/'; O = 'http://schemas.openxmlformats.org/officeDocument/2006/'; X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    T = 'application/vnd.openxmlformats-officedocument.spreadsheetml.'
    arch = {'[Content_Types].xml': f'{X}<Types xmlns="{P}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="{T}sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="{T}worksheet+xml"/><Override PartName="/xl/worksheets/sheet2.xml" ContentType="{T}worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="{T}styles+xml"/></Types>',
            '_rels/.rels': f'{X}<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="{O}relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>',
            'xl/workbook.xml': f'{X}<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="{O}relationships"><sheets><sheet name="Nómina" sheetId="1" r:id="rId1"/><sheet name="Ajustes" sheetId="2" r:id="rId2"/></sheets><calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>',
            'xl/_rels/workbook.xml.rels': f'{X}<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="{O}relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="{O}relationships/worksheet" Target="worksheets/sheet2.xml"/><Relationship Id="rId3" Type="{O}relationships/styles" Target="styles.xml"/></Relationships>',
            'xl/styles.xml': ESTILOS, 'xl/worksheets/sheet1.xml': xml_hoja('Nómina', (58, 22, 27, 22), val), 'xl/worksheets/sheet2.xml': xml_hoja('Ajustes', (52, 16, 14), val, dv)}
    with zipfile.ZipFile(ruta, 'w', zipfile.ZIP_DEFLATED) as z:
        for k, v in arch.items(): z.writestr(k, v)

def pdf(ruta):
    L = '<span class="l"></span>'
    def fila(a, b='', c='', d='', cl=''): return f'<tr class="{cl}"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>'
    t1 = fila('I. DEVENGOS', '', 'Importe', 'Totales', 'h') + fila('<b>1. Percepciones salariales</b>') + ''.join(fila('&nbsp;&nbsp;' + k, '', L) for _, k, _ in DEV) + fila('<b>2. Percepciones no salariales</b>') + ''.join(fila('&nbsp;&nbsp;' + N[f'A{f}'][0].strip(), '', L) for f in range(19, 23)) + fila('<b>A. TOTAL DEVENGADO</b>', '', '', L)
    t2 = fila('II. DEDUCCIONES', '%', 'Importe', 'Totales', 'h') + fila('<b>1. Aportación del trabajador a la Seguridad Social</b>') + ''.join(fila('&nbsp;&nbsp;' + N[f'A{f}'][0].strip(), L, L) for f in range(27, 32)) + fila('&nbsp;&nbsp;<b>Total aportaciones</b>', '', '', L) + fila('2. Impuesto sobre la renta (IRPF)', L, '', L) + ''.join(fila(N[f'A{f}'][0], '', '', L) for f in range(34, 37)) + fila('<b>B. TOTAL A DEDUCIR</b>', '', '', L) + fila('LÍQUIDO TOTAL A PERCIBIR (A − B)', '', '', L, 'h')
    t3 = fila('BASES DE COTIZACIÓN Y APORTACIÓN DE LA EMPRESA', 'Tipo', 'Base', 'Empresa', 'h') + ''.join(fila(N[f'A{f}'][0].replace('   ', '&nbsp;&nbsp;'), *( ('', L) if f in (46, 47) else ('', '') if f in (45, 50) else ('', L) if f == 56 else ('', '') if f == 57 else (L, L)), L if f in (48, 49, 51, 52, 53, 54, 55, 57) else '') for f in range(45, 58) if True)
    d = ''.join(f'<tr><td>{N[f"A{f}"][0]}: {L}</td><td>{(N.get(f"C{f}", ("", 0))[0] + ": " + L) if N.get(f"C{f}") else ""}</td></tr>' for f in range(3, 9))
    h = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Recibo individual de salarios (modelo oficial)</title><style>@page{{size:A4;margin:9mm 14mm}}body{{font:8.6pt/1.25 "Helvetica Neue",Arial,sans-serif;color:#111;margin:0}}h1{{font-size:11.5pt;text-align:center;margin:0 0 5pt}}table{{width:100%;border-collapse:collapse;margin:0 0 5pt}}td{{padding:1.15pt 4pt;border-bottom:.5pt solid #DDD}}.g td:nth-child(1){{width:52%}}.g td:nth-child(n+2){{width:16%;text-align:right}}.h td{{background:#EEF2FF;font-weight:700;border:0}}.l{{display:inline-block;width:80%;border-bottom:.6pt solid #888;height:8pt}}.d td{{width:50%}}.d .l{{width:55%}}.f{{display:flex;justify-content:space-between;margin:6pt 0 26pt}}.n{{font-size:7pt;color:#6B7280}}</style></head><body><h1>RECIBO INDIVIDUAL JUSTIFICATIVO DEL PAGO DE SALARIOS</h1><table class="d">{d}</table><table class="g">{t1}</table><table class="g">{t2}</table><div class="f"><span>Firma y sello de la empresa</span><span>Fecha: ____ de ______________ de 20___</span><span>Recibí</span></div><table class="g">{t3}</table><p class="n">Según el modelo de la Orden ESS/2098/2014, con una línea añadida para el MEI. Plantilla de calculalotuyo.es.</p></body></html>'''
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8') as t: t.write(h)
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={ruta}', 'file://' + t.name], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
    os.unlink(t.name)

if __name__ == '__main__':
    base = os.path.join(DESC, 'plantilla-nomina-modelo-oficial')
    excel(base + '.xlsx'); pdf(base + '.pdf')
    v = calcular(HOJAS); print('1.500 € en 14 pagas, IRPF 12 % → líquido', v('Nómina', 'D39'), '· empresa', v('Nómina', 'D57'))
