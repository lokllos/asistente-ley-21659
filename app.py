import base64
import io
import os
import re
from capsula_video import render_capsula_video
from PIL import Image
from pypdf import PdfReader
from requisitos_fechas import render_requisitos_fechas
import streamlit as st

st.set_page_config(
    page_title="Certificados y Ley N° 21.659 — Seguridad Privada",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def svg_a_data_uri(svg_str: str) -> str:
  return (
      "data:image/svg+xml;base64,"
      + base64.b64encode(svg_str.strip().encode("utf-8")).decode("ascii")
  )


LOGO_SPD_FALLBACK = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">
    <rect width="120" height="120" rx="14" fill="#EFEFEF"/>
    <circle cx="60" cy="60" r="46" fill="none" stroke="#155FA0" stroke-width="9" stroke-dasharray="145 300" stroke-dashoffset="36"/>
    <circle cx="60" cy="60" r="46" fill="none" stroke="#DC2626" stroke-width="9" stroke-dasharray="145 300" stroke-dashoffset="-109"/>
    <text x="60" y="51" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#4B5563">Subsecretaría</text>
    <text x="60" y="63" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#4B5563">de Prevención</text>
    <text x="60" y="75" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#4B5563">del Delito</text>
</svg>
""")

LOGO_CARABINEROS_FALLBACK = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">
    <rect width="120" height="120" rx="14" fill="#FFFFFF"/>
    <path d="M60 10 C42 10 34 19 20 22 C24 38 17 56 22 76 C27 94 45 103 60 111 C75 103 93 94 98 76 C103 56 96 38 100 22 C86 19 78 10 60 10 Z" fill="#0B6623"/>
    <path d="M60 14 C44 14 37 22 24 25 C28 39 21 56 26 74 C30 90 47 99 60 106 C73 99 90 90 94 74 C99 56 92 39 96 25 C83 22 76 14 60 14 Z" fill="none" stroke="#FFFFFF" stroke-width="1.8"/>
    <text x="60" y="34" text-anchor="middle" font-family="Impact, Arial Black, sans-serif" font-size="10" font-weight="900" fill="#FFFFFF">CARABINEROS DE</text>
    <text x="60" y="45" text-anchor="middle" font-family="Impact, Arial Black, sans-serif" font-size="10" font-weight="900" fill="#FFFFFF">CHILE</text>
    <g stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round">
        <line x1="34" y1="50" x2="86" y2="79"/>
        <line x1="86" y1="50" x2="34" y2="79"/>
    </g>
    <rect x="33" y="83" width="54" height="12" rx="2" fill="#FFFFFF"/>
    <text x="60" y="92" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="7.2" font-weight="800" fill="#0B6623">ORDEN Y PATRIA</text>
</svg>
""")

LOGO_ANZA_FALLBACK = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">
    <rect width="120" height="120" rx="14" fill="#FFFFFF"/>
    <text x="60" y="25" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="13" font-weight="700" letter-spacing="4.2" fill="#1F2937">ANZA</text>
    <text x="60" y="36" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="6.2" font-weight="600" letter-spacing="2.6" fill="#4B5563">SEGURIDAD</text>
    <path d="M60 42 C46 42 35 46 31 52 C33 74 44 96 60 110 C76 96 87 74 89 52 C85 46 74 42 60 42 Z" fill="#2A2F35"/>
    <path d="M62 51 L43 87 L51 87 L55 78 L72 78 L75 84 L58 84 L55 89 L82 89 L66 51 Z" fill="#E88D2A"/>
    <polygon points="62,61 57,72 67,72" fill="#2A2F35"/>
</svg>
""")

LOGO_DEV_SVG_FALLBACK = svg_a_data_uri("""
<svg xmlns="http://www.w3.org/2000/svg" width="160" height="44" viewBox="0 0 160 44">
    <defs>
        <linearGradient id="g1" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#22D3EE"/>
            <stop offset="100%" stop-color="#A855F7"/>
        </linearGradient>
    </defs>
    <rect width="160" height="44" rx="8" fill="#070B19"/>
    <text x="10" y="27" font-family="Inter, Arial, sans-serif" font-size="14" font-weight="700" fill="url(#g1)">&lt;/&gt;</text>
    <line x1="36" y1="8" x2="36" y2="36" stroke="#38BDF8" stroke-width="1.5"/>
    <text x="44" y="21" font-family="Inter, Arial, sans-serif" font-size="13" font-weight="700" fill="#F8FAFC">Adrián Cazor</text>
    <text x="44" y="32" font-family="Inter, Arial, sans-serif" font-size="7.5" font-weight="600" letter-spacing="1.4" fill="#CBD5E1">DESARROLLADOR</text>
</svg>
""")


@st.cache_resource(show_spinner=False)
def escanear_archivos():
  carpetas = [c for c in ["data", "datos"] if os.path.isdir(c)]
  archivos = []
  for carpeta in carpetas:
    try:
      for nombre in sorted(os.listdir(carpeta)):
        ruta = os.path.join(carpeta, nombre)
        if os.path.isfile(ruta):
          archivos.append((ruta, nombre.lower(), os.path.splitext(nombre.lower())[1]))
    except OSError:
      continue
  try:
    for nombre in sorted(os.listdir(".")):
      if os.path.isfile(nombre):
        archivos.append((nombre, nombre.lower(), os.path.splitext(nombre.lower())[1]))
  except OSError:
    pass
  return tuple(archivos)


ARCHIVOS_SISTEMA = escanear_archivos()


def detectar_mime(raw: bytes, nombre: str = "") -> str:
  bajo = nombre.lower()
  if raw.startswith(b"\x89PNG\r\n\x1a\n") or bajo.endswith(".png"):
    return "image/png"
  if (raw.startswith(b"RIFF") and b"WEBP" in raw[:16]) or bajo.endswith(".webp"):
    return "image/webp"
  if raw.startswith(b"\xff\xd8\xff") or bajo.endswith((".jpg", ".jpeg")):
    return "image/jpeg"
  if raw.startswith(b"%PDF") or bajo.endswith(".pdf"):
    return "application/pdf"
  return "image/jpeg"


def buscar_archivos(rutas_exactas, claves, extensiones=(".jpg", ".jpeg", ".png", ".webp")):
  encontrados = []
  mapa = {r: (bajo, ext) for r, bajo, ext in ARCHIVOS_SISTEMA}
  for r in rutas_exactas:
    if r in mapa and r not in encontrados:
      encontrados.append(r)
  claves_bajas = tuple(k.lower() for k in claves if k)
  for ruta, bajo, ext in ARCHIVOS_SISTEMA:
    if any(k in bajo for k in claves_bajas) and (ext in extensiones or ext in ("", ".")):
      if ruta not in encontrados:
        encontrados.append(ruta)
  return tuple(encontrados)


@st.cache_data(show_spinner=False)
def cargar_imagen_uri(rutas_exactas, claves):
  for ruta in buscar_archivos(rutas_exactas, claves):
    try:
      with open(ruta, "rb") as f:
        raw = f.read()
      if raw:
        mime = detectar_mime(raw, ruta)
        b64 = base64.b64encode(raw).decode("ascii")
        return f"data:{mime};base64,{b64}"
    except Exception:
      continue
  return None


@st.cache_resource(show_spinner=False)
def cargar_bytes_guardia():
  for ruta in buscar_archivos(
      ("data/guardia_bot.jpg", "datos/guardia_bot.jpg", "data/guardia_bot.png", "datos/guardia_bot.png"),
      ("guardia_bot", "guardia"),
  ):
    try:
      with open(ruta, "rb") as f:
        raw = f.read()
      if raw:
        return raw
    except Exception:
      continue
  return None


@st.cache_resource(show_spinner=False)
def cargar_indice_pdf():
  rutas_pdf = buscar_archivos(
      ("data/ley_21659.pdf", "datos/ley_21659.pdf", "datos/datalley_21659.pdf"),
      ("ley_21659", "decreto_209"),
      extensiones=(".pdf",),
  )
  paginas = []
  indice = {}
  for ruta in rutas_pdf:
    try:
      reader = PdfReader(ruta)
      total = len(reader.pages)
      for idx, pag in enumerate(reader.pages, start=1):
        txt = (pag.extract_text() or "").strip()
        if not txt:
          continue
        enc = f"{ruta} | Pág. {idx}/{total}"
        ext = " ".join(txt.split())[:420]
        p_id = len(paginas)
        paginas.append((enc, ext))
        for tok in set(re.findall(r"[a-záéíóúñü0-9]{4,}", txt.lower())):
          indice.setdefault(tok, []).append(p_id)
    except Exception:
      continue
  return {"paginas": tuple(paginas), "indice": indice}


INDICE_PDF = cargar_indice_pdf()

fondo_uri = cargar_imagen_uri(
    ("data/fondo_app.jpg", "datos/fondo_app.jpg", "datos/datafondo_app.jpg", "datafondo_app.jpg"),
    ("fondo_app",),
)
logo_spd_uri = cargar_imagen_uri(
    ("data/logo_spd.png", "datos/logo_spd.png", "datos/datalogo_spd", "datalogo_spd"),
    ("spd", "prevencion", "subsecretaria"),
) or LOGO_SPD_FALLBACK
logo_carabineros_uri = cargar_imagen_uri(
    ("data/escudo_carabineros.png", "datos/escudo_carabineros.png", "datos/dataescudo_carabineros", "dataescudo_carabineros"),
    ("carabineros",),
) or LOGO_CARABINEROS_FALLBACK
logo_anza_uri = cargar_imagen_uri(
    ("data/logo_anza.png", "datos/logo_anza.png", "datos/datalogo_anza", "datalogo_anza"),
    ("anza",),
) or LOGO_ANZA_FALLBACK
logo_dev_uri = cargar_imagen_uri(
    ("data/adrian_cazor_logo.jpg", "datos/adrian_cazor_logo.jpg", "datos/dataadrian_cazor_logo.jpg", "dataadrian_cazor_logo.jpg"),
    ("adrian_cazor",),
) or LOGO_DEV_SVG_FALLBACK

fondo_css = (
    f"""
        background-image: linear-gradient(180deg, rgba(238, 245, 252, 0.90) 0%, rgba(226, 238, 248, 0.93) 55%, rgba(236, 246, 243, 0.94) 100%), url("{fondo_uri}");
        background-size: cover;
        background-position: center;
        background-attachment: scroll;
    """
    if fondo_uri
    else "background: linear-gradient(160deg, #EDF4FB 0%, #E3EDF7 52%, #E8F4F0 100%);"
)

st.markdown(
    f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&family=Plus+Jakarta+Sans:wght@700;800&display=swap');

        @keyframes desplazarCintaContinua {{
            0% {{ transform: translateX(0%); }}
            100% {{ transform: translateX(-50%); }}
        }}

        @keyframes destelloSuaveBarra {{
            0% {{ background-position: -220% 0; }}
            100% {{ background-position: 220% 0; }}
        }}

        :root {{
            color-scheme: light !important;
        }}

        html, body, .stApp, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
            color: #090D16 !important;
            -webkit-text-size-adjust: 100%;
        }}

        .stApp, div[data-testid="stAppViewContainer"], div[data-testid="stMain"] {{
            {fondo_css}
            color: #090D16 !important;
            overflow-x: hidden;
        }}
        div[data-testid="stMain"] > div {{
            background-color: transparent !important;
        }}

        div[data-testid="stMain"] p,
        div[data-testid="stMain"] li,
        div[data-testid="stMain"] span,
        div[data-testid="stMain"] label,
        div[data-testid="stMarkdownContainer"] p,
        div[data-testid="stMarkdownContainer"] li,
        div[data-testid="stMarkdownContainer"] strong,
        div[data-testid="stCaptionContainer"],
        div[data-testid="stCaptionContainer"] p {{
            color: #090D16 !important;
        }}

        .hero-box {{
            position: relative;
            overflow: hidden;
            background: linear-gradient(135deg, #FFFFFF 0%, #F4F9FF 65%, #EEF8F5 100%);
            border: 1.5px solid #93C5FD;
            border-left: 7px solid #1E3A5F;
            border-radius: 15px;
            padding: 16px 20px 18px 20px;
            margin-bottom: 12px;
            box-shadow: 0 6px 18px rgba(30, 58, 95, 0.08);
        }}
        .hero-box::after {{
            content: "";
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, transparent, rgba(56, 189, 248, 0.75), rgba(45, 212, 191, 0.75), transparent);
            background-size: 200% 100%;
            animation: destelloSuaveBarra 5.5s linear infinite;
        }}
        .hero-pill {{
            display: inline-block;
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
            font-size: 0.76rem;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            color: #1E3A5F !important;
            background: linear-gradient(90deg, #DBEAFE 0%, #E0F2FE 100%);
            border: 1px solid #7DD3FC;
            padding: 4px 11px;
            border-radius: 999px;
            margin-bottom: 8px;
        }}
        .hero-title {{
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
            font-size: 1.55rem;
            font-weight: 800;
            color: #090D16 !important;
            margin: 0 0 6px 0;
            line-height: 1.25;
        }}
        .hero-sub {{
            font-size: 0.94rem;
            color: #1E293B !important;
            margin: 0;
            line-height: 1.45;
        }}

        .cinta-superior-wrap {{
            background: linear-gradient(90deg, #F8FAFC 0%, #EFF6FF 50%, #F0FDF9 100%);
            border: 1.5px solid #BFDBFE;
            border-left: 5px solid #0284C7;
            border-radius: 12px;
            padding: 8px 0;
            margin-bottom: 12px;
            overflow: hidden;
            box-shadow: 0 3px 10px rgba(2, 132, 199, 0.07);
        }}
        .cinta-superior-item {{
            display: inline-flex;
            align-items: center;
            padding: 2px 30px;
            white-space: nowrap;
        }}
        .cinta-superior-logo-img {{
            height: 46px;
            width: auto;
            max-width: 145px;
            object-fit: contain;
            border-radius: 8px;
        }}
        .cinta-pista {{
            display: flex;
            width: max-content;
            will-change: transform;
            animation: desplazarCintaContinua 36s linear infinite;
        }}
        .cinta-footer-wrap {{
            background: linear-gradient(135deg, #090E21 0%, #111E3F 55%, #0D253A 100%);
            border: 1px solid #1E3A5F;
            border-left: 5px solid #38BDF8;
            border-radius: 12px;
            padding: 10px 0;
            margin-top: 14px;
            margin-bottom: 8px;
            overflow: hidden;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.16);
        }}
        .cinta-footer-item {{
            display: inline-flex;
            align-items: center;
            gap: 12px;
            padding: 2px 26px;
            font-size: 0.88rem;
            font-weight: 700;
            color: #F8FAFC !important;
            white-space: nowrap;
        }}
        .cinta-footer-logo {{
            height: 36px;
            width: auto;
            border-radius: 7px;
            border: 1px solid rgba(125, 211, 252, 0.55);
            object-fit: cover;
        }}
        .cinta-footer-badge {{
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
            font-size: 0.78rem;
            font-weight: 700;
            padding: 3px 12px;
            border-radius: 999px;
            background-color: rgba(56, 189, 248, 0.22);
            color: #E0F2FE !important;
            border: 1px solid rgba(125, 211, 252, 0.55);
        }}

        .cinta-roles-box {{
            background: linear-gradient(135deg, #F5F9FF 0%, #F0F9FF 100%);
            border: 1.5px solid #93C5FD;
            border-left: 6px solid #0284C7;
            border-radius: 13px;
            padding: 12px 15px;
            margin-bottom: 12px;
            box-shadow: 0 3px 10px rgba(30, 58, 95, 0.06);
        }}
        .rol-resumen-banner {{
            background: linear-gradient(90deg, #E8F2FF 0%, #ECFDF7 100%);
            border: 1.5px solid #7DD3FC;
            border-left: 5px solid #0D9488;
            border-radius: 10px;
            padding: 10px 13px;
            margin-top: 9px;
            font-size: 0.89rem;
            color: #090D16 !important;
            line-height: 1.45;
        }}
        .alerta-error-rol {{
            background: linear-gradient(90deg, #FFFBEB 0%, #FEF6E4 100%);
            border: 1.5px solid #FCD34D;
            border-left: 5px solid #D97706;
            border-radius: 10px;
            padding: 9px 13px;
            margin-bottom: 11px;
            font-size: 0.88rem;
            color: #090D16 !important;
            line-height: 1.4;
        }}

        .panel-limpio {{
            background: linear-gradient(180deg, #FAFCFF 0%, #F6F9FC 100%);
            border: 1.5px solid #CBD5E1;
            border-radius: 15px;
            padding: 15px 16px;
            margin-bottom: 12px;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
        }}
        .panel-titulo {{
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
            font-size: 1.08rem;
            font-weight: 800;
            color: #090D16 !important;
            margin: 14px 0 11px 0;
            padding-bottom: 7px;
            border-bottom: 2px solid #BFDBFE;
        }}
        .panel-titulo:first-child {{
            margin-top: 0;
        }}
        .tarjeta-enlace {{
            background: linear-gradient(145deg, #FFFFFF 0%, #F3F8FE 100%);
            border: 1.5px solid #BFDBFE;
            border-left: 5px solid #0284C7;
            border-radius: 12px;
            padding: 12px 13px;
            margin-bottom: 8px;
            transition: transform 0.18s ease, box-shadow 0.18s ease;
        }}
        .tarjeta-enlace:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 14px rgba(2, 132, 199, 0.12);
        }}
        .tarjeta-enlace-destacada {{
            position: relative;
            overflow: hidden;
            background: linear-gradient(145deg, #F0FDF6 0%, #E8F8F2 100%);
            border: 1.5px solid #6EE7B7;
            border-left: 5px solid #0D9488;
            border-radius: 12px;
            padding: 12px 13px;
            margin-bottom: 8px;
            transition: transform 0.18s ease, box-shadow 0.18s ease;
        }}
        .tarjeta-enlace-destacada::after {{
            content: "";
            position: absolute;
            top: 0;
            left: -100%;
            width: 60%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.55), transparent);
            animation: destelloSuaveBarra 4.8s ease-in-out infinite;
            pointer-events: none;
        }}
        .tarjeta-enlace-destacada:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 14px rgba(13, 148, 136, 0.14);
        }}
        .tarjeta-enlace-titulo {{
            font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
            font-size: 0.96rem;
            font-weight: 800;
            color: #090D16 !important;
            margin-bottom: 4px;
        }}
        .tarjeta-enlace-desc {{
            font-size: 0.86rem;
            color: #1E293B !important;
            margin-bottom: 6px;
            line-height: 1.38;
        }}

        .stButton > button, .stLinkButton > a {{
            background: linear-gradient(180deg, #FFFFFF 0%, #F1F6FC 100%) !important;
            color: #090D16 !important;
            border: 1.5px solid #93C5FD !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
            min-height: 42px;
            touch-action: manipulation;
        }}
        .stButton > button p, .stLinkButton > a p, .stLinkButton > a span {{
            color: #090D16 !important;
            font-weight: 700 !important;
            font-size: 0.86rem !important;
        }}
        .stButton > button:hover, .stLinkButton > a:hover {{
            background: linear-gradient(180deg, #E0F2FE 0%, #DBEAFE 100%) !important;
            border-color: #0284C7 !important;
        }}
        .stButton > button[kind="primary"] {{
            background: linear-gradient(135deg, #1E3A5F 0%, #0F4C81 100%) !important;
            border-color: #1E3A5F !important;
        }}
        .stButton > button[kind="primary"] p,
        .stButton > button[kind="primary"] span {{
            color: #FFFFFF !important;
        }}

        .faq-compacta-wrap .stButton > button {{
            min-height: 40px !important;
            padding: 5px 8px !important;
            border-radius: 9px !important;
            margin-bottom: 3px !important;
            background: linear-gradient(180deg, #F8FAFC 0%, #EDF4FB 100%) !important;
            border-color: #CBD5E1 !important;
        }}
        .faq-compacta-wrap .stButton > button p {{
            font-size: 0.82rem !important;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}

        input, [data-baseweb="input"] input {{
            background-color: #FFFFFF !important;
            color: #090D16 !important;
            -webkit-text-fill-color: #090D16 !important;
            border: 1.5px solid #93C5FD !important;
            border-radius: 10px !important;
            min-height: 42px !important;
            font-size: 16px !important;
        }}

        @media (prefers-reduced-motion: reduce) {{
            .hero-box::after,
            .tarjeta-enlace-destacada::after {{
                animation: none !important;
                display: none !important;
            }}
        }}

        @media (max-width: 768px) {{
            .hero-box {{ padding: 14px 15px; border-radius: 13px; }}
            .hero-title {{ font-size: 1.25rem; }}
            .hero-sub {{ font-size: 0.88rem; }}
            .panel-limpio {{ padding: 12px 12px; border-radius: 13px; }}
            .cinta-superior-logo-img {{ height: 36px; max-width: 110px; }}
            .cinta-footer-logo {{ height: 28px; }}
            .stButton > button, .stLinkButton > a {{ min-height: 44px !important; }}
            .faq-compacta-wrap .stButton > button {{ min-height: 42px !important; }}
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

PAGINAS_CERTIFICADOS = {
    "antecedentes": {
        "titulo": "Certificado de Antecedentes (Fines Especiales)",
        "desc": "Registro Civil: acredita idoneidad sin condenas ni inhabilidades exigidas por la ley.",
        "boton": "Ir a Registro Civil ↗",
        "url": "https://www.registrocivil.cl/",
    },
    "estudios": {
        "titulo": "Certificado Anual de Estudios / Licencia Enseñanza Media",
        "desc": "MINEDUC: respalda el requisito de educación media o equivalente.",
        "boton": "Ir a Certificados MINEDUC ↗",
        "url": "https://certificados.mineduc.cl/",
    },
    "claveunica": {
        "titulo": "ClaveÚnica",
        "desc": "Activa o recupera tu ClaveÚnica para trámites digitales y portales del Estado.",
        "boton": "Ir a ClaveÚnica ↗",
        "url": "https://claveunica.gob.cl/",
    },
    "spd_portal": {
        "titulo": "Plataforma de Seguridad Privada (SPD)",
        "desc": "Portal oficial de la Subsecretaría de Prevención del Delito para acreditaciones y trámites.",
        "boton": "Ir a Plataforma SPD ↗",
        "url": "https://segprivada.minsegpublica.gob.cl/",
    },
    "spd_descargables": {
        "titulo": "Formularios y Descargables Oficiales SPD",
        "desc": "Descarga formatos oficiales publicados para postulación, registro o acreditación.",
        "boton": "Ir a Descargables SPD ↗",
        "url": "https://segprivada.minsegpublica.gob.cl/descargables",
    },
    "ley_bcn": {
        "titulo": "Texto Oficial Ley N° 21.659 (BCN)",
        "desc": "Biblioteca del Congreso Nacional: consulta requisitos, deberes, prohibiciones y fiscalización.",
        "boton": "Ver Ley N° 21.659 ↗",
        "url": "https://www.bcn.cl/leychile/navegar?idNorma=1202067",
    },
}

ROLES_DOCUMENTACION = {
    "Todos": {
        "etiqueta": "Todos los roles",
        "resumen": "Reúne **ClaveÚnica**, **Antecedentes Fines Especiales** y **Educación Media** como base general, y revisa los trámites y formularios en la **Plataforma SPD** según tu función.",
        "error_comun": "Confirmar siempre que tus certificados estén vigentes y legibles antes de iniciar un trámite o inscripción.",
        "orden": ["antecedentes", "estudios", "claveunica", "spd_portal", "spd_descargables", "ley_bcn"],
        "destacados": {"antecedentes", "estudios", "claveunica", "spd_portal"},
    },
    "Guardia de Seguridad": {
        "etiqueta": "Guardia de Seguridad",
        "resumen": "Para **Guardia de Seguridad** (protección preventiva sin porte de armas): prioriza **Antecedentes Fines Especiales**, **Licencia/Estudios**, **ClaveÚnica** y **Plataforma SPD**.",
        "error_comun": "Confundir el rol de guardia con vigilante privado o asumir porte de armas/elementos cortopunzantes prohibidos.",
        "orden": ["antecedentes", "estudios", "claveunica", "spd_portal", "ley_bcn", "spd_descargables"],
        "destacados": {"antecedentes", "estudios", "claveunica", "spd_portal"},
    },
    "Operador CCTV": {
        "etiqueta": "Operador CCTV",
        "resumen": "Para **Operador CCTV** (monitoreo y deber de reserva): prioriza **ClaveÚnica**, **Antecedentes Fines Especiales**, **Plataforma SPD** y **Ley N° 21.659**.",
        "error_comun": "Divulgar o comentar información o registros conocidos en el monitoreo fuera de los canales autorizados (deber de reserva).",
        "orden": ["claveunica", "antecedentes", "spd_portal", "estudios", "ley_bcn", "spd_descargables"],
        "destacados": {"claveunica", "antecedentes", "spd_portal", "ley_bcn"},
    },
    "Supervisor": {
        "etiqueta": "Supervisor",
        "resumen": "Para **Supervisor**: prioriza **Plataforma SPD**, **Descargables SPD**, **Antecedentes Fines Especiales** y **Ley N° 21.659**.",
        "error_comun": "No verificar la vigencia de credenciales, consignas o formularios oficiales antes de coordinar o tramitar.",
        "orden": ["spd_portal", "spd_descargables", "antecedentes", "ley_bcn", "claveunica", "estudios"],
        "destacados": {"spd_portal", "spd_descargables", "antecedentes", "ley_bcn"},
    },
    "Vigilante Privado": {
        "etiqueta": "Vigilante Privado",
        "resumen": "Para **Vigilante Privado** (condiciones legales, medios y recinto autorizado): prioriza **Antecedentes Fines Especiales**, **Licencia/Estudios**, **Ley N° 21.659** y **Plataforma SPD**.",
        "error_comun": "Pasar por alto las exigencias específicas de habilitación, recinto autorizado y uso de medios según la ley.",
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

FAQ_RAPIDAS = [
    ("1. ¿Qué regula?", "¿De qué trata la Ley N° 21.659?", "Regula la seguridad privada como labor preventiva y complementaria a la seguridad pública, fijando categorías de personal, requisitos, deberes, prohibiciones, medios y fiscalización (SPD y Carabineros)."),
    ("2. Requisitos", "¿Qué requisitos pide la ley?", "Ser mayor de edad, tener salud física y psíquica compatible, educación media o equivalente, castellano, sin condenas por crimen/simple delito ni VIF, y residencia definitiva si es extranjero."),
    ("3. Cargos", "¿Qué cargos contempla?", "Guardia de seguridad (sin armas), vigilante privado (con autorización y condiciones específicas), y funciones como operadores CCTV, porteros, rondines, asesores, capacitadores y jefes/encargados."),
    ("4. Deberes", "¿Cuáles son los deberes?", "Actuar conforme a la ley respetando derechos humanos y personas vulnerables, cumplir instrucciones de autoridad y consignas del servicio, y mantener condiciones y credencial al día."),
    ("5. Rol SPD", "¿Qué rol cumple la SPD y Carabineros?", "La Subsecretaría de Prevención del Delito regula, registra y acredita; Carabineros de Chile participa en la fiscalización y control operativo conforme a la ley."),
    ("6. Inhabilidades", "¿Qué situaciones impiden trabajar?", "Condenas por crimen, simple delito o violencia intrafamiliar; acusaciones por armas, drogas, terrorismo o lavado de activos; baja disciplinaria en FF. AA./fuerzas de orden; o sanciones graves recientes."),
    ("7. Capacitación", "¿Qué exige sobre cursos?", "Exige aprobar los cursos y exámenes de capacitación fijados por la normativa y obtener la acreditación o credencial correspondiente según función y nivel de riesgo."),
    ("8. Armas y medios", "¿Qué dice sobre armas y medios?", "Los guardias de seguridad tienen prohibido portar o usar armas de fuego y elementos cortantes o punzantes; los vigilantes privados solo operan bajo autorización y condiciones legales."),
    ("9. Deber de reserva", "¿Qué dice sobre confidencialidad?", "Obliga a guardar reserva sobre la información conocida por el servicio incluso tras cesar funciones, salvo excepciones legales o requerimiento de autoridad competente."),
    ("10. Sanciones", "¿Qué sanciones contempla?", "Fiscalización y sanciones administrativas por infracciones leves, graves o gravísimas, además de responsabilidades penales cuando la ley lo establece."),
]

STOPWORDS = frozenset({
    "para", "como", "sobre", "tiene", "pide", "dice", "segun", "según",
    "cuales", "cuáles", "que", "qué", "donde", "dónde", "cuando", "cuándo",
    "esta", "este", "las", "los", "del", "por", "con",
})


def buscar_en_pdf(consulta: str) -> str:
  paginas = INDICE_PDF["paginas"]
  indice = INDICE_PDF["indice"]
  if not paginas:
    return "No hay texto extraído de `ley_21659.pdf`. Usa las 10 preguntas rápidas de arriba."
  palabras = [
      p.lower()
      for p in re.findall(r"[a-záéíóúñü0-9]{4,}", consulta)
      if p.lower() not in STOPWORDS
  ]
  if not palabras:
    return "Escribe una palabra clave (ej: *requisitos*, *guardia*, *reserva*, *multa*, *curso*)."
  puntajes = {}
  for tok in palabras:
    for idx in indice.get(tok, ()):
      puntajes[idx] = puntajes.get(idx, 0) + 1
  if not puntajes:
    return f"Sin coincidencias directas para **{consulta}** en el PDF cargado."
  top = sorted(puntajes.items(), key=lambda x: x[1], reverse=True)[:3]
  return "\n\n".join(f"- **{paginas[idx][0]}:** {paginas[idx][1]}..." for idx, _ in top)


def renderizar_auditor_archivo():
  with st.expander("🔎 Auditor rápido de archivo antes de subir (PDF o imagen)"):
    tipo_doc = st.selectbox(
        "Tipo de documento:",
        list(PREFIJOS_DOCUMENTO.keys()),
        key="auditor_tipo_doc",
    )
    archivo = st.file_uploader(
        "Selecciona tu archivo para revisarlo al instante (no se guarda):",
        type=["pdf", "jpg", "jpeg", "png", "webp"],
        key="auditor_archivo_subido",
    )
    if not archivo:
      st.caption("Revisa peso, formato, texto en PDF o resolución de imagen antes de cargar el archivo.")
      return

    raw = archivo.getvalue()
    tam_mb = len(raw) / (1024 * 1024)
    ext = os.path.splitext(archivo.name.lower())[1] or ".bin"
    nombre_sugerido = f"{PREFIJOS_DOCUMENTO[tipo_doc]}{ext}"

    st.write(f"**Archivo:** `{archivo.name}` • **Peso:** `{tam_mb:.2f} MB`")
    st.write(f"**Nombre limpio sugerido:** `{nombre_sugerido}`")

    if tam_mb > 5.0:
      st.warning("Supera los 5 MB: conviene comprimir o reducir peso antes de subirlo a un formulario web.")
    else:
      st.success("Peso dentro de un rango manejable para carga web.")

    if ext == ".pdf":
      try:
        reader = PdfReader(io.BytesIO(raw))
        n_pags = len(reader.pages)
        texto_total = "".join((p.extract_text() or "").strip() for p in reader.pages)
        if texto_total:
          st.info(f"PDF de **{n_pags} pág(s)** con texto seleccionable/digital detectado.")
        else:
          st.warning(
              f"PDF de **{n_pags} pág(s)** sin texto extraíble: parece escaneado o imagen. Verifica que se lea nítido y completo."
          )
      except Exception:
        st.error("No se pudo leer la estructura interna del PDF; revisa que el archivo no esté dañado.")
    else:
      try:
        img = Image.open(io.BytesIO(raw))
        ancho, alto = img.size
        st.write(f"**Resolución:** `{ancho} x {alto} px`")
        if min(ancho, alto) < 600:
          st.warning("Resolución baja: una foto pequeña puede verse borrosa en datos o sellos.")
        else:
          st.success("Resolución adecuada para lectura visual.")
      except Exception:
        st.warning("No se pudieron leer las dimensiones de la imagen; revisa que abra correctamente.")


# --- CINTA SUPERIOR MÓVIL ---
logos_sup = (
    (logo_spd_uri, "Subsecretaría de Prevención del Delito"),
    (logo_carabineros_uri, "Carabineros de Chile"),
    (logo_anza_uri, "ANZA Seguridad"),
)
sup_items = "".join(
    f'<span class="cinta-superior-item"><img class="cinta-superior-logo-img" src="{u}" alt="{a}"></span>'
    for _ in range(4)
    for u, a in logos_sup
)
st.markdown(
    f'<div class="cinta-superior-wrap"><div class="cinta-pista">{sup_items}</div></div>',
    unsafe_allow_html=True,
)

# --- ENCABEZADO ---
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-pill">Ley N° 21.659 • Certificados y Normativa</div>
        <h1 class="hero-title">Acceso a Certificados y Consulta Ley N° 21.659</h1>
        <p class="hero-sub">Elige tu rol para ajustar la documentación y los enlaces oficiales según la ley.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- CINTA SELECTORA DE ROL ---
st.markdown('<div class="cinta-roles-box">', unsafe_allow_html=True)
st.caption("Selecciona qué documentación necesitas recopilar según tu rol o cargo:")
rol_elegido = st.segmented_control(
    "Rol de seguridad privada",
    options=list(ROLES_DOCUMENTACION.keys()),
    default="Todos",
    label_visibility="collapsed",
) or "Todos"
cfg_rol = ROLES_DOCUMENTACION[rol_elegido]
st.markdown(
    f'<div class="rol-resumen-banner"><b>📌 {cfg_rol["etiqueta"]}:</b> {cfg_rol["resumen"]}</div>',
    unsafe_allow_html=True,
)
st.markdown("</div>", unsafe_allow_html=True)

# --- DOS COLUMNAS EQUILIBRADAS ---
col_certs, col_bot = st.columns([1.15, 1.0], gap="medium")

with col_certs:
  st.markdown('<div class="panel-limpio">', unsafe_allow_html=True)
  st.markdown(
      f'<div class="panel-titulo">📄 Documentación y Enlaces — {cfg_rol["etiqueta"]}</div>',
      unsafe_allow_html=True,
  )

  st.markdown(
      f'<div class="alerta-error-rol"><b>⚠️ Evita este fallo frecuente:</b> {cfg_rol["error_comun"]}</div>',
      unsafe_allow_html=True,
  )

  filtro_enlace = st.text_input(
      "Filtrar enlaces por palabra clave:",
      placeholder="Ej: antecedentes, estudios, clave, spd, ley...",
      key="inp_filtro_enlace",
      label_visibility="collapsed",
  ).strip().lower()

  ids_visibles = [
      doc_id
      for doc_id in cfg_rol["orden"]
      if doc_id in PAGINAS_CERTIFICADOS
      and (
          not filtro_enlace
          or filtro_enlace in PAGINAS_CERTIFICADOS[doc_id]["titulo"].lower()
          or filtro_enlace in PAGINAS_CERTIFICADOS[doc_id]["desc"].lower()
      )
  ]

  destacados_set = cfg_rol["destacados"]

  if ids_visibles:
    for fila in range(0, len(ids_visibles), 2):
      c1, c2 = st.columns(2, gap="small")
      for slot, doc_id in zip([c1, c2], ids_visibles[fila : fila + 2]):
        item = PAGINAS_CERTIFICADOS[doc_id]
        es_prioritario = doc_id in destacados_set
        clase_tarjeta = "tarjeta-enlace-destacada" if es_prioritario and rol_elegido != "Todos" else "tarjeta-enlace"
        etiqueta_prio = " • Prioritario para el rol" if es_prioritario and rol_elegido != "Todos" else ""
        with slot:
          st.markdown(
              f'<div class="{clase_tarjeta}">'
              f'<div class="tarjeta-enlace-titulo">{item["titulo"]}{etiqueta_prio}</div>'
              f'<div class="tarjeta-enlace-desc">{item["desc"]}</div>'
              f"</div>",
              unsafe_allow_html=True,
          )
          st.link_button(item["boton"], item["url"], use_container_width=True)
  else:
    st.info("No hay enlaces que coincidan con ese filtro. Limpia el texto para ver todos.")

  render_requisitos_fechas(height=590)
  renderizar_auditor_archivo()

  st.markdown("</div>", unsafe_allow_html=True)

with col_bot:
  st.markdown('<div class="panel-limpio">', unsafe_allow_html=True)
  st.markdown('<div class="panel-titulo">⚖️ Consulta Rápida — Ley N° 21.659</div>', unsafe_allow_html=True)

  guardia_bytes = cargar_bytes_guardia()
  if guardia_bytes:
    st.image(io.BytesIO(guardia_bytes), use_container_width=True)

  render_capsula_video(height=430)

  if "resp_bot" not in st.session_state:
    st.session_state.resp_bot = ""
    st.session_state.titulo_bot = ""

  st.markdown('<div class="faq-compacta-wrap">', unsafe_allow_html=True)
  for fila in range(0, len(FAQ_RAPIDAS), 2):
    f1, f2 = st.columns(2, gap="small")
    for slot, (corto, titulo_q, resp_q) in zip([f1, f2], FAQ_RAPIDAS[fila : fila + 2]):
      with slot:
        if st.button(corto, key=f"faq_{corto}", use_container_width=True):
          st.session_state.titulo_bot = titulo_q
          st.session_state.resp_bot = resp_q
  st.markdown("</div>", unsafe_allow_html=True)

  consulta_libre = st.text_input(
      "Buscar palabra en el PDF:",
      placeholder="Ej: requisitos, multa, guardia...",
      key="inp_consulta_pdf",
  )
  if st.button("🔎 Buscar en PDF", type="primary", use_container_width=True) and consulta_libre.strip():
    st.session_state.titulo_bot = consulta_libre.strip()
    st.session_state.resp_bot = buscar_en_pdf(consulta_libre.strip())

  if st.session_state.resp_bot:
    st.markdown(f"**{st.session_state.titulo_bot}**")
    st.markdown(st.session_state.resp_bot)

  st.markdown("</div>", unsafe_allow_html=True)

# --- CINTA INFERIOR MÓVIL ---
derechos = ("Todos los derechos reservados", "© 2026 • Todos los derechos reservados")
foot_items = "".join(
    f'<span class="cinta-footer-item"><img class="cinta-footer-logo" src="{logo_dev_uri}" alt="Logo"><span class="cinta-footer-badge">{t}</span></span>'
    for _ in range(3)
    for t in derechos
)
st.markdown(
    f'<div class="cinta-footer-wrap"><div class="cinta-pista">{foot_items}</div></div>',
    unsafe_allow_html=True,
)