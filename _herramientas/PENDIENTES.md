# Pendientes de CalculaLoTuyo

Última actualización: 20/10/2026. Marca con [x] lo que esté hecho.
👩 = lo haces tú · 🤖 = lo hago yo (pídemelo en una sesión)

## 🔜 Ya (esta semana)
- [ ] 👩 Search Console → Sitemaps: volver a enviar `https://calculalotuyo.es/sitemap.xml` (dirección completa).
- [ ] 👩 Search Console → pedir indexación de las páginas clave (unas 10 al día): portada, calendario-laboral-2027, puentes-2027, jubilacion, sueldo-bruto-a-neto-2026, tabla-paro-2026, tabla-indemnizacion-despido, modelos.
- [ ] 👩 Bing Webmaster Tools: pulsar «Verificar» y añadir el sitemap.
- [x] 👩 Decidir la revisión de ciudades → programada los días 1 y 15 de cada mes, a las 10:00, hasta enero (tarea «calculalotuyo-ciudades-fiestas-locales»).

## ✉️ Correo profesional (21/10/2026)
- [x] 👩 Strato → Correo electrónico → crear la redirección de **contacto@calculalotuyo.es** a tu Gmail (el dominio ya usa el correo de Strato). Probar enviando un correo de prueba.
- [x] 🤖 Publicada la web con contacto@calculalotuyo.es (contacto, privacidad y aviso legal), el 21/10/2026.
- [x] 👩 Formulario de contacto activado con contacto@ (FormSubmit) y redirección de Strato a Gmail funcionando (filtro «Desviar a» + «Mantener»; submissions@formsubmit.co en remitentes seguros). Ojo: lo que te envías desde tu propio Gmail no se ve en la bandeja de entrada.
- [ ] 👩 Opcional: en Gmail → Configuración → Cuentas → «Enviar como» contacto@calculalotuyo.es, para responder desde esa dirección (necesita el servidor SMTP de Strato).

## 📣 Conseguir enlaces y visitas (gratis)
- [x] 🤖 Correo para periodistas y blogs de finanzas: borrador en `_herramientas/correo-prensa.md`.
- [ ] 👩 Enviarlo.
- [ ] 👩 Responder en Reddit (r/spain, r/askspain) y foros cuando la pregunta encaje, con el enlace exacto (pásame la pregunta y te escribo la respuesta).
- [ ] 🤖 Imágenes para Pinterest de los modelos y del calendario 2027.

## 💰 AdSense
- [ ] 👩 16/11/2026: revisar la indexación (hay recordatorio programado) y, si la mayoría de páginas están indexadas, pedir de nuevo la revisión de AdSense.
- [ ] 👩 Cuando te aprueben: AdSense → Anuncios → Por unidad de anuncio → crear 3 unidades «de display»: «después del resultado», «mitad del texto» y «antes de preguntas». Pásame los códigos.
- [ ] 🤖 Colocar esas 3 unidades en los huecos ya preparados de todas las páginas (con la altura reservada para que la página no salte).
- [x] 🤖 22/10/2026: AdSense y su aviso de cookies cargan al primer gesto (o a los 10 s) desde site.js; la verificación queda con la meta google-adsense-account y ads.txt. Si AdSense pone pegas en la revisión, volver a ponerlo en el <head> (quitar la línea de seo-final.py).
- [ ] 👩 En AdSense, anuncios automáticos: activar solo el anuncio fijo de abajo en el móvil («de anclaje») y desactivar los de pantalla completa («viñetas»).

## 📅 Calendario
- [ ] 🤖 Añadir las 10 ciudades pendientes según publiquen sus boletines (diciembre–enero): Cataluña (7: Girona, Lleida, Tarragona, L'Hospitalet, Badalona, Terrassa, Sabadell; la orden de festes locals de 2026 salió el 11/12/2025) y Madrid (3: Móstoles, Alcalá de Henares, Getafe; la de 2026 salió en el BOCM del 12/12/2025). A 15/12/2026 ninguna de las dos está publicada. Datos en `_herramientas/calendario/fiestas-locales-2027.json`; luego `sh _herramientas/regenerar.sh`.
- [ ] 🤖 (15/12) Añadida Pamplona: 29 de noviembre (BON n.º 243 de 4/12/2026, Resolución 584/2026) y 3 de diciembre (BON n.º 103 de 28/5/2026, Resolución 232/2026). Hecha en local; falta el OK de Tania para publicar. Como las demás ciudades, sin sitemap (están en noindex para Google) y con aviso a Bing por IndexNow al publicar.
- [x] 🤖 (01/12) Añadidas 11: Huesca, Teruel y Zaragoza (BOA n.º 230 de 27/11/2026), Santander (BOC n.º 224 de 20/11/2026), Albacete (BOP n.º 137 de 25/11/2026), Ciudad Real (BOP n.º 202 de 20/10/2026), Cuenca (BOP n.º 130 de 13/11/2026), Guadalajara (BOP n.º 221 de 18/11/2026), Toledo (BOP n.º 203 de 22/10/2026), Burgos (BOP n.º 202 de 23/10/2026; el anexo es una imagen, por eso no salía al buscar) y Castellón (BOP n.º 136 de 10/11/2026). Comprobadas una a una el 01/12: 9 en su boletín; Cuenca y Castellón, en prensa (la web del BOP no dejó leerlo). Publicadas el 01/12. Pamplona: el BON n.º 201 de 9/10/2026 solo es el calendario de oficinas municipales, no vale.
- [x] 🤖 (15/11) Añadidas 7: Ceuta (BOCCE n.º 6.666 de 3/11/2026), Alicante y Elche (BOP de Alicante n.º 210 de 4/11/2026), Vitoria-Gasteiz (BOTHA n.º 116 de 9/10/2026), Bilbao (BOB n.º 181 de 22/9/2026), San Sebastián (BOG n.º 187 de 1/10/2026) y Valladolid (BOP de Valladolid n.º 204 de 23/10/2026). Comprobadas una a una el 01/12: 9 en su boletín; Cuenca y Castellón, en prensa (la web del BOP no dejó leerlo). Publicadas el 01/12 (200 comprobado); ya están en el sitemap. Aviso a Bing con IndexNow el 03/12. Burgos capital: aprobadas por el Ayuntamiento, pero sin boletín encontrado (según una web no sale en el BOP n.º 145 de 4/8/2026, sin comprobar); Pamplona solo tiene el 3 de diciembre común (falta su otra fiesta).
- [x] 🤖 (02/11) Añadidas Andalucía (10, BOJA n.º 210 de 29/10/2026) y Extremadura (2, DOE n.º 207 de 27/10/2026). Los boletines solo dan fechas, así que salen como «Fiesta local». Ojo: `regenerar.sh` no mete las ciudades nuevas en `sitemap.xml`; hay que añadirlas a mano detrás de Logroño.
- [x] 🤖 (02/11) Publicadas las 12 ciudades nuevas (200 comprobado y aviso a Bing con IndexNow).
- [ ] 🤖 Octubre de 2027: calendario 2028 cuando el BOE publique las fiestas.

## 🧾 Renta (la de 2026, que se presenta en abril–junio de 2027)
- [x] 🤖 Página «¿Tengo que hacer la renta?» con comprobador (`obligado-a-declarar-renta`, generador `_herramientas/renta/gen-renta.py`, límites en `datos-2026.js` → `renta`). Hecha el 20/10/2026.
- [x] 🤖 Menú ordenado: «Calculadoras» (panel con grupos) · Renta · Guías · Modelos · Calendario 2027. Se cambia en `_herramientas/menu.py`.
- [ ] 🤖 Vigilar si el Congreso convalida el Real Decreto-ley 29/2026 de vivienda (BOE 7/10/2026; plazo de unos 30 días hábiles, hacia mediados de noviembre). Para la renta de 2026 añade una deducción del 10 % por alquiler de vivienda habitual y cambia el 1,1 % de las viviendas vacías; desde 2027, una escala nueva (1,1 / 1,5 / 2 / 3 %). Ojo: el anterior (RDL 26/2026) lo derogó el Congreso.
- [ ] 🤖 Noviembre–febrero: calculadora «¿Me sale a pagar o a devolver?» (escala estatal + las 17 autonómicas, comprobadas en sus boletines) y convertir «Renta» del menú en desplegable.
- [ ] 🤖 Marzo de 2027: fechas exactas de la campaña (las publica la Agencia Tributaria) y repaso de la página.

## 🎄 Navidad (hecho el 20/10/2026)
- [x] 🤖 `loteria-navidad-hacienda` (calculadora) y `paga-extra-navidad-2026`. Generador `_herramientas/navidad/gen-navidad.py`.
- [ ] 🤖 Noviembre: comprobar los importes de los premios en el programa oficial de Loterías y Apuestas del Estado (ahora salen de prensa; el impuesto sí está comprobado en el BOE).
- [ ] 🤖 Enero de 2027: adaptar la página de la lotería a El Niño (6 de enero) y cambiar la paga extra a 2027.

## 🧭 Mejoras de uso (hecho el 20/10/2026)
- [x] «Respuesta rápida» arriba de 18 calculadoras (`_herramientas/respuestas.py`: revisar las cifras en enero).
- [x] «¿Y ahora qué?», botón «Guardar en PDF» y recordar el sueldo entre calculadoras (en `site.js`).
- [x] Más fácil de usar: el paro pide el sueldo (no la base reguladora), «Más opciones» en 10 formularios y palabras normales (`_herramientas/formularios.py`), formulario más arriba en el móvil y portada un 32 % más corta.
- [x] Iconos propios en vez de emojis (`_herramientas/iconos.py` + `iconos.svg`), página `como-calculamos`, informe con marcado Dataset (licencia CC BY 4.0) y botón «Compartir imagen» en los resultados (21/10/2026).
- [x] Pruebas automáticas: `node _herramientas/pruebas/pruebas.js` (las lanza regenerar.sh). 10 casos calculados a mano + 17 «fotos». En enero, tras cambiar las cifras, las fotos avisarán: revisar cada cambio y, si está bien, `node _herramientas/pruebas/pruebas.js --foto`.
- [ ] 👩 Prueba con 3–5 personas que no sean del sector, en el móvil y sin ayudarlas: «te despiden tras 5 años cobrando 1.800 €, ¿cuánto te toca?» y «¿cuánto paro cobrarías?». Apunta dónde se atascan.

## ⚡ Velocidad (21/10/2026)
- Lighthouse en el móvil: 70–78 con el aviso de cookies de Google, 99–100 sin él. La web va bien; lo que pesa es el aviso de Google (solo sale la primera visita). Volver a medir cuando AdSense apruebe la web.

## 📰 Novedades (sección creada el 22/10/2026, generador `_herramientas/novedades/gen-novedades.py`)
- [ ] 🤖 30/10: IPC adelantado de octubre → actualizar «subida-pensiones-2027» e «ipc-septiembre-2026-sueldo» (cambiar `actualizado` y la tabla `IPC`).
- [ ] 🤖 Mediados de noviembre: ¿convalida el Congreso el RDL 29/2026? → actualizar «deduccion-alquiler-renta».
- [ ] 🤖 Mediados de diciembre: IPC de noviembre → porcentaje definitivo de las pensiones de 2027.
- [ ] 🤖 1–2 artículos nuevos por semana: SMI 2027, cuotas de autónomos 2027, calendarios de ciudades, novedades de enero… siempre con fuente oficial y sin opinar.

## 🗓️ Enero de 2027 (hay tarea programada el 11/01)
- [ ] 🤖 Límites de la renta en `datos-2026.js` → `renta` (si cambian) y escala de rentas imputadas de 2027 si se convalida el RDL 29/2026.
- [ ] 🤖 Cifras de 2027 en `datos-2026.js` (SMI, IPREM, cotizaciones, bases, pensión máxima) y `irpf-2026.js`.
- [ ] 🤖 Regenerar sueldos, paro, despido, jubilación, informe y modelos (`sh _herramientas/regenerar.sh`) y cambiar «2026» por «2027» en los textos.
- [ ] 🤖 Actualizar las cifras de `llms.txt` y la plantilla de nómina (tipos de cotización).
- [ ] 🤖 Hacerlo en los primeros días de enero: quien publica antes las cifras nuevas se lleva el tráfico.

## 🧱 Contenido nuevo (por orden de prioridad)
- [x] 🤖 `sueldo-funcionario-2026`: tablas oficiales de Hacienda por grupo (20/10/2026). Generador `_herramientas/funcionarios/`. En enero, con la tabla de 2027.
- [ ] 🤖 «¿Cuánto cobra un/a…?» por profesión: en octubre de 2026 no hay tabla oficial del complemento específico (policía, etc.). Revisar si Interior o las comunidades la publican.
- [ ] 🤖 Novedades 2027 (SMI 2027, pensiones 2027, cambios laborales), en diciembre y enero.
- [x] 🤖 (23/10) Guías «Qué hacer si…»: me despiden, me quedo en paro, me pongo de baja, voy a tener un hijo (`_herramientas/que-hacer/gen-que-hacer.py`).
- [ ] 🤖 Tablas salariales por convenio (hostelería, comercio, limpieza, metal…): mucho tráfico, pero mucho mantenimiento.

## 💼 Más ingresos (más adelante)
- [ ] 👩 Buscar un despacho de abogados laboralistas colaborador → 🤖 formulario de contacto en las páginas de despido y finiquito.
- [ ] 👩 Darte de alta en programas de afiliados (gestorías para autónomos, renta, cuentas nómina) → 🤖 colocar los enlaces marcados como «patrocinado».
- [ ] 🤖 Calendario 2027 imprimible con el logo de la empresa (producto de pago).
- [ ] 👩 Cuenta de Google Ads solo para usar el Planificador de palabras clave (sin campañas).
- [ ] Con más de unas 20.000 visitas al mes: pasar a Ezoic y, más adelante, a Mediavine o Raptive.
- [ ] Más adelante: chat con IA que solo responda con las páginas de la web y cite la fuente.

## Informe técnico externo (22/10/2026)
- [x] `regenerar.sh` se para si un paso falla (set -e, pruebas sin `| tail -1`) y avisa con ❌.
- [x] Las pruebas ya no se callan los errores de una calculadora y comprueban los enlaces internos rotos de todas las páginas.
- [x] Accesibilidad: «Saltar al contenido», marco visible con el tabulador (:focus-visible) y sin animaciones si se pide (prefers-reduced-motion).
- [x] Portada: «21 calculadoras» (antes 16).
- [ ] Más adelante: CI con GitHub Actions, cabecera/pie sin sacarlos de vacaciones.html, renombrar datos-2026.js en enero.

## Diseño de apartados (anotado el 22/10/2026, revisar)
- [x] (23/10) Ejemplos con pasos en filas y resultado destacado; tablas `info-table` con marco, cabecera y filas alternas; listas numeradas como pasos con número en círculo. Antes: algunas páginas (p. ej. `paro`, bloque de ejemplo «Pedro» y tabla de «Duración») tienen apartados con poco diseño: texto muy apilado (líneas de cálculo pegadas, sin aire) y tablas de dos columnas anchas y sosas.
- [ ] Ideas: ejemplo con pasos en filas separadas y el resultado destacado; tablas con columnas más compactas, cifras alineadas y alguna marca visual (barra o fila resaltada). Revisar el resto de calculadoras y guías con el mismo criterio.

## Enlaces que se vuelven botón (anotado el 23/10/2026, no urgente)
- [x] (23/10) Unificados como texto con flecha. Antes: al pasar el ratón, algunos enlaces de «ver todo» no cambian y otros se convierten en botón con borde (p. ej. «Ver todas las novedades →» es texto, «Ver los 14 modelos →» es botón). Unificar: que ninguno forme botón (mismo estilo de enlace con flecha en toda la web). Revisar `.calc-group-guide`, `.chip-mas` y similares.

## Auditoría externa SEO/GEO/monetización (23/10/2026)
- [x] Despido: el tramo de 45 días ya no se cuenta hasta el 12/02/2012 si el despido fue anterior (prueba añadida).
- [x] Sueldo neto con 14 pagas: «/paga» (media) + desglose «cada mes ≈ X € y 2 pagas extra de ≈ Y €».
- [x] H1 de sueldo neto descriptivo («Calculadora de sueldo neto 2026»).
- [x] Redondeo de los generadores igual que la calculadora (2.962,5 → 2.963).
- [x] Texto del buscador más corto (no se corta en el móvil).
- [ ] 👩 Aviso de cookies: el mensaje RGPD está creado y publicado en AdSense (desde el 14/10), pero Google aún responde «sin mensaje» (NOT_CONFIGURED), casi seguro porque la web no está aprobada todavía. Tras la aprobación de AdSense: probar en incógnito (scroll o 10 s) que sale, que «Aceptar»/«No aceptar» funcionan y que «Gestionar cookies» del pie lo reabre. Mientras tanto no se guardan cookies de anuncios ni analítica (todo denegado por defecto).
- [x] (23/10) Proyecto de Netlify borrado: la dirección antigua da 404 y los buscadores la irán quitando solos (no es tuya en Search Console, no hace falta hacer nada).
- [x] (23/10) Comprobación completa del motor de IRPF y cotizaciones contra el BOE (arts. 19, 20, 57–60 LIRPF; 81, 83, 85, 86 RIRPF; Orden PJC/297/2026): todo coincide. Anotado en «Cómo calculamos».

## AdSense rechazado (24/10/2026): «Su cuenta no se ha aprobado · Debe solucionar varios problemas»
- [x] Consolidadas 49 páginas de plantilla casi iguales en sus tablas (`_herramientas/consolidar.py`): sueldos de 40 a 12, «paro con X €» y «despido con X años» → tablas. Sitemap: 182 → 133 URLs; las de plantilla bajan del 55 % al 38 %. Las direcciones antiguas llevan a la tabla (noindex + canonical).
- [ ] 👩 Leer el motivo exacto: correo de AdSense y AdSense → Centro de políticas. Pásamelo.
- [ ] 👩 NO volver a enviar enseguida: esperar 2–3 semanas a que Google vuelva a rastrear (pedir indexación de la portada y reenviar el sitemap en Search Console ya).
- [x] (24/10) Las 12 páginas de sueldo tienen «Si te suben el sueldo» (tabla y pregunta propias de cada sueldo). Los calendarios por comunidad ya tenían contenido propio (sus festivos, días laborables y puentes).

## Enero 2027: pasar de 2026 a 2027 sin perder posiciones (anotado el 02/11/2026)
- [ ] 🤖 Mantener las direcciones que llevan «2026» (tabla-paro-2026, sueldo-bruto-a-neto-2026, tramos-irpf-2026, smi-2026, iprem-2026…): actualizar contenido y títulos en la MISMA URL, o crear la de 2027 y llevar la de 2026 a ella. No dejar dos páginas casi iguales.
- [ ] 🤖 **Cuando AdSense apruebe la web:** en site.js poner `AVISO_PROPIO=false` (aviso de cookies propio solo para Analytics, puesto el 02/11/2026). Si no, saldrían dos avisos. Comprobar luego en incógnito que sale el de Google.
- [ ] 🤖 **Anuncios, cuando AdSense apruebe la web:** nunca entre el título y la calculadora (mejor tras el resultado); dejar espacio entre el anuncio y los botones/campos para evitar clics sin querer; que no se parezcan a las tarjetas de calculadora; no saturar una zona; en la portada, los mínimos.
- [ ] 🤖 **Enero 2027:** en la portada («Respuestas rápidas») volver a poner «Paro máximo» (paro-maximo-minimo-2026) y «Salario mínimo» (smi-2026) en lugar de la paga de Navidad y la Lotería (puestas por temporada el 03/11/2026). Y revisar si ya salieron las fiestas locales 2027 de Zaragoza, Bilbao y el resto de ciudades pendientes (fiestas-locales-2027.json).
- [ ] 💡 **Idea a futuro (cuando AdSense apruebe la web y tenga tráfico):** versión en inglés para extranjeros que trabajan en España, empezando por las calculadoras más buscadas («net salary calculator Spain», «Spain income tax calculator», finiquito/despido). No traducir antes: ley española, y la traducción masiva puede contar como «contenido de poco valor» para AdSense.
- [x] **SEO + GEO (04/11/2026):** caída de impresiones desde el 25/10 = efecto «web nueva» (no la mudanza). Hecho: IPC actual en subida-ipc, cifra en el título de pensiones, IPREM 2027, artículo «Puente de diciembre 2026», vuelven las 13 páginas «despido con X años» (estaban en el top 10) con bloque de años y meses, `enlaces-internos.py`, llms.txt y robots.txt para buscadores con IA.
- [ ] 🤖 Cada mes: IPC nuevo en `sueldos/tablas-irpf-ipc.py` (IPC_ULTIMO), `respuestas.py` (subida-ipc) y `novedades/gen-novedades.py` (lista IPC y MES_LARGO/ESTADO_IPC/FECHA_IPC del artículo /ipc-actual).
- [ ] 🤖 Cada mes (a mediados): IRAV nuevo del INE en `alquiler/gen-alquiler.py` (IRAV, PUBLICADO_IRAV, SIGUIENTE_IRAV) e IPC en su lista. Si el Congreso NO convalida el RDL 29/2026, quitar el tope del 2 % de la calculadora del alquiler y de `respuestas.py`.
- [ ] 👩 **AdSense (5.º rechazo, 05/11/2026):** NO reenviar hasta el 5–10/12/2026. Hasta entonces, ninguna página nueva; solo mejorar las que tienen visitas. Hecho para la revisión: 35 calendarios de ciudades con noindex (`calendario/noindex-ciudades.py`) y 36 páginas de traslado cambiadas por 301 (`_redirects`, lo escribe `consolidar.py`). Cuando aprueben: quitar `noindex-ciudades.py` de regenerar.sh.
- [ ] 👩🤖 Hacia el 20/12/2026: ¿tiene impresiones `consumo-radiador-electrico` en Search Console? Si sí, seguir con la familia «Hogar» (lavadora, aire acondicionado, coche eléctrico); si no, dejarla. Revisar también coste-trabajador, sueldo-por-horas y calculadora-iva.
- [x] (10/12) 🤖 9/12/2026: quitado (sustituido por festivos-2027) el puente de diciembre de los enlaces de `enlaces-internos.py` (ya habrá pasado).
- [x] **Mudanza a Netlify (hecha el 04/11/2026):** web en Netlify (proyecto calculalotuyo), DNS en Strato: A 75.2.60.5, CNAME www → calculalotuyo.netlify.app, sin AAAA. GitHub Pages desactivado. Cada push a main publica solo.

## Revisión «como Google» antes de volver a pedir AdSense (5/11/2026)
- **Riesgo principal: páginas en serie.** 12 «X euros brutos en netos» (plantilla 100 % igual, solo cambian las cifras;
  casi 0 impresiones) y 13 «indemnización despido X años» (85 % iguales, pero posición 4-9 en Google).
  Todas creadas el mismo día (19/10). Propuesta: noindex a las 12 de brutos; las de despido se quedan.
- Calendarios de comunidades (19): se parecen un 56 %, normal (festivos distintos). Se quedan.
- Sin problemas: enlaces rotos 0, aviso legal con titular/NIF/domicilio, privacidad y cookies mencionan AdSense,
  ads.txt bien, huecos de anuncio ocultos (no se ven cajas vacías), 404 propia.
- Lo demás es antigüedad: el dominio tiene semanas. Reenviar entre el 5 y el 10/12.
- HECHO 5/11: noindex a las 12 de brutos (_herramientas/sueldos/noindex-brutos.py). Volver a indexar tras la aprobación.
- HECHO 5/11: arreglado irpf.html, que tenía 149 preguntas en el marcado FAQPage (13 repetidas ~11 veces cada una).

## Search Console 12/11/2026: Google ha sacado casi toda la web del índice
- Indexadas: 17. «Rastreada: actualmente sin indexar»: 118 (salto de golpe el ~25/10). «Descubierta sin indexar»: 44.
- Las impresiones caen a casi 0 el mismo 25/10. 3 clics en 3 meses. Posición media 55.
- Sin acciones manuales; técnico correcto (200, canónicas bien, sin noindex, netlify.app y www redirigen con 301).
- Enlaces externos: 1 (taniadeazevedo.es).
- Causa probable: dominio nuevo, cero enlaces y ~180 páginas publicadas y cambiadas en 10 días (19-24/10, muchas de plantilla).
  Google clasifica la web como de poco valor y deja de indexarla. Seguramente es también el motivo de AdSense: no aprueba una web que Google no indexa.
- Plan: no tocar la estructura; pedir indexación a mano de las ~10 mejores; conseguir enlaces y menciones;
  no reenviar AdSense hasta tener 60-80 páginas indexadas.
- HECHO 12/11: sitemap reenviado (Google no lo leía desde el 28/10) y pedida la indexación de 10 páginas:
  sueldo-neto, irpf, despido-improcedente, finiquito, paro, calendario-laboral-2027, baja-medica, jubilacion,
  subida-pensiones-2027, cuota-autonomos. La portada ya estaba indexada. Su último rastreo era del 14-28/10,
  antes de las mejoras del 5/11. Revisar hacia el 19/11; si siguen fuera, pedir otras 10.
- 17/11: nada se mueve. 17 indexadas, 119 «rastreada sin indexar». Google volvió a visitar sueldo-neto y
  despido-improcedente el 12/11 (ya mejoradas) y siguió sin indexarlas → es confianza en el dominio, no rastreo.
  Sitemap leído el 12/11 sin problemas.
- HECHO 17/11: poda publicada (_herramientas/noindex-poda.py): 40 páginas fuera del índice, sitemap 96 URLs.
  Revisar Search Console hacia el 1/12. Cuando las principales estén indexadas, quitar la poda por grupos
  (primero los calendarios de comunidades, que tienen búsquedas en diciembre-enero).
- 25/11: sigue en 17 indexadas. «site:calculalotuyo.es» en Google solo muestra la portada. Google rastrea ~7 URLs al día
  (617 en 90 días) y no ha vuelto a sueldo-neto desde el 12/11. Sin problemas de servidor.
- HECHO 25/11: temas de diciembre. Portada: atajos SMI 2027 / festivos 2027 / Semana Santa 2027 (fuera los que iban
  a páginas podadas). smi-2026 cubre el SMI 2027 (1.286 €, RD 1013/2026). Títulos nuevos en lotería y paga extra.
  HECHO 25/11 (publicado e indexación pedida): smi-2026, loteria-navidad-hacienda, paga-extra-navidad-2026, calendario-laboral-2027,
  festivos-2027, puentes-2027 y la portada. paga-extra: Google ni la conocía. Revisar ~2/12.

## Bing Webmaster (26/11/2026) — Bing sí trae visitas
- 20/10–24/11: 30 clics y 1.100 impresiones (Google: 3 clics). Sitemap reenviado el 26/11 (no lo leía desde el 19/10).
- Páginas que más funcionan: modelo-carta-baja-voluntaria (146 impr., 9 clics), subida-pensiones-2027 (105/4),
  calendarios de CIUDADES (Valencia 83, Gijón 78, A Coruña 56, Oviedo 46/4 clics, Vigo 34…) y modelo-plantilla-nomina (43/5).
- Ojo: los calendarios de ciudades y comunidades están en noindex (noindex-ciudades.py y noindex-poda.py), así que
  Bing también los irá quitando. Son ~40 % de las impresiones de Bing.

## 30/11/2026: calendarios de vuelta al índice y datos corregidos
- Los 60 calendarios (ciudades y comunidades) vuelven a ser indexables y al sitemap (calendario/sitemap-calendarios.py).
  Siguen en noindex: 12 de brutos, 13 de despido por años y 8 cortas.
- Coste del noindex en Bing: las cifras de los calendarios se quedaron clavadas entre el 26 y el 30/11. Eran el 29 % de
  las impresiones y el 25 % de los clics (la nota del 26/11 decía ~40 %: estaba mal).
- Corrección: el 5/11 NO había 115 páginas indexadas; el gráfico de Google cae a 17 hacia el 25/10 y no se mueve desde entonces.
- Errores publicados el 5/11 y corregidos: modelo 037 (suprimido), 15 días fuera de España (son 30), alta del INSS (la baja se
  prorroga, no hay que reincorporarse). El resto de ampliar-guias.py está SIN contrastar del todo con el BOE: revisarlo.
- Bing 20/10–28/11: 40 clics y 1.300 impresiones. modelo-carta-baja-voluntaria: 18 clics de 40.
- HECHO 30/11: los 9 textos de ampliar-guias.py contrastados con el BOE (ET, LGSS, LRJS, LISOS, RIRPF, RD 625/2014, RD 1430/2009, LETA…)
  y la Seguridad Social; 28 cambios. Sin fuente legal directa (consejos o jurisprudencia): antigüedad con contratos encadenados,
  comisiones de los últimos 12 meses y lo del finiquito firmado.
- HECHO 30/11: modelo-carta-baja-voluntaria con 3 versiones más (sencilla, sin preaviso, fijo discontinuo) en Word y PDF (modelos/gen-variantes.py). Mirar en Bing hacia el 15/12: partía de 240 impresiones y 18 clics.

## Cambio de Gobierno (30/11/2026)
- Artículo elecciones-29n-pensiones-smi-2027 → «Cambio de Gobierno»; IPC de noviembre 4,1 %; pensiones 3,5 % (anunciado); IRAV de octubre 2,57 %;
  RDL 29, 37 y 38/2026 convalidados; permisos (RDL 42/2026) y Verifactu (RDL 43/2026) PENDIENTES DE CONVALIDAR: revisar el BOE cada semana y,
  si se rechazan, deshacer guia-permisos, modelo-permiso-retribuido, guia-nacimiento, que-hacer-si-voy-a-tener-un-hijo, facturas y guia-autonomos.
- ~15/12: IPC definitivo. 23/12: se constituyen las Cortes. Enero: pensiones en el BOE.
- HECHO 15/12 (tarea automática, EN LOCAL, sin publicar): IPC definitivo de noviembre 4,0 % (adelantado 4,1 %; subyacente 2,6 %).
  Media dic–nov 3,517 % → pensiones siguen en 3,5 % (SUBIDA y datos-2026.js sin tocar). IRAV de noviembre 2,32 %.
  Cambian: ipc-actual, subida-pensiones-2027, elecciones-29n, subida-ipc, subida-alquiler, novedades, llms.txt, feed, sitemap, buscar.json.
  Falta: su OK para push + IndexNow.
- 1/1/2027: cambiar el motor de retenciones (art. 85.3 RIRPF, minoración de hasta 1.033,58 €, RDL 38/2026) y el SMI.
- HECHO 01/12: RDL 39/2026 leído (salvo auditorías, registro y contratos públicos) y llevado a guia-contratos y modelos.
- HECHO 01/12: modelo-plantilla-nomina.
- PUBLICADO 30/11. Search Console: sitemap reenviado (no lo leía desde el 12/11) e indexación pedida de 10: elecciones-29n, subida-pensiones-2027,
  guia-permisos, guia-nacimiento, ipc-actual, sueldo-funcionario-2026, modelo-carta-baja-voluntaria, smi-2026, subida-alquiler y portada.
  Ojo: smi-2026 se rastreó el 25/11 (con el SMI 2027 ya puesto) y Google siguió sin indexarla. Google no conocía guia-permisos ni guia-nacimiento.
- Bing Webmaster: sitemap reenviado y enviadas las URL del cupo diario (100): 60 calendarios y las 40 principales. Mirar hacia el 7/12.
- Indexadas a 30/11: Google 17 en el informe (datos del 27/11; 5 de ellas ya las quitamos nosotros: 3 redirigen/tienen noindex…), y solo la portada en «site:».
  Bing: 102 indexadas (Site Explorer). Lo dicho el 26/11 de que Bing no tenía ninguna era falso.
- 01/12: plantilla-nomina con el modelo oficial (modelos/gen-nomina-oficial.py: Excel con fórmulas y PDF) y tope de base en el Excel antiguo.
  Partía de 47 impresiones y 5 clics en Bing. En enero: cambiar TIPOS y BASE_MAX, y el tope del Excel sencillo (gen-modelos.py).
- 01/12: factura (3 versiones), registro de jornada (2027 y tiempo parcial; corregido el turno de noche) y vacaciones (3 cartas). Excel con modelos/gen-plantillas-extra.py (cada año: ANO). Sin datos previos en Bing.

## Google: caída del 25/10 y calendarios solo para Bing (10/12/2026)
- Search Console: de ~300 impresiones al día hasta el 24/10 a 0–2 desde el 25/10 (justo tras publicar unas 150 páginas de plantilla). Sin acción manual. 17 indexadas, 122 «rastreada sin indexar».
- Las 633 impresiones de la calculadora de IRPF (posición ~55) son todas de antes del 25/10.
- [x] (10/12) 52 calendarios de ciudades con `<meta name="googlebot" content="noindex, follow">` y fuera del sitemap (`calendario/solo-bing.py`); siguen en Bing con anuncios y firma. Sitemap 167 → 115 URLs.
- [ ] 🤖 ~10/1/2027: ¿suben las páginas indexadas o las impresiones diarias en Google? Si no, valorar más poda (modelos casi iguales, artículos cortos).
- [ ] 👩 Entrar en Bing Webmaster para poder revisar qué páginas traen visitas.

## Sueldo neto e IRPF con 2027 (10/12/2026)
- [x] Selector «¿De qué año?» en sueldo-neto e irpf. Desde el 1/1/2027 sale 2027 elegido solo (`ANIO_POR_DEFECTO` en datos-2026.js).
- Cifras 2027 en `DATOS_2027` (datos-2026.js), comprobadas en el BOE: SMI 18.004 €; rebaja de la retención de hasta 1.033,58 € (RDL 38/2026, art. 85.3 RIRPF); MEI 0,17 %; solidaridad 0,23/0,25/0,29 %.
- [ ] 🤖 ~15/12: IPC definitivo de noviembre. Si la subida de pensiones no es 3,5 %, cambiar el 1.047 de la base máxima estimada.
- [ ] 🤖 Finales de diciembre o enero: comprobar con el algoritmo de retenciones 2027 de la Agencia Tributaria (1) el orden rebaja → tope del 43 % y (2) si los temporales con cuota 0 tras la rebaja llevan el 2 % mínimo (ahora NO).
- [ ] 🤖 Orden de cotización 2027: base máxima real (`baseMaximaMes`, quitar `baseMaximaProvisional`).
- [ ] 🤖 1/1/2027: las pruebas mostrarán ⚠️ en sueldo-neto e irpf (pasan a calcular 2027): revisar y `node _herramientas/pruebas/pruebas.js --foto`. Pasar también neto-a-bruto, coste-trabajador, sueldo-por-horas y reducción de jornada a 2027.

## Bing (10/12/2026, datos hasta el 8/12): 109 clics y 4.000 apariciones; de 2–3 clics al día a 10–14 desde el 1/12
- Carta de baja voluntaria: 67 clics (posición 4). Plantilla de nómina: 13. Calendarios de ciudades (Oviedo, A Coruña, Gijón, Valencia, Vigo…): sí traen visitas.
- Títulos cambiados por CTR bajo: iprem-2026 (590 apariciones, 2 clics) y subida-pensiones-2027 (274, 5 clics). [ ] Revisar ~24/12.
- [x] (14/12) Sueldo neto e IRPF: 2027 marcado como «provisional» (selector, desglose, descripción y pregunta).
- [ ] 🤖 Cuando se compruebe con el algoritmo 2027 de la Agencia Tributaria y la Orden de cotización: quitar «provisional» de irpf.html, sueldo-neto.html y titulos.py.

## BOE, revisión del 14/12/2026
- Sin convalidar todavía: RDL 42/2026 (permisos) y RDL 43/2026 (autónomos y Verifactu; la prensa lo llama «prórroga del impuesto a la banca»). La Diputación Permanente los vota el 22/12 (prensa, 14/12), junto con el decreto de pensiones que el Consejo de Ministros prevé aprobar el 15/12.
- [ ] 🤖 22-23/12: mirar el resultado. Si se convalidan, quitar «pendiente de convalidar» (guia-permisos, guia-nacimiento, facturas, guia-autonomos, modelo-permiso-retribuido, modelo-solicitud-reduccion-jornada, que-hacer-si-voy-a-tener-un-hijo, elecciones-29n). Si se rechazan, volver a las reglas anteriores en esas mismas páginas.
