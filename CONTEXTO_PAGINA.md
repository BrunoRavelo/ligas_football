# Contexto de la página «Ligas de football»

*Última actualización: 18 de diciembre de 2026*

## 1. Qué es y para qué sirve

Página estática para GitHub Pages que reúne los informes de ligas del proyecto «Ligas de Football» (ver `contexto.md`). Perfil de referencia: DL mexicano de ONEFA 14 grandes, sin selección nacional, 1.78 m, 100 kg; en el extranjero necesita que le cubran gastos o le paguen.

**Advertencia permanente:** los informes se obtuvieron con otra IA y deben verificarse. La página lo indica en un aviso arriba y cada ficha tiene una casilla «Verificado» (se guarda en el navegador, `localStorage`).

## 2. Archivos

| Archivo | Función |
|---|---|
| `plantilla.html` | Página completa: estilos, datos resumidos (JS) y lógica. Aquí se edita todo lo curado a mano. |
| `build.py` | Convierte los `.md` de cada liga a HTML y los inyecta en la plantilla para producir `index.html`. |
| `index.html` | Resultado final que se sube a GitHub Pages. No se edita a mano: se regenera. |
| `fuentes/` | Carpeta con los `.md` de los informes (misma lista que el proyecto). |

Regenerar: `pip install markdown` y luego `python build.py fuentes`.

Publicar: subir `index.html` (y, si se quiere, el resto) a un repositorio, activar *Settings → Pages* sobre la rama principal y la carpeta raíz.

## 3. Secciones de la página

1. **Mapa** (Leaflet + OpenStreetMap, cargados por CDN, requiere conexión). Un punto por liga, color por encaje, botones Europa / Canadá / Todo. Los puntos de CEFL, AFLE y EFA son ilustrativos.
2. **Nivel percibido**: tabla ordenada con justificación que se muestra u oculta por fila o para todas.
3. **Tabla comparativa**: resumen de 20 ligas, ordenable y filtrable por encaje.
4. **Calendarios**: barras por mes con la última temporada conocida y línea de «hoy».
5. **Fichas por liga**: resumen rápido (naturaleza, dinero, imports, temporada, roster, nivel, formato, web), bullets, dudas, casilla de verificación y el informe completo del `.md`.
6. **Pendientes y dudas**: estado de las hipótesis y contradicciones entre informes.

## 4. De dónde sale cada dato

- Resúmenes, tablas, calendario y mapa: escritos a mano en `plantilla.html` (constantes `D`, `A`, `CAL`) a partir de los informes. Si cambia un informe, hay que actualizar también estos resúmenes.
- Informe completo de cada ficha: texto íntegro del `.md`, convertido por `build.py`. Se omite el título `#` y los encabezados bajan dos niveles.
- Orden del nivel percibido: `NivelPercibido.md`. LFA, NFL y ONEFA solo aparecen como referencia.
- Encaje (alto, medio, bajo, no cumple): clasificación del autor de la página que combina cobertura económica y acceso real para un mexicano. No viene de los informes.

## 5. Decisiones de diseño

- Un solo HTML sin framework ni paso de compilación en el navegador, para que funcione en GitHub Pages.
- Color y texto en cada etiqueta de encaje para no depender solo del color.
- Calendario: se muestra la temporada más reciente con dato; las programadas para 2027 van rayadas. LFA y ONEFA son estimaciones de referencia.
- Título «Ligas de football», sin subtítulo, por petición del usuario.

## 6. Contradicciones entre informes (a resolver al verificar)

- AFL: informe «muy por encima de la LFA» frente a ranking debajo de la LFA; cupo de 2 A-Klasse en roster frente a 6 imports.
- NLA: 1 extranjero por jugada frente a 4–6 imports. IFL: 2 imports (3 con oriundo) frente a 3.
- Chequia: informe favorable frente a ranking «poco probable».
- Élite y GFL: el ranking habla de gastos cubiertos y salario variable; los informes dicen que no hay salario profesional.
- AFLE: el informe de la Élite dice hasta 4 plazas A-Player para mexicanos; el de la AFLE dice 1 cupo I.
- Vaahteraliiga: describe AFLE y EFA de forma errónea frente al resto.
- PFL: se sitúa sobre AFLE y EFA; el ranking dice lo contrario.
- Dinamarca: Le Grid la cita alta en otros informes; su informe la ve modesta.
- Temporadas de LFA y ONEFA: primavera u otoño según el informe.
- EFA: el ranking mete a México en los A-Imports; su informe lo trata como categoría I.

## 7. Hipótesis del contexto original

1. CFL sobre LFA: respaldada por el informe de la CFL; sin verificar.
2. AFLE y EFA debajo de la LFA: no concluyente.
3. Solo un import por equipo en AFLE y EFA: falsa en ambos informes.
4. Reglas de la CFL para mexicanos: Globals (mín. 1 por equipo), entrada por Global Draft, practice roster pagado; cuota de 2 mexicanos por equipo (2019) sin confirmar.

## 8. Pendientes

**Verificación (prioridad):**
- Contrastar cada liga con fuentes oficiales y marcar la casilla «Verificado».
- Confirmar cupos de imports 2027 (GFL, Élite, EFA, AFLE, HFL, PFL, Dinamarca).
- Confirmar paquetes económicos reales con los clubes (Superserien, Chequia, Vaahteraliiga, IFL, GFL).
- Confirmar cuotas de la CFL y reglas de la Global Draft para México.

**Datos faltantes:**
- Calendario de AFI (Irlanda) y calendarios 2027 de la mayoría de ligas.
- Informes propios de LFA y ONEFA.
- Redes sociales de varias ligas (Élite, PFL, Dinamarca, Noruega).
- Rosters oficiales: casi todos son estimaciones.
- Tabla de formato de juego (hoy solo aparece en cada ficha).

**Mejoras de la página:**
- Separar los datos resumidos en un `ligas.json` para editarlos sin tocar el código.
- Generar los resúmenes automáticamente desde los informes.
- Filtros por país o por temporada en la tabla comparativa.
- Ligas fuera de Europa y Canadá (ver sección 7 de `contexto.md`).
- Ver la página en móvil y comprobar el rendimiento con el volumen de texto de los informes.
