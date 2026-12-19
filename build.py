"""Genera index.html a partir de plantilla.html y los informes .md.

Uso:  pip install markdown
      python build.py [carpeta_con_los_md]      (por defecto: ./fuentes)
"""
import html, json, pathlib, re, sys
import markdown

SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "..")
AQUI = pathlib.Path(__file__).parent

# id de la página -> nombre del archivo .md (sin extensión)
INFORMES = {
    "cefl": "CEFL_Europa", "gfl": "GFL_Alemania", "afl": "AFL_Austria",
    "elite": "Elite_Francia", "nla": "NLA_Suiza", "ifl": "IFL_Italia",
    "pfl": "PFL_Polonia", "lnfa": "LNFA_España", "super": "Superserien_Suecia",
    "vaah": "Vaahteraliiga_Finlandia", "cz": "Snapbacks_RepublicaCheca",
    "hfl": "HFL_Hungria", "ere": "Eredivisie_PaísesBajos",
    "bafa": "BAFA_Inglaterra", "afi": "AFI_Irlanda", "cfl": "CFL_Canada",
    "afle": "AFLE_Europa", "efa": "EFA_Europa",
    "nat": "Nationalligaen_Dinamarca", "nm": "Eliteserien_Noruega",
}
LISTA = re.compile(r"^\s*([-*+]|\d+\.)\s")


def preparar(texto):
    texto = re.sub(r"\[reference:\d+\]", "", texto)
    lineas = texto.split("\n")
    if lineas and lineas[0].startswith("# "):
        lineas = lineas[1:]  # el título ya está en la ficha
    # sube un nivel de profundidad a los encabezados (## -> ####)
    lineas = [re.sub(r"^(#{1,6}) ", lambda m: "#" * min(6, len(m.group(1)) + 2) + " ", l) for l in lineas]
    # python-markdown exige línea en blanco antes de una lista
    salida = []
    for l in lineas:
        if LISTA.match(l) and salida and salida[-1].strip() and not LISTA.match(salida[-1]) and not salida[-1].startswith(" "):
            salida.append("")
        salida.append(l)
    return "\n".join(salida)


def a_html(texto):
    h = markdown.markdown(preparar(texto), extensions=["tables", "sane_lists"])
    h = h.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    h = h.replace("<a href=", '<a target="_blank" rel="noopener" href=')
    return h


informes = {}
for pid, nombre in INFORMES.items():
    ruta = SRC / f"{nombre}.md"
    if ruta.exists():
        informes[pid] = a_html(ruta.read_text(encoding="utf-8"))
    else:
        print("Falta:", ruta)

plantilla = (AQUI / "plantilla.html").read_text(encoding="utf-8")
assert "/*INF*/{}" in plantilla
salida = plantilla.replace("/*INF*/{}", json.dumps(informes, ensure_ascii=False).replace("</", "<\\/"))  # evita cerrar el <script>
(AQUI / "index.html").write_text(salida, encoding="utf-8")
print(f"index.html generado con {len(informes)} informes ({len(salida) // 1024} KB)")
