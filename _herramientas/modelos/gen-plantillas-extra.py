# Versiones extra en Excel (01/12/2026). No necesita openpyxl. Uso: python3 _herramientas/modelos/gen-plantillas-extra.py
#   · facturas sin retención, exenta de IVA y para cliente de la UE: copia de factura-autonomo.xlsx con otros tipos y su aviso
#   · registro de jornada de 2027 (12 meses y resumen) y de tiempo parcial
# También corrige los dos Excel de partida (redondeo, turno de noche) y guarda el resultado de cada fórmula, para que se vea en el móvil.
# Cada año: cambiar ANO.
import calendar, os, re, zipfile
from html import escape
DESC = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'descargas')); ANO = 2027
MESES = 'Enero Febrero Marzo Abril Mayo Junio Julio Agosto Septiembre Octubre Noviembre Diciembre'.split(); DIAS = ['lun', 'mar', 'mié', 'jue', 'vie', 'sáb', 'dom']

def leer(p):
    with zipfile.ZipFile(p) as z: return {i.filename: z.read(i) for i in z.infolist()}
def escribir(p, d):
    with zipfile.ZipFile(p, 'w', zipfile.ZIP_DEFLATED) as z:
        for k, v in d.items(): z.writestr(k, v)
def recalcular_al_abrir(d):
    w = d['xl/workbook.xml'].decode()
    if 'fullCalcOnLoad' not in w: d['xl/workbook.xml'] = re.sub(r'<calcPr[^>]*/>', '<calcPr calcId="191029" fullCalcOnLoad="1"/>', w).encode()
def celda(s, ref, formula, valor):                                   # pone fórmula y resultado en una celda que ya existe
    st = re.search(rf'<c r="{ref}"([^>]*?)(?:/>|>.*?</c>)', s, re.S); at = re.sub(r'\s+t="[^"]*"', '', st.group(1))
    txt = isinstance(valor, str)
    return s.replace(st.group(0), f'<c r="{ref}"{at}{" t=" + chr(34) + "str" + chr(34) if txt else ""}><f>{escape(formula, quote=False)}</f><v>{valor if txt else repr(valor)}</v></c>', 1)
def numero(s, ref, v):
    st = re.search(rf'<c r="{ref}"([^>]*?)(?:/>|>.*?</c>)', s, re.S); at = re.sub(r'\s+t="[^"]*"', '', st.group(1))
    return s.replace(st.group(0), f'<c r="{ref}"{at}><v>{v!r}</v></c>', 1)

# ---------------------------------------------------------------- FACTURA
def factura(iva, ret, nota=''):
    d = leer(os.path.join(DESC, 'factura-autonomo.xlsx')); s = d['xl/worksheets/sheet1.xml'].decode()
    for r in range(18, 26): s = celda(s, f'D{r}', f'IF(OR(B{r}="",C{r}=""),"",ROUND(B{r}*C{r},2))', 500.0 if r == 18 else '')
    s = numero(numero(s, 'D28', iva), 'D30', ret); b = 500.0
    s = celda(s, 'D27', 'SUM(D18:D25)', b); s = celda(s, 'D29', 'ROUND(D27*D28,2)', round(b * iva, 2)); s = celda(s, 'D31', '-ROUND(D27*D30,2)', -round(b * ret, 2) + 0.0)
    s = celda(s, 'D32', 'D27+D29+D31', round(b + b * iva - b * ret, 2))
    if nota:
        fila = re.search(r'<row r="34".*?</row>', s, re.S).group(0)
        s = s.replace(fila, fila + f'<row r="35"><c r="A35" t="inlineStr"><is><t>{escape(nota)}</t></is></c></row>', 1)
    d['xl/worksheets/sheet1.xml'] = s.encode(); recalcular_al_abrir(d); return d

# ---------------------------------------------------------------- REGISTRO DE JORNADA
HORAS = lambda r, b='B', c='C', p='D', e='E': f'IF(OR({b}{r}="",{e}{r}=""),"",MOD({e}{r}-{b}{r},1)-IF(OR({c}{r}="",{p}{r}=""),0,MOD({p}{r}-{c}{r},1)))'
def registro_base():
    p = os.path.join(DESC, 'registro-jornada.xlsx'); d = leer(p); s = d['xl/worksheets/sheet1.xml'].decode()
    for r in range(8, 39): s = celda(s, f'F{r}', HORAS(r), 8 / 24 if r == 8 else '')
    d['xl/worksheets/sheet1.xml'] = celda(s, 'F40', 'SUM(F8:F38)', 8 / 24).encode(); recalcular_al_abrir(d); escribir(p, d)

# Estilos: 0 normal · 1 título · 2 cabecera · 3 hora editable · 4 [h]:mm · 5 texto editable · 6 negrita · 7 [h]:mm negrita · 8 nota · 9 día · 10 día de fin de semana
EST = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><numFmts count="2"><numFmt numFmtId="164" formatCode="hh:mm"/><numFmt numFmtId="165" formatCode="[h]:mm"/></numFmts>
<fonts count="4"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="14"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font><font><i/><sz val="9"/><color rgb="FF6B7280"/><name val="Calibri"/></font></fonts>
<fills count="5"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FFEEF2FF"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFFEF08A"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFF3F4F6"/></patternFill></fill></fills>
<borders count="2"><border/><border><left/><right/><top/><bottom style="thin"><color rgb="FFD1D5DB"/></bottom></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="11">%s</cellXfs></styleSheet>''' % ''.join(
    f'<xf numFmtId="{n}" fontId="{f}" fillId="{r}" borderId="{b}" xfId="0" applyNumberFormat="1" applyFont="1" applyFill="1" applyBorder="1"/>' for n, f, r, b in
    [(0, 0, 0, 0), (0, 1, 0, 0), (0, 2, 2, 1), (164, 0, 3, 1), (165, 0, 0, 1), (0, 0, 3, 1), (0, 2, 0, 0), (165, 2, 2, 1), (0, 3, 0, 0), (0, 0, 0, 1), (0, 0, 4, 1)])
def libro(ruta, hojas):                                              # hojas: [(nombre, anchos, [(celda, valor, estilo)])]; fórmula = ('texto', resultado)
    P = 'http://schemas.openxmlformats.org/package/2006/'; O = 'http://schemas.openxmlformats.org/officeDocument/2006/'; X = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'; M = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'; T = 'application/vnd.openxmlformats-officedocument.spreadsheetml.'
    d, n = {}, len(hojas)
    for i, (nom, anchos, cel) in enumerate(hojas, 1):
        filas = {}
        for c, v, st in cel: filas.setdefault(int(re.sub(r'\D', '', c)), []).append((c, v, st))
        out = ''
        for f in sorted(filas):
            out += f'<row r="{f}">'
            for c, v, st in sorted(filas[f]):
                if isinstance(v, tuple): out += f'<c r="{c}" s="{st}"{" t=" + chr(34) + "str" + chr(34) if v[1] == "" else ""}><f>{escape(v[0], quote=False)}</f><v>{v[1] if v[1] == "" else repr(v[1])}</v></c>'
                elif v == '': out += f'<c r="{c}" s="{st}"/>'
                elif isinstance(v, str): out += f'<c r="{c}" s="{st}" t="inlineStr"><is><t xml:space="preserve">{escape(v, quote=False)}</t></is></c>'
                else: out += f'<c r="{c}" s="{st}"><v>{v!r}</v></c>'
            out += '</row>'
        cols = ''.join(f'<col min="{j}" max="{j}" width="{w}" customWidth="1"/>' for j, w in enumerate(anchos, 1))
        d[f'xl/worksheets/sheet{i}.xml'] = f'{X}<worksheet xmlns="{M}"><sheetPr><pageSetUpPr fitToPage="1"/></sheetPr><sheetViews><sheetView showGridLines="0" workbookViewId="0"/></sheetViews><sheetFormatPr defaultRowHeight="15"/><cols>{cols}</cols><sheetData>{out}</sheetData><pageMargins left="0.5" right="0.5" top="0.5" bottom="0.5" header="0.3" footer="0.3"/><pageSetup paperSize="9" orientation="portrait" fitToWidth="1" fitToHeight="1"/></worksheet>'
    R = range(1, n + 1)
    d['[Content_Types].xml'] = f'{X}<Types xmlns="{P}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="{T}sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="{T}styles+xml"/>' + ''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="{T}worksheet+xml"/>' for i in R) + '</Types>'
    d['_rels/.rels'] = f'{X}<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="{O}relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    d['xl/workbook.xml'] = f'{X}<workbook xmlns="{M}" xmlns:r="{O}relationships"><sheets>' + ''.join(f'<sheet name="{hojas[i - 1][0]}" sheetId="{i}" r:id="rId{i}"/>' for i in R) + '</sheets><calcPr calcId="191029" fullCalcOnLoad="1"/></workbook>'
    d['xl/_rels/workbook.xml.rels'] = f'{X}<Relationships xmlns="{P}relationships">' + ''.join(f'<Relationship Id="rId{i}" Type="{O}relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in R) + f'<Relationship Id="rId{n + 1}" Type="{O}relationships/styles" Target="styles.xml"/></Relationships>'
    d['xl/styles.xml'] = EST; escribir(ruta, d)

def registro_anual():
    hojas = []
    res = [('A1', f'REGISTRO DE JORNADA {ANO}', 1), ('A3', 'Empresa', 6), ('B3', '', 5), ('A4', 'Persona trabajadora', 6), ('B4', '', 5), ('A6', 'Mes', 2), ('B6', 'Horas', 2)]
    for m in range(1, 13):
        n = calendar.monthrange(ANO, m)[1]; tot = 6 + n
        c = [('A1', f'{MESES[m - 1].upper()} {ANO}', 1)]
        c.append(('A2', 'Escribe las horas como 9:00. Si el turno pasa de medianoche, también las suma bien.', 8))
        c += [(f'{k}4', t, 2) for k, t in zip('ABCDEFG', ['Día', 'Entrada', 'Inicio pausa', 'Fin pausa', 'Salida', 'Horas', 'Observaciones'])]
        for dia in range(1, n + 1):
            r = 4 + dia; w = calendar.weekday(ANO, m, dia)
            c += [(f'A{r}', f'{DIAS[w]} {dia}', 10 if w > 4 else 9)] + [(f'{k}{r}', '', 3) for k in 'BCDE'] + [(f'F{r}', (HORAS(r), ''), 4), (f'G{r}', '', 9)]
        c += [(f'E{tot}', 'Total', 6), (f'F{tot}', (f'SUM(F5:F{4 + n})', 0), 7), (f'A{tot + 2}', 'Firma de la persona trabajadora: ______________        Firma de la empresa: ______________', 0)]
        hojas.append((MESES[m - 1], (9, 11, 13, 11, 11, 11, 30), c))
        res += [(f'A{6 + m}', MESES[m - 1], 9), (f'B{6 + m}', (f'{MESES[m - 1]}!F{tot}', 0), 4)]
    res += [('A20', 'Total del año', 6), ('B20', ('SUM(B7:B18)', 0), 7), ('A22', 'La empresa debe conservar el registro 4 años (art. 34.9 del Estatuto). Plantilla de calculalotuyo.es.', 8)]
    libro(os.path.join(DESC, f'registro-jornada-{ANO}.xlsx'), [('Resumen', (30, 34), res)] + hojas)

def registro_parcial():
    c = [('A1', 'REGISTRO DE JORNADA A TIEMPO PARCIAL', 1), ('A3', 'Empresa', 6), ('C3', '', 5), ('A4', 'Persona trabajadora', 6), ('C4', '', 5), ('A5', 'Mes y año', 6), ('C5', '', 5)]
    c += [(f'{k}7', t, 2) for k, t in zip('ABCDEFGH', ['Día', 'Entrada', 'Inicio pausa', 'Fin pausa', 'Salida', 'Horas', 'Complementarias', 'Ordinarias'])]
    for dia in range(1, 32):
        r = 7 + dia; c += [(f'A{r}', dia, 9)] + [(f'{k}{r}', '', 3) for k in 'BCDE'] + [(f'F{r}', (HORAS(r), ''), 4), (f'G{r}', '', 3), (f'H{r}', (f'IF(F{r}="","",F{r}-G{r})', ''), 4)]
    c += [('E40', 'Total', 6)] + [(f'{k}40', (f'SUM({k}8:{k}38)', 0), 7) for k in 'FGH']
    c += [('A42', 'Firma de la persona trabajadora: ______________        Firma de la empresa: ______________', 0), ('A44', 'En «Complementarias», apunta las horas complementarias de ese día. La empresa debe darte copia del resumen mensual con la nómina (art. 12.4.c del Estatuto).', 8)]
    libro(os.path.join(DESC, 'registro-jornada-tiempo-parcial.xlsx'), [('Registro', (8, 11, 13, 11, 11, 11, 17, 13), c)])

if __name__ == '__main__':
    F = [('factura-sin-retencion', .21, 0, ''), ('factura-exenta-iva', 0, .15, 'Operación exenta de IVA según el artículo 20.Uno.[número].º de la Ley 37/1992.'),
         ('factura-cliente-ue', 0, 0, 'Inversión del sujeto pasivo. NIF-IVA del emisor: [ES…] · NIF-IVA del cliente: [XX…]')]
    for n, iva, ret, nota in F: escribir(os.path.join(DESC, n + '.xlsx'), factura(iva, ret, nota))
    escribir(os.path.join(DESC, 'factura-autonomo.xlsx'), factura(.21, .15))
    registro_base(); registro_anual(); registro_parcial(); print('plantillas extra creadas')
