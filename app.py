"""Certificados, Requisitos y Capacitación — Ley N° 21.659 (Seguridad Privada).

Aplicación informativa independiente (no oficial).
Archivos que usa: estilos.py, styles.css, .streamlit/config.toml,
capacitacion_ley21659.py y requisitos_fechas.py.
"""

import base64
import io
import os
import re
from typing import List, Optional, Tuple

from PIL import Image
from pypdf import PdfReader
import streamlit as st

from capacitacion_ley21659 import render_capacitacion_ley21659
from estilos import inyectar_estilos
from requisitos_fechas import render_requisitos_fechas

st.set_page_config(
    page_title="Certificados y Ley N° 21.659 — Seguridad Privada",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =============================================================================
# 1. CONFIGURACIÓN Y DATOS (edita aquí textos, enlaces, roles y logos)
# =============================================================================
# Pon False si no tienes autorización de ANZA para mostrar su logo.
MOSTRAR_ANZA = True

CARPETAS_ARCHIVOS = ("data", "datos")
EXT_IMAGEN = (".jpg", ".jpeg", ".png", ".webp")
ALTO_LOGO_SUPERIOR = 34
ANCHO_MAX_LOGO = 115
ALTO_LOGO_AUTOR = 28
MAX_PESO_MB = 5.0
MAX_PAGINAS_PDF_REVISADAS = 10
TEXTO_AUTOR = "Desarrollado por Adrian Cazor - Ingeniería en Administración de Empresas"

# Logos buscados en data/ o datos/. Si no existe el archivo, se muestra el
# nombre como texto (no se dibujan imitaciones de emblemas oficiales).
INSTITUCIONES = (
    {
        "clave": "spd",
        "nombre": "Subsecretaría de Prevención del Delito",
        "rutas": ("data/logo_spd.png", "datos/logo_spd.png", "datos/datalogo_spd", "datalogo_spd"),
        "claves": ("spd", "prevencion", "subsecretaria"),
    },
    {
        "clave": "carabineros",
        "nombre": "Carabineros de Chile",
        "rutas": (
            "data/escudo_carabineros.png",
            "datos/escudo_carabineros.png",
            "datos/dataescudo_carabineros",
            "dataescudo_carabineros",
        ),
        "claves": ("carabineros",),
    },
    {
        "clave": "anza",
        "nombre": "ANZA Seguridad",
        "rutas": ("data/logo_anza.png", "datos/logo_anza.png", "datos/datalogo_anza", "datalogo_anza"),
        "claves": ("anza",),
    },
)

RUTAS_FONDO = ("data/fondo_app.jpg", "datos/fondo_app.jpg", "datos/datafondo_app.jpg", "datafondo_app.jpg")
RUTAS_LOGO_AUTOR = (
    "data/adrian_cazor_logo.jpg",
    "datos/adrian_cazor_logo.jpg",
    "datos/dataadrian_cazor_logo.jpg",
    "dataadrian_cazor_logo.jpg",
)

PAGINAS_CERTIFICADOS = {
    "antecedentes": {
        "titulo": "Antecedentes (Fines Especiales)",
        "desc": "Registro Civil: idoneidad sin condenas ni inhabilidades exigidas.",
        "boton": "Registro Civil ↗",
        "url": "https://www.registrocivil.cl/",
    },
    "estudios": {
        "titulo": "Licencia / Estudios Media",
        "desc": "MINEDUC: respaldo de enseñanza media completa o equivalente.",
        "boton": "MINEDUC ↗",
        "url": "https://certificados.mineduc.cl/",
    },
    "claveunica": {
        "titulo": "ClaveÚnica",
        "desc": "Activación o recuperación para portales y trámites digitales.",
        "boton": "ClaveÚnica ↗",
        "url": "https://claveunica.gob.cl/",
    },
    "spd_portal": {
        "titulo": "Plataforma Seguridad Privada (SPD)",
        "desc": "Portal oficial de la Subsecretaría de Prevención del Delito.",
        "boton": "Ir a SPD ↗",
        "url": "https://segprivada.minsegpublica.gob.cl/",
    },
    "spd_descargables": {
        "titulo": "Formularios SPD",
        "desc": "Formatos oficiales vigentes para postulación o registro.",
        "boton": "Descargables ↗",
        # VERIFICAR: abre este enlace y confirma que sigue funcionando.
        "url": "https://segprivada.minsegpublica.gob.cl/descargables",
    },
    "ley_bcn": {
        "titulo": "Texto Oficial Ley N° 21.659",
        "desc": "Biblioteca del Congreso Nacional: normativa completa.",
        "boton": "Ver en BCN ↗",
        "url": "https://www.bcn.cl/leychile/navegar?idLey=21659",
    },
}

# VERIFICAR: compara estos textos y las categorías de rol ("Operador CCTV",
# "Supervisor") con el texto oficial de la ley y su reglamento.
ROLES_DOCUMENTACION = {
    "Todos": {
        "etiqueta": "Todos",
        "resumen": "Base general: **ClaveÚnica**, **Antecedentes Fines Especiales**, **Estudios Media** y **Plataforma SPD**.",
        "error_comun": "Revisa vigencia y legibilidad de tus documentos antes de enviar una solicitud.",
        "orden": ["antecedentes", "estudios", "claveunica", "spd_portal", "spd_descargables", "ley_bcn"],
        "destacados": {"antecedentes", "estudios", "claveunica", "spd_portal"},
    },
    "Guardia de Seguridad": {
        "etiqueta": "Guardia",
        "resumen": "Función preventiva sin armas: prioriza **Antecedentes Fines Especiales**, **Estudios Media**, **ClaveÚnica** y **SPD**.",
        "error_comun": "Confundir el rol de guardia con vigilante privado o portar elementos prohibidos.",
        "orden": ["antecedentes", "estudios", "claveunica", "spd_portal", "ley_bcn", "spd_descargables"],
        "destacados": {"antecedentes", "estudios", "claveunica", "spd_portal"},
    },
    "Operador CCTV": {
        "etiqueta": "Operador CCTV",
        "resumen": "Monitoreo y reserva: prioriza **ClaveÚnica**, **Antecedentes Fines Especiales**, **SPD** y **Ley N° 21.659**.",
        "error_comun": "Divulgar información o registros del monitoreo fuera de los canales autorizados.",
        "orden": ["claveunica", "antecedentes", "spd_portal", "estudios", "ley_bcn", "spd_descargables"],
        "destacados": {"claveunica", "antecedentes", "spd_portal", "ley_bcn"},
    },
    "Supervisor": {
        "etiqueta": "Supervisor",
        "resumen": "Coordinación y control: prioriza **Plataforma SPD**, **Formularios SPD**, **Antecedentes** y **Ley N° 21.659**.",
        "error_comun": "No validar vigencia de credenciales o formatos oficiales antes de gestionar.",
        "orden": ["spd_portal", "spd_descargables", "antecedentes", "ley_bcn", "claveunica", "estudios"],
        "destacados": {"spd_portal", "spd_descargables", "antecedentes", "ley_bcn"},
    },
    "Vigilante Privado": {
        "etiqueta": "Vigilante Privado",
        "resumen": "Condiciones y recinto autorizado: prioriza **Antecedentes**, **Estudios Media**, **Ley N° 21.659** y **SPD**.",
        "error_comun": "Omitir exigencias específicas de habilitación o medios según normativa.",
        "orden": ["antecedentes", "estudios", "ley_bcn", "spd_portal", "claveunica", "spd_descargables"],
        "destacados": {"antecedentes", "estudios", "ley_bcn", "spd_portal"},
    },
}

PREFIJOS_DOCUMENTO = {
    "Antecedentes Fines Especiales": "01_Antecedentes_Fines_Especiales",
    "Licencia / Estudios Enseñanza Media": "02_Estudios_Media",
    "Cédula de Identidad": "03_Cedula_Identidad",
    "Certificado Curso / Capacitación": "04_Curso_Capacitacion",
    "Otro Documento": "05_Documento_SPD",
}

OPCIONES_MENU = {
    "Todo": "🧭 Todo (Vista completa)",
    "Enlaces y Vigencia": "📄 Enlaces y Vigencia",
    "Capacitación": "🎓 Capacitación Ley 21.659",
    "Auditor de Archivo": "🔎 Auditor de Archivo",
}


# =============================================================================
# 2. UTILIDADES (archivos, imágenes y texto)
# =============================================================================
def svg_a_data_uri(svg: str) -> str:
  return "data:image/svg+xml;base64," + base64.b64encode(svg.strip().encode("utf-8")).decode("ascii")


# Firma del autor usada cuando no existe el archivo del logo.
LOGO_AUTOR_FALLBACK = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" width="290" height="44" viewBox="0 0 290 44">
    <defs>
        <linearGradient id="g1" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#22D3EE"/>
            <stop offset="100%" stop-color="#A855F7"/>
        </linearGradient>
    </defs>
    <rect width="290" height="44" rx="8" fill="#070B19"/>
    <text x="10" y="27" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="700" fill="url(#g1)">&lt;/&gt;</text>
    <line x1="36" y1="8" x2="36" y2="36" stroke="#38BDF8" stroke-width="1.5"/>
    <text x="44" y="20" font-family="Inter, Arial, sans-serif" font-size="11.5" font-weight="700" fill="#F8FAFC">Desarrollado por Adrian Cazor</text>
    <text x="44" y="33" font-family="Inter, Arial, sans-serif" font-size="8.5" font-weight="600" fill="#CBD5E1">Ingeniería en Administración de Empresas</text>
</svg>
""")


@st.cache_data(show_spinner=False)
def escanear_archivos() -> Tuple[Tuple[str, str, str], ...]:
  """Lista (ruta, nombre en minúsculas, extensión) de data/, datos/ y la raíz."""
  archivos = []
  for carpeta in (*CARPETAS_ARCHIVOS, "."):
    if not os.path.isdir(carpeta):
      continue
    try:
      for nombre in sorted(os.listdir(carpeta)):
        ruta = nombre if carpeta == "." else os.path.join(carpeta, nombre)
        if os.path.isfile(ruta):
          bajo = nombre.lower()
          archivos.append((ruta, bajo, os.path.splitext(bajo)[1]))
    except OSError:
      continue
  return tuple(archivos)


def buscar_archivos(rutas_exactas, claves, extensiones=EXT_IMAGEN) -> Tuple[str, ...]:
  archivos = escanear_archivos()
  existentes = {ruta for ruta, _, _ in archivos}
  encontrados: List[str] = [r for r in rutas_exactas if r in existentes]
  claves_bajas = tuple(k.lower() for k in claves if k)
  for ruta, bajo, ext in archivos:
    if ruta in encontrados:
      continue
    if any(k in bajo for k in claves_bajas) and ext in (*extensiones, "", "."):
      encontrados.append(ruta)
  return tuple(encontrados)


def detectar_mime(raw: bytes, nombre: str = "") -> str:
  bajo = nombre.lower()
  if raw.startswith(b"\x89PNG\r\n\x1a\n") or bajo.endswith(".png"):
    return "image/png"
  if (raw.startswith(b"RIFF") and b"WEBP" in raw[:16]) or bajo.endswith(".webp"):
    return "image/webp"
  return "image/jpeg"


@st.cache_data(show_spinner=False)
def cargar_imagen(rutas_exactas, claves) -> Optional[Tuple[str, int, int]]:
  """Devuelve (data_uri, ancho, alto) de la primera imagen válida, o None."""
  for ruta in buscar_archivos(rutas_exactas, claves):
    try:
      with open(ruta, "rb") as f:
        raw = f.read()
      ancho, alto = Image.open(io.BytesIO(raw)).size
      if raw and ancho and alto:
        b64 = base64.b64encode(raw).decode("ascii")
        return f"data:{detectar_mime(raw, ruta)};base64,{b64}", ancho, alto
    except Exception:
      continue
  return None


def regla_logo(clase: str, img: Tuple[str, int, int], alto: int, ancho_max: Optional[int] = None) -> str:
  """CSS de un logo. Cada imagen se define una sola vez (no se repite en el HTML)."""
  uri, w, h = img
  ancho = round(alto * w / h)
  if ancho_max and ancho > ancho_max:
    ancho, alto = ancho_max, round(ancho_max * h / w)
  return f'.{clase}{{background-image:url("{uri}");width:{ancho}px;height:{alto}px}}'


def negritas_html(texto: str) -> str:
  """Convierte **texto** en <b>texto</b>: dentro de HTML el markdown no se procesa."""
  return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", texto)


def preparar_logos():
  """Devuelve (items de la cinta de instituciones, CSS de todos los logos)."""
  items, reglas = [], []
  for inst in INSTITUCIONES:
    if inst["clave"] == "anza" and not MOSTRAR_ANZA:
      continue
    clase = f"logo-{inst['clave']}"
    img = cargar_imagen(inst["rutas"], inst["claves"])
    if img:
      reglas.append(regla_logo(clase, img, ALTO_LOGO_SUPERIOR, ANCHO_MAX_LOGO))
    items.append((clase, inst["nombre"], img is not None))
  img_autor = cargar_imagen(RUTAS_LOGO_AUTOR, ("adrian_cazor",)) or (LOGO_AUTOR_FALLBACK, 290, 44)
  reglas.append(regla_logo("logo-autor", img_autor, ALTO_LOGO_AUTOR))
  return items, "".join(reglas)


# =============================================================================
# 3. ESTILOS (el CSS vive en styles.css; aquí solo lo dinámico)
# =============================================================================
fondo = cargar_imagen(RUTAS_FONDO, ("fondo_app",))
inyectar_estilos(fondo[0] if fondo else None, st.session_state.get("toggle_lectura_amplia", False))
ITEMS_INSTITUCIONES, CSS_LOGOS = preparar_logos()
st.markdown(f"<style>{CSS_LOGOS}</style>", unsafe_allow_html=True)


# =============================================================================
# 4. COMPONENTES DE LA INTERFAZ
# =============================================================================
def render_encabezado() -> None:
  st.markdown(
      """
      <div class="hero-box">
          <div class="hero-pill">Ley N° 21.659 · Seguridad Privada</div>
          <h1 class="hero-title">Certificados, Requisitos y Capacitación</h1>
          <p class="hero-sub">Usa el menú para mostrar solo el bloque que necesitas.</p>
      </div>
      <div class="aviso-legal">
          <b>Aplicación informativa independiente.</b> No es un sitio oficial ni tiene
          afiliación con las instituciones mencionadas. Los trámites se realizan solo en la
          Plataforma de Seguridad Privada. No es asesoría legal.
      </div>
      """,
      unsafe_allow_html=True,
  )


def render_controles() -> str:
  with st.container(key="controles_menu"):
    col_menu, col_lectura = st.columns([3.2, 1.0], gap="small")
    with col_menu:
      with st.container(key="menu_principal"):
        vista = st.selectbox(
            "Menú principal",
            options=list(OPCIONES_MENU),
            format_func=OPCIONES_MENU.__getitem__,
            label_visibility="collapsed",
            key="menu_desplegable_principal",
        )
    with col_lectura:
      st.toggle("Texto amplio", key="toggle_lectura_amplia")
  return vista


def render_selector_rol() -> str:
  rol = (
      st.segmented_control(
          "Rol de seguridad privada",
          options=list(ROLES_DOCUMENTACION),
          default="Todos",
          label_visibility="collapsed",
          key="rol_seguridad",
      )
      or "Todos"
  )
  cfg = ROLES_DOCUMENTACION[rol]
  st.markdown(
      f'<div class="rol-resumen-banner"><b>{cfg["etiqueta"]}:</b> {negritas_html(cfg["resumen"])}</div>',
      unsafe_allow_html=True,
  )
  return rol


def render_tarjetas_enlaces(rol: str, filtro: str) -> None:
  cfg = ROLES_DOCUMENTACION[rol]
  ids_visibles = [
      doc_id
      for doc_id in cfg["orden"]
      if doc_id in PAGINAS_CERTIFICADOS
      and (
          not filtro
          or filtro in PAGINAS_CERTIFICADOS[doc_id]["titulo"].lower()
          or filtro in PAGINAS_CERTIFICADOS[doc_id]["desc"].lower()
      )
  ]
  if not ids_visibles:
    st.info("Sin coincidencias para ese filtro.")
    return

  for fila in range(0, len(ids_visibles), 2):
    columnas = st.columns(2, gap="small")
    for columna, doc_id in zip(columnas, ids_visibles[fila : fila + 2]):
      item = PAGINAS_CERTIFICADOS[doc_id]
      es_prioritario = doc_id in cfg["destacados"] and rol != "Todos"
      clase = "tarjeta-enlace-destacada" if es_prioritario else "tarjeta-enlace"
      sufijo = " · Clave" if es_prioritario else ""
      with columna:
        st.markdown(
            f'<div class="{clase}">'
            f'<div class="tarjeta-enlace-titulo">{item["titulo"]}{sufijo}</div>'
            f'<div class="tarjeta-enlace-desc">{item["desc"]}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )
        st.link_button(item["boton"], item["url"], use_container_width=True)


@st.fragment
def render_bloque_enlaces_vigencia() -> None:
  """Se actualiza solo (sin recargar toda la página) al cambiar rol o filtro."""
  with st.container(key="panel_enlaces"):
    rol = render_selector_rol()
    cfg = ROLES_DOCUMENTACION[rol]
    st.markdown(
        f'<div class="panel-titulo">📄 Enlaces Oficiales · {cfg["etiqueta"]}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="alerta-error-rol"><b>Atención:</b> {cfg["error_comun"]}</div>',
        unsafe_allow_html=True,
    )
    filtro = (
        st.text_input(
            "Filtrar enlaces:",
            placeholder="Filtrar enlace (ej: clave, spd, estudios, bcn)...",
            key="inp_filtro_enlace",
            label_visibility="collapsed",
        )
        .strip()
        .lower()
    )
    render_tarjetas_enlaces(rol, filtro)
    render_requisitos_fechas(height=470)


def render_bloque_capacitacion() -> None:
  with st.container(key="panel_capacitacion"):
    render_capacitacion_ley21659(height=640)


def renderizar_auditor_archivo() -> None:
  st.markdown('<div class="panel-titulo">🔎 Auditor de Archivo</div>', unsafe_allow_html=True)
  tipo_doc = st.selectbox("Tipo de documento:", list(PREFIJOS_DOCUMENTO), key="auditor_tipo_doc")
  archivo = st.file_uploader(
      "Selecciona tu archivo para revisarlo (la app no lo guarda):",
      type=["pdf", "jpg", "jpeg", "png", "webp"],
      key="auditor_archivo_subido",
  )
  if not archivo:
    st.caption("Revisa peso, formato y legibilidad antes de subir.")
    return

  raw = archivo.getvalue()
  tam_mb = len(raw) / (1024 * 1024)
  ext = os.path.splitext(archivo.name.lower())[1] or ".bin"
  st.write(f"**Archivo:** `{archivo.name}` · **Peso:** `{tam_mb:.2f} MB`")
  st.write(f"**Nombre sugerido:** `{PREFIJOS_DOCUMENTO[tipo_doc]}{ext}`")

  if tam_mb > MAX_PESO_MB:
    st.warning(f"Supera los {MAX_PESO_MB:.0f} MB: conviene reducir el peso antes de subirlo.")
  else:
    st.success("Peso adecuado para carga web.")

  if ext == ".pdf":
    auditar_pdf(raw)
  else:
    auditar_imagen(raw)


def auditar_pdf(raw: bytes) -> None:
  try:
    lector = PdfReader(io.BytesIO(raw))
    if lector.is_encrypted:
      st.warning("El PDF está protegido con contraseña: la plataforma podría rechazarlo.")
      return
    n_paginas = len(lector.pages)
    revisadas = min(n_paginas, MAX_PAGINAS_PDF_REVISADAS)
    texto = "".join((lector.pages[i].extract_text() or "").strip() for i in range(revisadas))
    if texto:
      st.info(f"PDF de **{n_paginas} pág(s)** con texto detectable.")
    else:
      st.warning(f"PDF de **{n_paginas} pág(s)** sin texto extraíble: revisa que el escaneo se lea claro.")
  except Exception:
    st.error("No se pudo leer el PDF; verifica que el archivo no esté dañado.")


def auditar_imagen(raw: bytes) -> None:
  try:
    ancho, alto = Image.open(io.BytesIO(raw)).size
  except Exception:
    st.warning("No se pudieron leer las dimensiones de la imagen.")
    return
  st.write(f"**Resolución:** `{ancho} x {alto} px`")
  if min(ancho, alto) < 600:
    st.warning("Resolución baja: podría verse borrosa en datos o firmas.")
  else:
    st.success("Resolución adecuada para lectura.")


def render_bloque_auditor() -> None:
  with st.container(key="panel_auditor"):
    renderizar_auditor_archivo()


def render_cinta_instituciones() -> None:
  st.caption("Instituciones mencionadas solo como referencia (sin afiliación):")
  celdas = []
  for clase, nombre, con_logo in ITEMS_INSTITUCIONES:
    if con_logo:
      contenido = f'<span class="logo-img {clase}" role="img" aria-label="{nombre}"></span>'
    else:
      contenido = f'<span class="chip-inst">{nombre}</span>'
    celdas.append(f'<span class="cinta-superior-item">{contenido}</span>')
  pista = "".join(celdas) * 4
  st.markdown(
      f'<div class="cinta-superior-wrap"><div class="cinta-pista">{pista}</div></div>',
      unsafe_allow_html=True,
  )


def render_pie() -> None:
  item = (
      '<span class="cinta-footer-item">'
      '<span class="logo-img logo-autor" role="img" aria-label="Logo del desarrollador"></span>'
      f'<span class="cinta-footer-badge">{TEXTO_AUTOR}</span>'
      "</span>"
  )
  st.markdown(
      f'<div class="cinta-footer-wrap"><div class="cinta-pista">{item * 4}</div></div>',
      unsafe_allow_html=True,
  )


# =============================================================================
# 5. FLUJO PRINCIPAL
# =============================================================================
def main() -> None:
  render_encabezado()
  vista = render_controles()

  if vista == "Todo":
    col_izq, col_der = st.columns([1.15, 1.0], gap="medium")
    with col_izq:
      render_bloque_enlaces_vigencia()
    with col_der:
      render_bloque_capacitacion()
      render_bloque_auditor()
  elif vista == "Enlaces y Vigencia":
    render_bloque_enlaces_vigencia()
  elif vista == "Capacitación":
    render_bloque_capacitacion()
  elif vista == "Auditor de Archivo":
    render_bloque_auditor()

  render_cinta_instituciones()
  render_pie()


main()