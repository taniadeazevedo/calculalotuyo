# Sección «Novedades»: actualidad que toca el bolsillo (sueldo, paro, impuestos, pensiones), contada de forma neutra
# y con fuentes oficiales. Fórmula de cada artículo: qué ha pasado → qué cambia para ti → calcula cómo te afecta.
# Genera: cada artículo, la portada /novedades, el RSS (feed.xml), la imagen grande para Google Discover y lista.json
# (la usan el menú, la portada y el buscador). Uso: python3 _herramientas/novedades/gen-novedades.py
import datetime as dt, html as H, json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..'))
from plantilla import pagina, e, RAIZ

MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
larga = lambda f: f'{int(f[8:])} de {MESES[int(f[5:7]) - 1]} de {f[:4]}'            # «2026-10-22» → «22 de octubre de 2026»
pc = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',') + ' %'
boe = lambda id_, txt, act=False: f'<a href="https://www.boe.es/{"buscar/act" if act else "diario_boe/txt"}.php?id={id_}" target="_blank" rel="noopener">{txt}</a>'
ine = lambda mes, txt: f'<a href="https://www.ine.es/dyngs/Prensa/IPC{mes}26.htm" target="_blank" rel="noopener">{txt}</a>'

# ================================================================ DATOS (todos comprobados en fuente oficial el 22/10/2026)
# IPC general, tasa anual (INE, notas de prensa de cada mes). La revalorización de las pensiones usa la media de diciembre a noviembre.
IPC = [('dic 2025', 2.9), ('ene', 2.3), ('feb', 2.3), ('mar', 3.4), ('abr', 3.2), ('may', 3.2), ('jun', 3.2), ('jul', 3.6), ('ago', 4.3), ('sep', 4.9), ('oct', 4.9)]   # octubre: dato adelantado del INE (30/10/2026)
suma = sum(v for _, v in IPC)
escenario = lambda nov: (suma + nov) / 12                              # media de los 12 meses según el IPC de noviembre (el único que falta)
ESC = [(4.5, escenario(4.5)), (4.9, escenario(4.9)), (5.3, escenario(5.3))]
CENTRAL = ESC[1][1]
# Último IPC publicado (para el artículo «IPC actual»): cambiar cada mes junto con la lista IPC
MES_LARGO, ESTADO_IPC, FECHA_IPC = 'octubre', 'adelantado', '30 de octubre de 2026'
PENSION_MAX = 3359.60                                                   # 2026, RDL 3/2026

# Deducción por alquiler (LIRPF art. 68.6, añadido por el RDL 29/2026)
def base_max(bi):
    if bi <= 23007.20: return 11630
    if bi < 33007.20: return max(0, 11630 - 1.163 * (bi - 23007.20))
    return 0
ESCALA_ESTATAL = [(12450, .095), (20200, .12), (35200, .15), (60000, .185), (300000, .225), (float('inf'), .245)]
def escala(b):
    t, ant = 0, 0
    for lim, tipo in ESCALA_ESTATAL:
        if b > ant: t += (min(b, lim) - ant) * tipo
        ant = lim
    return t
cuota_estatal = lambda bi: max(0, escala(bi) - escala(5550))           # cuota íntegra estatal aproximada (mínimo personal de 5.550 €)
ALQ = 8400                                                              # 700 € al mes
# (sueldo bruto, base imponible aproximada) calculada con el motor de la web: bruto − Seguridad Social − 2.000 € − reducción por trabajo
FILAS_ALQ = [(22000, 17227.65), (25000, 21375.00), (28000, 24180.00), (30000, 26050.00), (35000, 30725.00)]
ded = lambda bi: min(0.10 * min(ALQ, base_max(bi)), cuota_estatal(bi))

# Lunes 7 de diciembre de 2026 (traslado del Día de la Constitución), según el BOE-A-2025-21667 (fiestas de 2026)
PUENTE_DIC = [('Andalucía', True), ('Aragón', True), ('Asturias', True), ('Illes Balears', False), ('Canarias', False), ('Cantabria', True),
              ('Castilla-La Mancha', False), ('Castilla y León', True), ('Cataluña', False), ('Comunitat Valenciana', False), ('Extremadura', True),
              ('Galicia', False), ('Comunidad de Madrid', True), ('Región de Murcia', True), ('Navarra', False), ('País Vasco', False),
              ('La Rioja', True), ('Ceuta', False), ('Melilla', True)]

# ================================================================ ARTÍCULOS (el más nuevo, primero)
# Festivos de 2027 por comunidad, leídos de festivos-2027.js (BOE-A-2026-21254): nada se escribe a mano
import datetime as _dt, re
_fj = open(os.path.join(RAIZ, 'festivos-2027.js'), encoding='utf-8').read()
FEST = {m.group(2): dict(re.findall(r"\['(\d{4}-\d\d-\d\d)','([^']+)'\]", m.group(3)))
        for m in re.finditer(r"'([a-z-]+)':\{nombre:'([^']+)',festivos:\[(.*?)\]\}", _fj, re.S)}
_DIAS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
_MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
def fecha_larga(d):
    f = _dt.date.fromisoformat(d); return f'{_DIAS[f.weekday()]} {f.day} de {_MESES[f.month - 1]}'
COMUNES = [d for d in sorted({d for v in FEST.values() for d in v}) if all(d in v for v in FEST.values())]   # en todas
quien = lambda d: [k for k, v in FEST.items() if d in v]
NOMBRE = lambda d: next(v[d] for v in FEST.values() if d in v)

ARTICULOS = [
 dict(slug='puente-diciembre-2026', fecha='2026-11-04', actualizado='2026-11-04', tema='Calendario',
  titulo='Puente de diciembre 2026: el 7 es festivo en 10 comunidades',
  desc='Puente de la Constitución 2026: el lunes 7 de diciembre es festivo en 10 comunidades y el 8 en toda España. Dónde tienes 4 días libres sin pedir vacaciones.',
  h1='Puente de diciembre 2026: dónde es festivo el lunes 7', sub='Del sábado 5 al martes 8, según tu comunidad',
  img=['Puente de diciembre', 'el 7 es festivo en 10 comunidades'],
  resumen=['El <strong>6 de diciembre de 2026 (Día de la Constitución) cae en domingo</strong>, así que 10 comunidades lo pasan al <strong>lunes 7</strong>.',
           'El <strong>martes 8 (Inmaculada) es festivo en toda España</strong>.',
           f'En esas 10 comunidades tienes <strong>4 días libres seguidos sin gastar vacaciones</strong> (del sábado 5 al martes 8). En el resto, pidiendo solo el lunes 7.'],
  calculadoras=[('dias-laborables', '📅 Cuenta tus días laborables'), ('vacaciones', '🏖️ Calcula tus días de vacaciones'), ('calendario-laboral-2027', '🗓️ Calendario laboral 2027')],
  cuerpo=lambda: f"""
<h2>📌 ¿Es festivo el 7 de diciembre de 2026?</h2>
<p>Depende de tu comunidad. El Día de la Constitución (6 de diciembre) cae en domingo y cada comunidad decide si lo pasa al lunes. Según el calendario oficial del BOE, <strong>el lunes 7 de diciembre de 2026 es festivo en 10 comunidades</strong> y laborable en las demás. El <strong>martes 8 de diciembre</strong> (Inmaculada Concepción) es festivo en toda España.</p>
<div class="tabla-wrap"><table class="tabla-festivos"><thead><tr><th>Comunidad</th><th>Lunes 7</th><th>Martes 8</th><th>Puente</th></tr></thead><tbody>{''.join(f'<tr><td>{c}</td><td>{"<strong>Festivo</strong>" if si else "Laborable"}</td><td><strong>Festivo</strong></td><td>{"4 días sin pedir nada" if si else "4 días pidiendo el lunes 7"}</td></tr>' for c, si in PUENTE_DIC)}</tbody></table></div>
<p class="nota-corta">Además, tu ayuntamiento puede tener una fiesta local ese día: mira el calendario de tu municipio.</p>
<h2>🗓️ Cómo queda el puente</h2>
<ul>
<li><strong>Con el lunes 7 festivo</strong> ({sum(1 for _, si in PUENTE_DIC if si)} comunidades): sábado 5, domingo 6, lunes 7 y martes 8. <strong>4 días libres sin pedir vacaciones.</strong></li>
<li><strong>Sin el lunes 7 festivo</strong> ({sum(1 for _, si in PUENTE_DIC if not si)} comunidades y ciudades): si pides el lunes 7 de vacaciones, tienes los mismos 4 días gastando solo <strong>1 día</strong>.</li>
<li>Si además pides del miércoles 9 al viernes 11, juntas <strong>9 días libres seguidos</strong> (del 5 al 13) con 3 o 4 días de vacaciones.</li>
</ul>
<h2>🎄 Los demás festivos que quedan</h2>
<ul>
<li><strong>Viernes 25 de diciembre</strong> (Navidad): fin de semana largo en toda España. En <strong>Cataluña y Baleares</strong>, San Esteban (26) cae en sábado.</li>
<li><strong>Viernes 1 de enero de 2027</strong> (Año Nuevo): otro fin de semana de 3 días.</li>
<li><strong>Miércoles 6 de enero de 2027</strong> (Reyes): festivo en toda España. Para todo 2027, mira el <a href="calendario-laboral-2027">calendario laboral 2027</a> y los <a href="puentes-2027">mejores puentes de tu comunidad</a>.</li>
</ul>
<h2>💶 Si trabajas el 7 o el 8</h2>
<p>Si te toca trabajar un festivo, tu empresa tiene que <strong>pagártelo con un recargo o darte otro día de descanso</strong>, según tu convenio. Lo explicamos en <a href="trabajar-en-festivo">trabajar un festivo: cuánto se cobra</a>.</p>""",
  faqs=[('¿Es festivo el 7 de diciembre de 2026?', 'Sí en <strong>10 comunidades</strong>: Andalucía, Aragón, Asturias, Cantabria, Castilla y León, Extremadura, Comunidad de Madrid, Región de Murcia, La Rioja y Melilla. En el resto es laborable.'),
        ('¿Es festivo el 8 de diciembre de 2026?', 'Sí, en <strong>toda España</strong>: es la Inmaculada Concepción, fiesta nacional que no se puede cambiar. Cae en martes.'),
        ('¿Cuántos días dura el puente de diciembre de 2026?', '<strong>4 días</strong> (del sábado 5 al martes 8) donde el lunes 7 es festivo. En las demás comunidades, también 4 si pides el lunes 7 de vacaciones.')],
  fuentes=f'{boe("BOE-A-2025-21667", "Resolución de 17 de octubre de 2025, de la Dirección General de Trabajo, por la que se publica la relación de fiestas laborales para el año 2026")}.',
  kw='puente diciembre 2026, puente constitución 2026, 7 diciembre 2026 festivo, festivos diciembre 2026, puente inmaculada 2026'),
 dict(slug='elecciones-29n-pensiones-smi-2027', fecha='2026-10-28', actualizado='2026-11-02', tema='Pensiones',
  titulo='Elecciones 29-N: qué pasa con las pensiones y el SMI 2027',
  desc=f'Con las elecciones del 29 de noviembre, ¿subirán las pensiones y el salario mínimo en enero de 2027? Qué dice la ley, qué pasó en 2020 y qué te afecta.',
  h1='Elecciones del 29-N: ¿subirán las pensiones y el SMI en 2027?', sub='Qué dice la ley y qué pasó la última vez',
  img=['Pensiones y SMI 2027', 'qué pasa con las elecciones'],
  resumen=['La subida de las <strong>pensiones</strong> está garantizada por ley (la media del IPC), pero necesita un decreto; con las elecciones del <strong>29 de noviembre</strong>, puede aprobarse más tarde de lo habitual.',
           'En 2020 pasó lo mismo: la subida se aprobó el <strong>14 de enero</strong> con efectos desde el <strong>1 de enero</strong>, y la diferencia se cobró después.',
           f'El <strong>salario mínimo</strong> lo fija el Gobierno cada año; mientras no haya uno nuevo, sigue el de 2026 ({e(1221)} € al mes en 14 pagas).'],
  calculadoras=[('subida-pensiones-2027', '👵 Cuánto subirán las pensiones'), ('smi-2026', '💶 El salario mínimo de 2027'), ('jubilacion', '🌅 Calcula tu jubilación')],
  cuerpo=lambda: f"""
<h2>📌 Qué ha pasado</h2>
<p>El {boe("BOE-A-2026-20742", "Real Decreto 806/2026")} (BOE del 6 de octubre) disolvió el Congreso y el Senado y convocó <strong>elecciones generales para el 29 de noviembre de 2026</strong>. Las nuevas Cortes se constituirán el <strong>23 de diciembre</strong>. Justo en esas semanas se suelen aprobar la subida de las pensiones y el salario mínimo del año siguiente.</p>
<h2>👵 Las pensiones: la subida la marca la ley</h2>
<p>Las pensiones contributivas suben cada enero según la <strong>media del IPC de diciembre a noviembre</strong> ({boe("BOE-A-2015-11724", "artículo 58 de la Ley General de la Seguridad Social", True)}). Con los datos de 2026, rondaría el <strong>{pc(CENTRAL)}</strong> (lo explicamos en <a href="subida-pensiones-2027">cuánto subirán las pensiones en 2027</a>). Pero para aplicarla hace falta aprobar un decreto, y el dato de noviembre del INE se conoce a finales de mes, alrededor de las elecciones.</p>
<h2>⚖️ Qué puede hacer el Gobierno</h2>
<ul>
<li><strong>Hasta las elecciones</strong>, el Gobierno puede aprobar decretos-leyes. Como las Cortes están disueltas, los convalida la <strong>Diputación Permanente</strong> del Congreso ({boe("BOE-A-1978-31229", "artículos 78 y 86 de la Constitución", True)}).</li>
<li><strong>Después del 29-N</strong>, el Gobierno queda <strong>en funciones</strong> y debe limitarse al «despacho ordinario de los asuntos públicos», salvo casos de <strong>urgencia</strong> o <strong>interés general</strong> que lo justifiquen expresamente ({boe("BOE-A-1997-25336", "artículo 21 de la Ley del Gobierno", True)}).</li>
</ul>
<h2>🗓️ El precedente: lo que pasó en 2020</h2>
<p>Tras las elecciones del 10 de noviembre de 2019, la subida de las pensiones de 2020 (un 0,9 %) se aprobó con el {boe("BOE-A-2020-501", "Real Decreto-ley 1/2020, de 14 de enero")}, con efectos desde el <strong>1 de enero</strong>. El propio decreto explica que, por las limitaciones del Gobierno en funciones, «resultó inevitable posponer» la medida hasta que se formó el nuevo Gobierno. El salario mínimo de 2020 se aprobó el 4 de febrero ({boe("BOE-A-2020-1652", "Real Decreto 231/2020", True)}), también con efectos desde el 1 de enero.</p>
<h2>💶 El salario mínimo de 2027</h2>
<p>El SMI lo fija el Gobierno <strong>cada año por real decreto</strong>, después de consultar a sindicatos y empresarios ({boe("BOE-A-2015-11430", "artículo 27 del Estatuto de los Trabajadores", True)}). El de 2027 ya está aprobado: <strong>{e(1286)} € al mes en 14 pagas</strong> ({e(18004)} € al año), un 5,3 % más que los {e(1221)} € de 2026 (Real Decreto 1013/2026, de 18 de noviembre). Lo tienes todo en <a href="smi-2026">el salario mínimo de 2026 y 2027</a>.</p>
<h2>🧾 Qué significa para ti</h2>
<ul>
<li><strong>Si cobras una pensión:</strong> la subida no se pierde, porque la marca la ley. Si el decreto llega tarde, puede que la pensión de enero llegue sin subir y que la diferencia se pague después, como en 2020.</li>
<li><strong>Si cobras el salario mínimo:</strong> hasta que haya uno nuevo, tu nómina seguirá con el de 2026. Si luego se aprueba con efectos desde el 1 de enero, la empresa tendrá que pagarte la diferencia.</li>
</ul>
<h2>⏳ Qué falta por saber</h2>
<p>El IPC de octubre ya se conoce: un 4,9 %, igual que en septiembre (dato adelantado del INE). Falta el de noviembre (finales de noviembre), que cierra el porcentaje exacto de las pensiones, y cuándo y cómo se aprueban los dos decretos. Actualizaremos este artículo con cada novedad publicada en el BOE.</p>""",
  faqs=[('¿Subirán las pensiones en enero de 2027 si hay elecciones?', f'La subida está fijada por ley: la media del IPC de diciembre de 2025 a noviembre de 2026, en torno al {pc(CENTRAL)}. Lo que puede cambiar es la fecha del decreto: en 2020, tras unas elecciones, se aprobó el 14 de enero con efectos desde el 1 de enero.'),
        ('¿Puede un Gobierno en funciones subir las pensiones?', 'La Ley del Gobierno le limita al despacho ordinario, salvo urgencia o interés general debidamente justificados (artículo 21). En 2019, el Gobierno en funciones no la aprobó y se hizo en enero de 2020, ya con el nuevo Gobierno.'),
        ('¿Qué salario mínimo se cobra en enero de 2027 si no hay uno nuevo?', f'Se sigue aplicando el de 2026: {e(1221)} € al mes en 14 pagas. Si el nuevo se aprueba después con efectos desde el 1 de enero, la empresa paga la diferencia, como pasó en 2020.')],
  fuentes=f'{boe("BOE-A-2026-20742", "Real Decreto 806/2026")}, {boe("BOE-A-2015-11724", "Ley General de la Seguridad Social (art. 58)", True)}, {boe("BOE-A-1997-25336", "Ley 50/1997 del Gobierno (art. 21)", True)}, {boe("BOE-A-1978-31229", "Constitución (arts. 78 y 86)", True)}, {boe("BOE-A-2020-501", "Real Decreto-ley 1/2020")} y {boe("BOE-A-2020-1652", "Real Decreto 231/2020", True)}.',
  kw='elecciones 29n pensiones, subida pensiones 2027 elecciones, smi 2027 elecciones, gobierno en funciones pensiones'),
 dict(slug='festivos-2027', fecha='2026-10-23', actualizado='2026-10-23', tema='Calendario',
  titulo='Festivos 2027 en España: el calendario oficial del BOE',
  desc=f'Los festivos de 2027 ya son oficiales: {len(COMUNES)} comunes en toda España y los de cada comunidad. Qué días caen en fin de semana y los mejores puentes.',
  h1='Festivos 2027: el calendario laboral oficial', sub='Publicado en el BOE el 13 de octubre de 2026',
  img=['Festivos 2027', 'el calendario oficial del BOE'],
  resumen=[f'El BOE publicó el 13 de octubre de 2026 las fiestas laborales de 2027: <strong>{len(COMUNES)} son comunes en toda España</strong> y el resto las elige cada comunidad, hasta 12 en total (más 2 locales de tu municipio).',
           f'El <strong>1 de mayo y el 25 de diciembre caen en sábado</strong>, y el 15 de agosto en domingo: {len(quien("2027-08-16"))} comunidades lo pasan al lunes 16.',
           'Los mejores puentes: <strong>Semana Santa</strong> (del 25 al 28 de marzo en casi toda España), el <strong>12 de octubre</strong> (martes) y el de <strong>diciembre</strong> (lunes 6 y miércoles 8).'],
  calculadoras=[('calendario-laboral-2027', '📆 Calendario laboral 2027 de tu comunidad'), ('puentes-2027', '🗓️ Los mejores puentes de 2027'), ('dias-laborables', '📅 Cuenta tus días laborables')],
  cuerpo=lambda: f"""
<h2>📌 Qué ha publicado el BOE</h2>
<p>La {boe("BOE-A-2026-21254", "Resolución de 8 de octubre de 2026 de la Dirección General de Trabajo")} (BOE del 13 de octubre) fija las fiestas laborales de 2027 en cada comunidad autónoma, Ceuta y Melilla. Son como máximo <strong>12 días al año</strong>, a los que se suman <strong>2 fiestas locales</strong> que elige cada ayuntamiento y se publican después en el boletín de cada provincia o comunidad.</p>
<h2>📆 Los {len(COMUNES)} festivos comunes en toda España</h2>
<div class="tabla-wrap"><table class="tabla-festivos tabla-corta"><thead><tr><th>Fecha</th><th>Fiesta</th></tr></thead><tbody>{''.join(f'<tr><td>{fecha_larga(d)}</td><td>{NOMBRE(d)}</td></tr>' for d in COMUNES)}</tbody></table></div>
<p>Dos de ellos caen en <strong>sábado</strong> (1 de mayo y 25 de diciembre) y no se trasladan, así que en la práctica no añaden un día libre a quien trabaja de lunes a viernes.</p>
<h2>🗺️ Lo que cambia según tu comunidad</h2>
<ul>
<li><strong>Jueves Santo (25 de marzo):</strong> festivo en {len(quien("2027-03-25"))} de los {len(FEST)} territorios; no lo es en {" ni en ".join(k for k in FEST if "2027-03-25" not in FEST[k])}.</li>
<li><strong>Lunes de Pascua (29 de marzo):</strong> {", ".join(quien("2027-03-29"))}.</li>
<li><strong>San José (19 de marzo, viernes):</strong> {", ".join(quien("2027-03-19"))}.</li>
<li><strong>Lunes 16 de agosto</strong>, en lugar del 15 que cae en domingo: {", ".join(quien("2027-08-16"))}.{" Extremadura lo traslada al lunes 11 de octubre." if "2027-10-11" in FEST.get("Extremadura", {}) else ""}</li>
<li>Y cada comunidad tiene su <strong>día propio</strong> (Día de Andalucía, San Jorge, Día de Asturias, la Diada…). Los tienes todos en el <a href="calendario-laboral-2027">calendario laboral 2027</a>.</li>
</ul>
<h2>🗓️ Los mejores puentes de 2027</h2>
<ul>
<li><strong>Semana Santa:</strong> del jueves 25 al domingo 28 de marzo (y hasta el lunes 29 donde es festivo el Lunes de Pascua).</li>
<li><strong>Fiesta Nacional:</strong> el 12 de octubre cae en <strong>martes</strong>: pidiendo el lunes 11, cuatro días seguidos.</li>
<li><strong>Todos los Santos:</strong> el 1 de noviembre es <strong>lunes</strong>, fin de semana largo sin pedir nada.</li>
<li><strong>Diciembre:</strong> lunes 6 (Constitución) y miércoles 8 (Inmaculada). Pidiendo el martes 7, cinco días seguidos.</li>
</ul>
<p>Calcula los de tu comunidad, con los días que tendrías que pedir, en <a href="puentes-2027">puentes 2027</a>.</p>
<h2>⏳ Qué falta por saber</h2>
<p>Las <strong>2 fiestas locales</strong> de cada municipio. Las comunidades y provincias las van publicando entre noviembre y enero; las añadimos al calendario de cada ciudad en cuanto salen en su boletín.</p>""",
  faqs=[('¿Cuántos festivos hay en 2027?', f'<strong>12 como máximo</strong> en cada comunidad (en algunas, 11), más <strong>2 fiestas locales</strong> de tu municipio. De ellos, {len(COMUNES)} son comunes en toda España.'),
        ('¿Qué festivos caen en fin de semana en 2027?', 'El <strong>1 de mayo</strong> y el <strong>25 de diciembre</strong> caen en sábado, y el <strong>15 de agosto</strong> en domingo. Varias comunidades pasan el 15 de agosto al lunes 16.'),
        ('¿Cuándo es Semana Santa en 2027?', 'El <strong>Jueves Santo es el 25 de marzo</strong> y el <strong>Viernes Santo el 26</strong>. El Lunes de Pascua (29 de marzo) es festivo solo en algunas comunidades.')],
  fuentes=f'{boe("BOE-A-2026-21254", "Resolución de 8 de octubre de 2026, de la Dirección General de Trabajo")} (BOE núm. 254, de 13 de octubre de 2026).',
  kw='festivos 2027, calendario laboral 2027, festivos nacionales 2027, puentes 2027, semana santa 2027'),
 dict(slug='subida-pensiones-2027', fecha='2026-10-22', actualizado='2026-11-05',   # «Última hora»: cambiar fecha y texto con cada dato nuevo del INE
  tema='Pensiones',
  titulo=f'Subida de las pensiones 2027 con el IPC: un {pc(CENTRAL)} y tabla',   # con la cifra y «tabla»: así se busca (Search Console, 05/11/2026)
  desc=f'Las pensiones subirían en enero de 2027 un {pc(CENTRAL)} con el IPC hasta octubre: con 1.200 € al mes, unos {e(1200 * CENTRAL / 100, 0)} € más. Tabla de pensiones 2027 y escenarios.',
  h1='¿Cuánto subirán las pensiones en 2027?', sub=f'En torno a un {pc(CENTRAL)}, según el IPC de 2026',
  img=['Pensiones 2027', f'subirían en torno a un {pc(CENTRAL)}'],
  resumen=[f'<strong>Última hora (5 de noviembre):</strong> con el IPC adelantado de octubre (4,9 %), la subida de 2027 rondaría el <strong>{pc(CENTRAL, 2)}</strong>. El IPC definitivo de octubre sale a mediados de noviembre y el de noviembre, a mediados de diciembre.',
           f'Las pensiones contributivas suben cada enero lo mismo que la <strong>media del IPC de diciembre a noviembre</strong> (art. 58 de la Ley General de la Seguridad Social).',
           f'Con los datos del INE hasta octubre (4,9 %, igual que septiembre), la subida de 2027 rondaría el <strong>{pc(ESC[0][1], 2)}–{pc(ESC[2][1], 2)}</strong>.',
           'El dato exacto se sabrá a <strong>mediados de diciembre</strong>, cuando el INE publique el IPC de noviembre.'],
  calculadoras=[('jubilacion', '🌅 Calcula tu jubilación'), ('obligado-a-declarar-renta', '🧾 Con pensión, ¿tienes que hacer la renta?')],
  cuerpo=lambda: f'''
<h2>📌 Qué dice la ley</h2>
<p>Desde 2024, las pensiones contributivas de la Seguridad Social se revalorizan al empezar cada año en el porcentaje del <strong>valor medio de las tasas anuales del IPC de los doce meses anteriores a diciembre</strong>: de diciembre del año anterior a noviembre. Si esa media fuera negativa, las pensiones no bajarían. La pensión máxima y las mínimas se actualizan en ese mismo porcentaje en los Presupuestos.</p>
<h2>📊 El IPC de 2026 mes a mes</h2>
<div class="tabla-wrap"><table class="tabla-festivos tabla-corta"><thead><tr><th>Mes</th><th>IPC anual</th></tr></thead><tbody>{''.join(f'<tr><td>{m}</td><td><span class="barra-celda" style="--v:{v / 5.5 * 100:.0f}%"></span>{pc(v)}</td></tr>' for m, v in IPC)}<tr><td>nov</td><td>pendiente</td></tr></tbody></table></div>
<p>La media de los {len(IPC)} meses conocidos es del <strong>{pc(suma / len(IPC), 2)}</strong>. Solo falta noviembre, y como la inflación lleva dos meses en el 4,9 %, la media final será algo mayor. El dato de octubre es el adelantado del INE (30 de octubre); el definitivo sale a mediados de noviembre.</p>
<h2>🔮 Tres escenarios para 2027</h2>
<div class="tabla-wrap"><table class="tabla-festivos"><thead><tr><th>Si el IPC de noviembre es del…</th><th>Las pensiones subirían</th><th>Pensión máxima en 2027</th></tr></thead><tbody>{''.join(f'<tr><td>{pc(o)}</td><td><strong>{pc(r, 2)}</strong></td><td>{e(PENSION_MAX * (1 + r / 100), 2)} € al mes</td></tr>' for o, r in ESC)}</tbody></table></div>
<p class="nota-corta">Cálculo propio con los datos oficiales del INE. Es una estimación: el porcentaje definitivo lo fija el Gobierno con el IPC de noviembre.</p>
<h2>📋 Tabla de pensiones 2027: cuánto cobrarás</h2>
<p>Busca tu pensión de 2026 (bruta, al mes) y mira cuánto cobrarías desde enero de 2027 con una subida del {pc(CENTRAL)}:</p>
<div class="tabla-wrap"><table class="tabla-festivos"><thead><tr><th>Pensión en 2026</th><th>Pensión en 2027</th><th>Al mes</th><th>Al año (14 pagas)</th></tr></thead><tbody>{''.join(f'<tr><td>{e(p, 2 if p % 1 else 0)} €{" (máxima)" if p == PENSION_MAX else ""}</td><td><strong>{e(p * (1 + CENTRAL / 100), 2)} €</strong></td><td>+{e(p * CENTRAL / 100, 2)} €</td><td>+{e(p * CENTRAL / 100 * 14)} €</td></tr>' for p in (600, 700, 800, 900, 1000, 1100, 1200, 1300, 1500, 1800, 2000, 2500, 3000, PENSION_MAX))}</tbody></table></div>
<p class="nota-corta">Pensiones contributivas (jubilación, viudedad, incapacidad…), en bruto. Si te retienen IRPF, la subida neta es algo menor. Las no contributivas y las mínimas se fijan aparte.</p>
<h2>⏳ Qué falta por saber</h2>
<ul><li>El <strong>IPC de noviembre</strong>: el adelantado a finales de noviembre y el definitivo a mediados de diciembre.</li><li>El porcentaje lo aprueba el Gobierno y se aplica en la nómina de <strong>enero de 2027</strong>.</li><li>Las pensiones <strong>no contributivas</strong> y las mínimas pueden tener subidas distintas: se fijan aparte.</li></ul>
<p>Actualizaremos este artículo con cada dato nuevo del INE.</p>''',
  faqs=[('¿Cuánto subirán las pensiones en 2027?', f'Con los datos del IPC hasta octubre, en torno a un <strong>{pc(CENTRAL)}</strong> (entre un {pc(ESC[0][1], 2)} y un {pc(ESC[2][1], 2)} según el IPC de noviembre). El dato exacto se sabrá a mediados de diciembre.'),
        ('¿Qué IPC se usa para subir las pensiones en 2027?', f'La <strong>media del IPC de diciembre de 2025 a noviembre de 2026</strong>. Con los datos hasta octubre (último, 4,9 %), sale un {pc(CENTRAL)}; falta el de noviembre.'),
        ('¿Cuánto será la pensión máxima en 2027?', f'Unos <strong>{e(PENSION_MAX * (1 + CENTRAL / 100), 2)} € al mes</strong> (14 pagas) si sube un {pc(CENTRAL)}, desde los {e(PENSION_MAX, 2)} € de 2026. Lo confirmarán los Presupuestos o un real decreto.'),
        ('¿Cómo se calcula la subida de las pensiones?', 'Es la media de las tasas anuales del IPC de diciembre del año anterior a noviembre del año en curso (art. 58 de la Ley General de la Seguridad Social).'),
        ('¿Cuándo se cobra la subida de las pensiones de 2027?', 'En la nómina de enero de 2027, una vez el Gobierno apruebe el porcentaje con el IPC de noviembre.')],
  fuentes=f'{boe("BOE-A-2015-11724", "Ley General de la Seguridad Social, art. 58", True)}; <a href="https://www.ine.es/dyngs/Prensa/adIPC1026.htm" target="_blank" rel="noopener">INE: IPC adelantado de octubre de 2026</a>, {ine("09", "IPC de septiembre")} y notas de enero a agosto; pensión máxima de 2026: {boe("BOE-A-2026-2548", "Real Decreto-ley 3/2026")}.',
  kw='subida pensiones 2027, subida pensiones 2027 última hora, tabla pensiones 2027, ipc pensiones 2027, cuánto suben las pensiones 2027, revalorización pensiones 2027, pensión máxima 2027'),

 dict(slug='deduccion-alquiler-renta', fecha='2026-10-22', actualizado='2026-11-02', tema='Impuestos',
  titulo='Nueva deducción del 10 % por alquiler en la renta',
  desc='Quien vive de alquiler y tiene una base imponible de menos de 33.007 € puede deducirse el 10 % de lo que paga. Requisitos, ejemplos y qué falta por aprobar.',
  h1='Nueva deducción del 10 % por el alquiler en la renta', sub='Quién puede aplicarla y cuánto ahorras',
  img=['Deducción por alquiler', 'el 10 % de lo que pagas'],
  resumen=['El <strong>Real Decreto-ley 29/2026</strong> (BOE del 7 de octubre) crea una deducción estatal del <strong>10 % del alquiler de tu vivienda habitual</strong>.',
           'Es para quien tiene una <strong>base imponible de menos de 33.007,20 €</strong>, con un máximo de 11.630 € de alquiler al año (1.163 € de deducción).',
           'Está en vigor desde el 8 de octubre de 2026, pero <strong>el Congreso tiene que convalidarlo</strong>: un decreto parecido de septiembre fue derogado.'],
  calculadoras=[('obligado-a-declarar-renta', '🧾 ¿Tienes que hacer la renta?'), ('irpf', '📑 Calcula tu retención de IRPF'), ('sueldo-neto', '🏦 Tu sueldo neto')],
  cuerpo=lambda: f'''
<h2>📌 Qué ha pasado</h2>
<p>El 7 de octubre de 2026 el BOE publicó el Real Decreto-ley 29/2026, de medidas sobre vivienda. Entre otras cosas, añade a la Ley del IRPF una <strong>deducción por alquiler de la vivienda habitual</strong> (nuevo apartado 6 del artículo 68), que se resta de la parte estatal del impuesto.</p>
<h2>✅ Quién puede aplicarla</h2>
<ul>
<li>Quien paga el <strong>alquiler de su vivienda habitual</strong>.</li>
<li>Con una <strong>base imponible de menos de 33.007,20 € al año</strong>. La base imponible no es el sueldo bruto: es lo que queda tras restar la Seguridad Social y algunos gastos (sale en tu declaración).</li>
<li>Que durante al menos la mitad del año ni tú ni tu unidad familiar seáis dueños de <strong>otra vivienda a menos de 50 km</strong> de la alquilada (salvo que no podáis usarla por una resolución administrativa o judicial).</li>
</ul>
<h2>🧮 Cuánto puedes deducirte</h2>
<p>El <strong>10 % de lo que pagas de alquiler</strong>, con un límite de alquiler que depende de tu base imponible:</p>
<ul><li>Base imponible de hasta 23.007,20 €: hasta <strong>11.630 €</strong> de alquiler al año (deducción máxima de 1.163 €).</li><li>Entre 23.007,20 € y 33.007,20 €: el límite baja poco a poco (11.630 € menos 1,163 veces lo que pases de 23.007,20 €).</li><li>Desde 33.007,20 €: no hay deducción.</li></ul>
<h3>Ejemplos con un alquiler de 700 € al mes (8.400 € al año)</h3>
<div class="tabla-wrap"><table class="tabla-festivos"><thead><tr><th>Sueldo bruto al año</th><th>Base imponible aprox.</th><th>Deducción aproximada</th></tr></thead><tbody>{''.join(f'<tr><td>{e(b)} €</td><td>{e(bi)} €</td><td><strong>{e(ded(bi))} €</strong></td></tr>' for b, bi in FILAS_ALQ)}</tbody></table></div>
<p class="nota-corta">Persona sola, sin hijos ni otros ingresos, contrato indefinido. Cálculo propio y aproximado: la deducción no puede ser mayor que la parte estatal del impuesto, así que con sueldos bajos el ahorro real puede ser menor.</p>
<h2>⏳ Qué falta por saber</h2>
<ul>
<li><strong>La convalidación:</strong> un real decreto-ley tiene que ser convalidado por el Congreso en unos 30 días; como las Cortes están disueltas por las elecciones del 29 de noviembre, lo vota la <strong>Diputación Permanente</strong>, como tarde a mediados de noviembre (a 2 de noviembre aún no se había votado). El anterior (Real Decreto-ley 26/2026, de 29 de septiembre) <strong>fue derogado</strong>, así que hasta entonces esta deducción no es segura.</li>
<li><strong>Desde cuándo cuenta el alquiler:</strong> está en vigor desde el 8 de octubre de 2026. Falta que Hacienda aclare si en la renta de 2026 cuentan todos los alquileres del año o solo los pagados desde esa fecha.</li>
<li>Es una deducción <strong>estatal</strong>: muchas comunidades autónomas tienen además las suyas propias.</li>
</ul>
<p>Guarda los recibos o transferencias del alquiler y el contrato. Actualizaremos este artículo cuando el Congreso vote y cuando Hacienda publique los modelos de la renta.</p>''',
  faqs=[('¿Quién puede deducirse el alquiler en la renta de 2026?', 'Quien paga el alquiler de su vivienda habitual y tiene una <strong>base imponible de menos de 33.007,20 €</strong>, siempre que no tenga otra vivienda a menos de 50 km. Depende de que el Congreso convalide el Real Decreto-ley 29/2026.'),
        ('¿Cuánto se puede deducir por el alquiler?', 'El <strong>10 %</strong> de lo pagado, con un máximo de 11.630 € de alquiler al año (1.163 € de deducción) si la base imponible es de hasta 23.007,20 €. Por encima, el límite baja hasta desaparecer en 33.007,20 €.'),
        ('¿Está ya aprobada la deducción por alquiler?', 'Está en vigor desde el 8 de octubre de 2026 por el Real Decreto-ley 29/2026, pero el Congreso tiene que convalidarlo. El decreto anterior, de septiembre, fue derogado.')],
  fuentes=f'{boe("BOE-A-2026-20823", "Real Decreto-ley 29/2026, de 6 de octubre")} (art. 6, apartado segundo, cuatro: nuevo artículo 68.6 de la Ley 35/2006 del IRPF); {boe("BOE-A-2006-20764", "Ley 35/2006 del IRPF", True)}.',
  kw='deducción alquiler renta 2026, deducción alquiler vivienda habitual, real decreto ley 29/2026, desgravar alquiler renta'),

 dict(slug='ipc-actual', fecha='2026-10-22', actualizado='2026-11-05', tema='Sueldo',   # dirección fija: cada mes se cambia el dato, no la URL (antes ipc-septiembre-2026-sueldo)
  titulo=f'IPC de {MES_LARGO} 2026: {pc(IPC[-1][1])} (dato del INE)',
  desc=f'El IPC de {MES_LARGO} de 2026 es del {pc(IPC[-1][1])} ({ESTADO_IPC} del INE), el más alto desde 2023. Qué significa para tu sueldo, los convenios y las pensiones.',
  h1=f'IPC hoy: {pc(IPC[-1][1])} en {MES_LARGO} de 2026', sub=f'Dato {ESTADO_IPC} del INE ({FECHA_IPC})',
  img=[f'IPC: {pc(IPC[-1][1])}', f'{MES_LARGO} de 2026'],
  resumen=[f'El IPC de <strong>{MES_LARGO} de 2026 es del {pc(IPC[-1][1])}</strong> (tasa anual, dato {ESTADO_IPC} del INE), igual que en septiembre y el más alto desde febrero de 2023.',
           'Para no perder poder de compra, un sueldo tendría que subir más o menos lo mismo. <strong>Nadie está obligado por ley a subirlo</strong>: depende de tu convenio o tu contrato.',
           'Las <strong>pensiones</strong> subirán en enero según la media del IPC del año, y los <strong>funcionarios</strong> tienen asegurado un 0,5 % extra.'],
  calculadoras=[('subida-ipc', '📈 Calcula cuánto debería subir tu sueldo'), ('subida-alquiler', '🏠 Cuánto te pueden subir el alquiler'), ('subida-pensiones-2027', '👵 Cuánto subirán las pensiones')],
  cuerpo=lambda: f"""
<h2>📌 ¿Cuál es el IPC actual?</h2>
<p>Según el INE, la tasa anual del IPC en <strong>{MES_LARGO} de 2026 es del {pc(IPC[-1][1])}</strong> ({ESTADO_IPC}, publicado el {FECHA_IPC}). Es la misma que en septiembre y la más alta desde febrero de 2023. La subyacente (sin alimentos frescos ni energía) está en el 3,1 %. Lo que más empuja son los carburantes.</p>
<div class="tabla-wrap"><table class="tabla-festivos tabla-corta"><thead><tr><th>Mes de 2026</th><th>IPC anual</th></tr></thead><tbody>{''.join(f'<tr><td>{m}</td><td><span class="barra-celda" style="--v:{v / 5.5 * 100:.0f}%"></span>{pc(v)}</td></tr>' for m, v in IPC[1:])}</tbody></table></div>
<p class="nota-corta">El IPC de diciembre de 2025 fue del 2,9 %: es el que usan la mayoría de convenios para revisar los sueldos de 2026.</p>
<h2>💼 Qué significa para tu sueldo</h2>
<ul>
<li><strong>Por ley, la empresa no está obligada a subirte el sueldo con el IPC.</strong> Solo si lo dice tu convenio o tu contrato.</li>
<li>Muchos convenios tienen una <strong>cláusula de revisión</strong>: si el IPC del año (normalmente el de diciembre) supera la subida pactada, se cobra la diferencia. Mira la de tu convenio en el boletín de tu provincia o comunidad.</li>
<li>Para no perder poder de compra con un IPC del {pc(IPC[-1][1])}, un sueldo de 28.000 € brutos tendría que pasar a unos <strong>{e(28000 * (1 + IPC[-1][1] / 100))} €</strong>. Calcúlalo con tu sueldo en la <a href="subida-ipc">calculadora de subida por IPC</a>.</li>
</ul>
<h2>🏛️ Funcionarios: el 0,5 % extra</h2>
<p>El Real Decreto-ley 14/2025 subió los sueldos públicos un 1,5 % en 2026 y prevé <strong>un 0,5 % más si el IPC de 2026 llega al 1,5 %</strong>. Con la inflación actual se cumplirá: se aprobaría con el dato del INE de 2026 y se cobraría en el primer trimestre de 2027. Mira las tablas en <a href="sueldo-funcionario-2026">sueldo de un funcionario en 2026</a>.</p>
<h2>👵 Pensiones</h2>
<p>Las pensiones subirán en enero de 2027 según la media del IPC de diciembre de 2025 a noviembre de 2026. Con estos datos, rondaría el {pc(CENTRAL)}: lo explicamos en <a href="subida-pensiones-2027">cuánto subirán las pensiones en 2027</a>.</p>
<h2>⏳ Próximos datos</h2>
<ul><li><strong>IPC definitivo de octubre:</strong> a mediados de noviembre.</li><li><strong>IPC adelantado de noviembre:</strong> a finales de noviembre. Es el último que falta para saber la subida de las pensiones.</li><li><strong>IPC de diciembre</strong> (el de los convenios): adelantado a finales de diciembre y definitivo a mediados de enero de 2027.</li></ul>
<p>Actualizamos este artículo con cada dato nuevo del INE.</p>""",
  faqs=[('¿Cuál es el IPC actual en España?', f'El de <strong>{MES_LARGO} de 2026: {pc(IPC[-1][1])}</strong> de tasa anual (dato {ESTADO_IPC} del INE, {FECHA_IPC}).'),
        ('¿Cuánto es el IPC de septiembre de 2026?', 'Un <strong>4,9 %</strong> de tasa anual, según el INE: seis décimas más que en agosto y el más alto desde febrero de 2023.'),
        ('¿Me tienen que subir el sueldo con el IPC?', 'No por ley. Solo si lo dice tu convenio colectivo o tu contrato; muchos convenios tienen una cláusula de revisión según el IPC de diciembre.'),
        ('¿Cobrarán los funcionarios el 0,5 % extra de 2026?', 'Lo prevé el Real Decreto-ley 14/2025 si el IPC de 2026 llega al 1,5 %. Con la inflación actual, sí; se aprobaría con el dato de 2026 y se cobraría a principios de 2027.')],
  fuentes=f'<a href="https://www.ine.es/dyngs/Prensa/adIPC1026.htm" target="_blank" rel="noopener">INE: IPC adelantado de octubre de 2026</a> (30 de octubre de 2026), {ine("09", "IPC de septiembre de 2026")} y notas de enero a agosto; {boe("BOE-A-2025-24445", "Real Decreto-ley 14/2025")} (art. 2.2).',
  kw='ipc actual, ipc hoy, ipc octubre 2026, ipc adelantado octubre 2026, ipc 2026 españa, inflación octubre 2026'),
]

# ================================================================ PÁGINAS
from plantilla import REVISADO
CAJA_RESUMEN = lambda items: '<div class="respuesta-corta"><span>⚡ En 30 segundos</span><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'
FLECHA = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# Portada de cada artículo: cifra o idea clave grande, icono y color por tema (también es su imagen para compartir y Discover)
PORTADAS = {
    'puente-diciembre-2026': dict(cifra='7 y 8 dic.', texto='Puente de diciembre: dónde es festivo el lunes 7', icono='calendar-days', color=('#0F766E', '#115E59'), alt='La Plaza de España de Sevilla reflejada en el agua del canal'),
    'subida-pensiones-2027': dict(cifra='≈ 3,6 %', texto='Lo que subirían las pensiones en enero de 2027', icono='piggy-bank', color=('#312E81', '#6D28D9'), alt='Dos mujeres mayores sentadas de espaldas en un banco, delante de una puerta antigua'),
    'deduccion-alquiler-renta': dict(cifra='10 %', texto='Del alquiler de tu casa, deducible en la renta', icono='house', color=('#0F766E', '#4F46E5'), alt='Edificios de viviendas con miradores junto a la ría de Bilbao'),
    'elecciones-29n-pensiones-smi-2027': dict(cifra='29-N', texto='Pensiones y SMI 2027: qué pasa con las elecciones', icono='landmark', color=('#4C1D95', '#6D28D9'), alt='Ilustración de un colegio electoral: personas votando en las urnas de unas elecciones generales'),
    'festivos-2027': dict(cifra='12 festivos', texto='El calendario laboral de 2027, ya oficial', icono='calendar-days', color=('#0F766E', '#115E59'), alt='Fuegos artificiales sobre la bahía de La Concha, en San Sebastián, con gente mirando desde la playa'),
    'ipc-actual': dict(cifra='4,9 %', texto='IPC de octubre de 2026 (adelantado)', icono='trending-up', color=('#9A3412', '#BE185D'), alt='Una mano sujeta un billete de 100 euros'),
}
def svg_icono(nombre):
    ruta = os.path.join(RAIZ, '_herramientas', 'iconos', nombre + '.svg')
    import re
    return re.search(r'<svg[^>]*>(.*)</svg>', open(ruta, encoding='utf-8').read(), re.S).group(1)

import unicodedata as _ud
slug_cat = lambda t: _ud.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode().replace(' ', '-')   # «Empleo y paro» → «empleo-y-paro»
FOTOS = os.path.join(AQUI, 'fotos')                                    # fotos originales (Pexels, uso libre), ya recortadas a 1200×630
# Categorías de Novedades y su color (sin verde: es el del calendario). El filtro de la portada y la pill usan este color.
CATEGORIAS = {'Pensiones': '#6D28D9', 'Impuestos': '#2563EB', 'Sueldo': '#DB2777', 'Empleo y paro': '#EA580C', 'Autónomos': '#0E7490', 'Calendario': '#0F766E'}   # Calendario: el mismo verde del botón «Calendario 2027»
COLOR_TEMA = CATEGORIAS

def foto(slug):
    """Ruta de la portada: la foto con filtro (.jpg) si hay foto original; si no, la portada dibujada (.png)."""
    return f'img/novedades/{slug}.jpg' if os.path.exists(os.path.join(FOTOS, slug + '.jpg')) else f'img/novedades/{slug}.png'

def limpia(slug):
    """Foto en blanco y negro SIN la pill (para la web: la pill se pone encima con HTML y así sale igual en todas las tarjetas)."""
    return f'img/novedades/{slug}-foto.jpg' if os.path.exists(os.path.join(FOTOS, slug + '.jpg')) else foto(slug)

def tarjeta(a, texto=True, extra=''):
    """Tarjeta de un artículo, la misma en Novedades, en la portada de la web y en «Más novedades»."""
    color = COLOR_TEMA.get(a['tema'], '#4F46E5')                                    # color de su categoría
    resumen = f'<span>{a["desc"]}</span>' if texto else ''                          # el resumen solo donde hay sitio
    return (f'<a href="{a["slug"]}" class="novedad-tarjeta" data-cat="{slug_cat(a["tema"])}"{extra}>'
            f'<span class="novedad-foto"><img src="{limpia(a["slug"])}" alt="" loading="lazy" width="1200" height="630">'
            f'<span class="novedad-esquina" style="background:{color}"><span>{a["tema"]}</span></span></span>'   # esquina del color de la categoría (el nombre, solo para lectores de pantalla)
            f'<span class="novedad-meta">{larga(a["fecha"])}</span><strong>{a["titulo"]}</strong>{resumen}'
            f'<span class="novedad-leer">Leer el artículo {FLECHA}</span></a>')

def chrome(html, salida):
    tmp = os.path.join(AQUI, '_portada-tmp.html'); open(tmp, 'w', encoding='utf-8').write(html)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--hide-scrollbars', '--window-size=1200,630', f'--screenshot={salida}', 'file://' + tmp], capture_output=True, timeout=60)
    os.remove(tmp)

def imagen(a):
    """Portada 1200×630 (artículo, tarjetas, compartir y Discover). Con foto: foto en blanco y negro + pill con la categoría en su color."""
    carpeta = os.path.join(RAIZ, 'img', 'novedades'); os.makedirs(carpeta, exist_ok=True)
    p = PORTADAS[a['slug']]
    original = os.path.join(FOTOS, a['slug'] + '.jpg')
    if os.path.exists(original):
        color = COLOR_TEMA.get(a['tema'], '#4F46E5')
        html = f'''<!doctype html><meta charset="utf-8"><style>
html,body{{margin:0;width:1200px;height:630px;overflow:hidden}}
body{{position:relative;background:#111}}
.foto{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:grayscale(1)}}   
.pill{{position:absolute;left:56px;top:52px;background:{color};color:#fff;font:700 30px/1 -apple-system,"Helvetica Neue",Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:16px 28px;border-radius:999px;box-shadow:0 8px 24px rgba(0,0,0,.25)}}
</style><img class="foto" src="file://{original}" alt=""><div class="pill">{H.escape(a['tema'])}</div>'''
        png = os.path.join(AQUI, '_portada.png'); chrome(html, png)
        jpg = os.path.join(carpeta, a['slug'] + '.jpg')
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '80', png, '--out', jpg], capture_output=True)
        os.remove(png)
        html_limpio = html.replace(f'<div class="pill">{H.escape(a["tema"])}</div>', '')   # misma foto, sin la pill
        chrome(html_limpio, png)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '80', png, '--out', os.path.join(carpeta, a['slug'] + '-foto.jpg')], capture_output=True)
        os.remove(png)
        vieja = os.path.join(carpeta, a['slug'] + '.png')
        if os.path.exists(vieja): os.remove(vieja)
        return 'https://calculalotuyo.es/' + foto(a['slug'])
    # sin foto: portada dibujada con la cifra clave
    png = os.path.join(carpeta, a['slug'] + '.png')
    p = PORTADAS[a['slug']]
    logo = open(os.path.join(RAIZ, 'favicon.svg'), encoding='utf-8').read()
    html = f'''<!doctype html><meta charset="utf-8"><style>
html,body{{margin:0;width:1200px;height:630px;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;overflow:hidden}}
body{{background:linear-gradient(135deg,{p["color"][0]},{p["color"][1]});color:#fff;position:relative}}
.ico{{position:absolute;right:-40px;bottom:-60px;width:520px;height:520px;opacity:.16}}
.ico svg{{width:100%;height:100%;fill:none;stroke:#fff;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round}}
.tema{{position:absolute;left:80px;top:72px;font-size:26px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;background:rgba(255,255,255,.16);padding:10px 20px;border-radius:999px}}
.cifra{{position:absolute;left:76px;top:170px;font-size:190px;font-weight:800;letter-spacing:-4px;line-height:1}}
.texto{{position:absolute;left:80px;top:390px;width:820px;font-size:44px;font-weight:600;line-height:1.2}}
.marca{{position:absolute;left:80px;bottom:56px;display:flex;align-items:center;gap:16px;font-size:30px;font-weight:700}}
.marca svg{{width:52px;height:52px}}
</style><div class="ico"><svg viewBox="0 0 24 24">{svg_icono(p["icono"])}</svg></div>
<div class="tema">{H.escape(a["tema"])}</div><div class="cifra">{H.escape(p["cifra"])}</div><div class="texto">{H.escape(p["texto"])}</div>
<div class="marca">{logo}<span>CalculaLoTuyo</span></div>'''
    tmp = os.path.join(AQUI, '_portada-tmp.html'); open(tmp, 'w', encoding='utf-8').write(html)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--hide-scrollbars', '--window-size=1200,630', f'--screenshot={png}', 'file://' + tmp], capture_output=True, timeout=60)
    os.remove(tmp)
    return f'https://calculalotuyo.es/img/novedades/{a["slug"]}.png'

def marcado(a, img):
    return json.dumps({'@context': 'https://schema.org', '@type': 'NewsArticle', 'headline': a['titulo'], 'description': a['desc'],
        'image': [img], 'datePublished': a['fecha'] + 'T09:00:00+02:00', 'dateModified': a['actualizado'] + 'T09:00:00+02:00',
        'mainEntityOfPage': f'https://calculalotuyo.es/{a["slug"]}', 'inLanguage': 'es-ES', 'articleSection': a['tema'],
        'author': {'@type': 'Organization', 'name': 'CalculaLoTuyo', 'url': 'https://calculalotuyo.es/sobre-el-proyecto'},
        'publisher': {'@type': 'Organization', 'name': 'CalculaLoTuyo', 'logo': {'@type': 'ImageObject', 'url': 'https://calculalotuyo.es/logo-512.png'}}},
        ensure_ascii=False, indent=1)

def cabeza_extra(s, a, img):
    """Marcado de noticia, imagen grande para Discover y enlace al RSS (se añaden al <head> de la página generada)."""
    extra = (f'    <meta name="robots" content="max-image-preview:large">\n    <meta property="article:published_time" content="{a["fecha"]}T09:00:00+02:00">\n'
             f'    <meta property="article:modified_time" content="{a["actualizado"]}T09:00:00+02:00">\n'
             f'    <link rel="alternate" type="application/rss+xml" title="Novedades de CalculaLoTuyo" href="https://calculalotuyo.es/feed.xml">\n'
             f'    <script type="application/ld+json">\n{marcado(a, img)}\n    </script>\n')
    s = s.replace('</head>', extra + '</head>', 1)
    return s.replace('https://calculalotuyo.es/og-image.png', img)                          # su propia imagen al compartir

import re as _re
minutos = lambda html: max(2, round(len(_re.sub(r'<[^>]+>', ' ', html).split()) / 200))     # tiempo de lectura (200 palabras/minuto)
def con_indice(html):
    """Pone un id a cada <h2> y devuelve (html, índice «En este artículo»)."""
    titulos = []
    def poner(m):
        n = len(titulos) + 1; titulos.append(_re.sub(r'<[^>]+>|^[^\wÀ-ÿ¿¡]+', '', m.group(1)).strip())
        return f'<h2 id="s{n}">{m.group(1)}</h2>'
    html = _re.sub(r'<h2>(.*?)</h2>', poner, html)
    indice = '<nav class="art-indice" aria-label="En este artículo"><span>En este artículo</span><ol>' + ''.join(f'<li><a href="#s{n}">{t}</a></li>' for n, t in enumerate(titulos, 1)) + '</ol></nav>'
    return html, indice

for a in ARTICULOS:
    img = imagen(a)
    cuerpo_html, indice = con_indice(a['cuerpo']().replace('class="tabla-festivos', 'class="tabla-art tabla-festivos'))
    fecha_txt = f'Publicado el {larga(a["fecha"])}' + (f' · actualizado el {larga(a["actualizado"])}' if a['actualizado'] != a['fecha'] else '')
    botones = ''.join(f'<a href="{h}" class="art-boton">{t} {FLECHA}</a>' for h, t in a['calculadoras'])
    otros = ''.join(tarjeta(o, texto=False) for o in [x for x in ARTICULOS if x is not a][:3])
    cuerpo = f'''    <article class="art">
    <header class="art-cabecera"><div class="art-col">{{{{MIGAS}}}}
        <a href="novedades#{slug_cat(a["tema"])}" class="art-tema" style="background:{CATEGORIAS[a["tema"]]}">{a["tema"]}</a>
        <h1>{a["h1"]}</h1>
        <p class="art-entradilla">{a["desc"]}</p>
        <p class="art-firma"><span class="art-logo"><img src="favicon.svg" alt="" width="36" height="36"></span><span><strong><a href="sobre-el-proyecto">CalculaLoTuyo</a></strong><br>{fecha_txt} · {minutos(cuerpo_html)} min de lectura</span></p>
    </div>
    <figure class="art-portada"><img src="{limpia(a["slug"])}" alt="{H.escape(PORTADAS[a["slug"]].get("alt") or (PORTADAS[a["slug"]]["cifra"] + ": " + PORTADAS[a["slug"]]["texto"]))}" width="1200" height="630" fetchpriority="high"></figure>
    </header>
    <div class="art-col art-cuerpo">
        {CAJA_RESUMEN(a["resumen"])}
        {indice}
{cuerpo_html}
        <div class="art-calcula"><h2>🧮 Calcula cómo te afecta</h2><div class="art-botones">{botones}</div></div>
        <p class="art-nota">Información neutral basada en las normas y los datos oficiales citados. No opinamos sobre las medidas: contamos qué dicen y a quién afectan. Puedes revisar las fuentes al final de la página o ver <a href="como-calculamos">cómo trabajamos</a>.</p>
    </div>
    </article>
    <section class="section"><div class="container"><h2 class="bloque-titulo">📰 Más novedades</h2><div class="novedades-lista">{otros}</div></div></section>
'''
    pagina(a['slug'], a['titulo'], a['desc'], a['kw'], [('Novedades', 'novedades'), (a['tema'], None)], cuerpo, a['faqs'], a['fuentes'])
    f = os.path.join(RAIZ, a['slug'] + '.html')
    texto = cabeza_extra(open(f, encoding='utf-8').read(), a, img)          # primero se lee (abrir para escribir lo vaciaría)
    open(f, 'w', encoding='utf-8').write(texto)

# ---- Portada de Novedades: todas las tarjetas iguales, la más reciente primero
d = ARTICULOS[0]
tarjetas = ''.join(tarjeta(a) for a in ARTICULOS)   # todas iguales, la más reciente primero
cuerpo = f'''    <section class="hero-mini"><div class="container">{{{{MIGAS}}}}<div class="hero-badge">📰 Actualidad</div><h1>Novedades<br><span class="highlight">lo que cambia en tu sueldo, tu paro y tus impuestos</span></h1><p>Las noticias que afectan a tu bolsillo, explicadas fácil y con la fuente oficial. Sin opiniones: qué ha pasado, qué cambia para ti y cómo calcularlo.</p></div></section>
    <section class="section"><div class="container">
    <div class="nov-filtro" role="group" aria-label="Filtrar por categoría"><button type="button" class="activo" data-filtro="">Todas</button>{''.join(f'<button type="button" data-filtro="{slug_cat(c)}" style="--c:{col}">{c}</button>' for c, col in CATEGORIAS.items() if any(x["tema"] == c for x in ARTICULOS))}</div>
    <div class="novedades-lista" style="margin-top:20px">{tarjetas}</div>
    <script>
    // Filtro por categoría: enseña solo los artículos de la categoría pulsada (también desde novedades#pensiones)
    (function(){{
        const botones=document.querySelectorAll('.nov-filtro button'), arts=document.querySelectorAll('[data-cat]');
        function filtrar(cat){{
            botones.forEach(b=>b.classList.toggle('activo',b.dataset.filtro===cat));
            arts.forEach(a=>a.hidden=!!cat&&a.dataset.cat!==cat);
        }}
        botones.forEach(b=>b.addEventListener('click',()=>{{filtrar(b.dataset.filtro);history.replaceState(null,'',b.dataset.filtro?'#'+b.dataset.filtro:location.pathname)}}));
        if(location.hash)filtrar(location.hash.slice(1));
    }})();
    </script>
    </div></section>
'''
pagina('novedades', 'Novedades laborales y fiscales 2026 explicadas fácil', 'Lo que cambia en tu sueldo, tu paro, tus impuestos y tu pensión, explicado fácil y con la fuente oficial: pensiones 2027, IPC, deducciones en la renta y más.',
       'novedades laborales, noticias sueldo, pensiones 2027, ipc 2026, renta 2026', [('Novedades', None)], cuerpo,
       [('¿Qué son las Novedades de CalculaLoTuyo?', 'Artículos breves sobre cambios que afectan a tu sueldo, tu paro, tus impuestos o tu pensión, con la fuente oficial y una calculadora para ver cómo te afectan.')],
       'BOE, INE, Seguridad Social y Agencia Tributaria, citados en cada artículo.')
f = os.path.join(RAIZ, 'novedades.html')
s = open(f, encoding='utf-8').read().replace('</head>', '    <link rel="alternate" type="application/rss+xml" title="Novedades de CalculaLoTuyo" href="https://calculalotuyo.es/feed.xml">\n</head>', 1)
open(f, 'w', encoding='utf-8').write(s)

# ---- RSS (lectores de noticias y agregadores)
rfc = lambda f: dt.datetime.strptime(f, '%Y-%m-%d').strftime('%a, %d %b %Y 09:00:00 +0200')
items = ''.join(f'''  <item><title>{H.escape(a["titulo"])}</title><link>https://calculalotuyo.es/{a["slug"]}</link><guid>https://calculalotuyo.es/{a["slug"]}</guid><pubDate>{rfc(a["fecha"])}</pubDate><category>{a["tema"]}</category><description>{H.escape(a["desc"])}</description></item>
''' for a in ARTICULOS)
open(os.path.join(RAIZ, 'feed.xml'), 'w', encoding='utf-8').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
  <title>Novedades de CalculaLoTuyo</title><link>https://calculalotuyo.es/novedades</link>
  <description>Lo que cambia en tu sueldo, tu paro, tus impuestos y tu pensión, con la fuente oficial.</description><language>es-es</language>
{items}</channel></rss>
''')
# ---- Bloque «Novedades» en la portada (las 3 últimas), entre marcas para poder rehacerlo
import re
def poner_bloque(archivo, html, antes_de=None, despues_de=None):
    ruta = os.path.join(RAIZ, archivo); s = open(ruta, encoding='utf-8').read()
    bloque = f'<!-- NOVEDADES -->\n{html}\n<!-- /NOVEDADES -->\n'
    if '<!-- NOVEDADES -->' in s: s = re.sub(r'<!-- NOVEDADES -->.*?<!-- /NOVEDADES -->\n', lambda m: bloque, s, flags=re.S)
    elif antes_de: i = s.index(antes_de); s = s[:i] + bloque + s[i:]
    else: i = s.index(despues_de) + len(despues_de); s = s[:i] + '\n' + bloque + s[i:]
    open(ruta, 'w', encoding='utf-8').write(s)
mini = ''.join(tarjeta(a, texto=False) for a in ARTICULOS[:3])
bloque = f'''    <section class="section-flat" id="novedades-portada"><div class="container">
            <h2 class="bloque-titulo">📰 Novedades</h2>
            <p class="bloque-desc">Lo que cambia en tu sueldo, tu paro y tus impuestos, con la fuente oficial</p>
            <div class="novedades-lista">{mini}</div>
            <a href="novedades" class="calc-group-guide">Ver todas las novedades →</a>
    </div></section>'''
poner_bloque('index.html', bloque, antes_de='    <!-- GUÍAS Y MODELOS')
# En Guías ya no va: Novedades tiene su propio sitio en el menú (22/10/2026). Se quita si quedó de antes.
g = os.path.join(RAIZ, 'guias.html'); t = open(g, encoding='utf-8').read()
open(g, 'w', encoding='utf-8').write(re.sub(r'\n?<!-- NOVEDADES -->.*?<!-- /NOVEDADES -->\n', '', t, flags=re.S))

json.dump([{k: a[k] for k in ('slug', 'titulo', 'desc', 'fecha', 'actualizado', 'tema')} for a in ARTICULOS], open(os.path.join(AQUI, 'lista.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('novedades:', len(ARTICULOS), 'artículos · pensiones 2027 ≈', pc(CENTRAL, 2), '· deducción alquiler 25.000 € ≈', e(ded(21375.0)), '€')

# Sitemap: cada artículo que falte se añade solo (sitemap.py pone luego la fecha buena)
_sm = os.path.join(RAIZ, 'sitemap.xml'); _s = open(_sm, encoding='utf-8').read()
_faltan = [a['slug'] for a in ARTICULOS if f"/{a['slug']}<" not in _s]
if _faltan:
    _s = _s.replace('</urlset>', ''.join(f'    <url><loc>https://calculalotuyo.es/{x}</loc><lastmod>2026-10-23</lastmod><priority>0.8</priority></url>\n' for x in _faltan) + '</urlset>')
    open(_sm, 'w', encoding='utf-8').write(_s)
