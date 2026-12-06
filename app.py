import base64
import datetime
import io
import json
import os
from google import genai
from google.genai import types
from pypdf import PdfReader
import streamlit as st

st.set_page_config(
    page_title="Tu asistente personal de tramites y normativa",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)


def carpetas_activas():
  return [c for c in ["data", "datos"] if os.path.isdir(c)]


def detectar_mime_por_bytes(raw: bytes, fallback_nombre: str = "") -> str:
  bajo = fallback_nombre.lower()
  if raw.startswith(b"\x89PNG\r\n\x1a\n") or bajo.endswith(".png"):
    return "image/png"
  if raw.startswith(b"RIFF") and b"WEBP" in raw[:16] or bajo.endswith(".webp"):
    return "image/webp"
  if raw.startswith(b"\xff\xd8\xff") or bajo.endswith((".jpg", ".jpeg")):
    return "image/jpeg"
  return "image/jpeg"


def buscar_archivos_coincidentes(
    rutas_exactas, claves_nombre, extensiones=(".jpg", ".jpeg", ".png", ".webp")
):
  candidatos = []
  for r in rutas_exactas:
    if os.path.isfile(r) and r not in candidatos:
      candidatos.append(r)

  claves = tuple(k.lower() for k in claves_nombre if k)
  for carpeta in carpetas_activas():
    for archivo in sorted(os.listdir(carpeta)):
      ruta_full = os.path.join(carpeta, archivo)
      if not os.path.isfile(ruta_full):
        continue
      bajo = archivo.lower()
      _, ext = os.path.splitext(bajo)
      if any(k in bajo for k in claves) and (
          ext in extensiones or ext == "" or ext == "."
      ):
        if ruta_full not in candidatos:
          candidatos.append(ruta_full)

  for archivo in sorted(os.listdir(".")):
    if not os.path.isfile(archivo):
      continue
    bajo = archivo.lower()
    _, ext = os.path.splitext(bajo)
    if any(k in bajo for k in claves) and (
        ext in extensiones or ext == "" or ext == "."
    ):
      if archivo not in candidatos:
        candidatos.append(archivo)

  return candidatos


@st.cache_data(show_spinner=False)
def imagen_a_data_uri(rutas_candidatas, claves_carpeta=None):
  claves = (
      tuple(claves_carpeta)
      if isinstance(claves_carpeta, (list, tuple))
      else ((claves_carpeta,) if claves_carpeta else ())
  )
  for ruta in buscar_archivos_coincidentes(rutas_candidatas, claves):
    try:
      with open(ruta, "rb") as f:
        raw = f.read()
      if not raw:
        continue
      mime = detectar_mime_por_bytes(raw, ruta)
      encoded = base64.b64encode(raw).decode("ascii")
      return f"data:{mime};base64,{encoded}", ruta
    except Exception:
      continue
  return None, None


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
    <text x="60" y="51" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#6B7280">Subsecretaría</text>
    <text x="60" y="63" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#6B7280">de Prevención</text>
    <text x="60" y="75" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="10.5" font-weight="700" fill="#6B7280">del Delito</text>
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

fondo_url, ruta_fondo_activa = imagen_a_data_uri(
    [
        "data/fondo_app.jpg",
        "datos/fondo_app.jpg",
        "datos/datafondo_app.jpg",
        "datafondo_app.jpg",
    ],
    claves_carpeta=("fondo_app",),
)
logo_carabineros_url, ruta_logo_carabineros = imagen_a_data_uri(
    [
        "data/escudo_carabineros.png",
        "datos/escudo_carabineros.png",
        "datos/dataescudo_carabineros",
        "dataescudo_carabineros",
    ],
    claves_carpeta=("carabineros",),
)
logo_spd_url, ruta_logo_spd = imagen_a_data_uri(
    [
        "data/logo_spd.png",
        "datos/logo_spd.png",
        "datos/datalogo_spd",
        "datalogo_spd",
    ],
    claves_carpeta=("spd", "prevencion", "subsecretaria"),
)
logo_anza_url, ruta_logo_anza = imagen_a_data_uri(
    [
        "data/logo_anza.png",
        "datos/logo_anza.png",
        "datos/datalogo_anza",
        "datalogo_anza",
    ],
    claves_carpeta=("anza",),
)
logo_desarrollador_url, ruta_logo_dev = imagen_a_data_uri(
    [
        "data/adrian_cazor_logo.jpg",
        "datos/adrian_cazor_logo.jpg",
        "datos/dataadrian_cazor_logo.jpg",
        "dataadrian_cazor_logo.jpg",
    ],
    claves_carpeta=("adrian_cazor",),
)

logo_spd_activo = logo_spd_url or LOGO_SPD_FALLBACK
logo_carabineros_activo = logo_carabineros_url or LOGO_CARABINEROS_FALLBACK
logo_anza_activo = logo_anza_url or LOGO_ANZA_FALLBACK
logo_footer_activo = logo_desarrollador_url or LOGO_DEV_SVG_FALLBACK

fondo_css = (
    f"""
        background-image: linear-gradient(180deg, rgba(241, 245, 249, 0.86) 0%, rgba(235, 240, 246, 0.88) 100%), url("{fondo_url}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    """
    if fondo_url
    else """
        background: linear-gradient(180deg, #F1F5F9 0%, #E8EEF5 100%);
    """
)

st.markdown(
    f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

        @keyframes desplazarCintaContinua {{
            0% {{ transform: translateX(0%); }}
            100% {{ transform: translateX(-50%); }}
        }}

        html, body, [class*="css"] {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #1E293B;
        }}
        .stApp, div[data-testid="stAppViewContainer"], div[data-testid="stMain"] {{
            {fondo_css}
            color: #1E293B;
            overflow-x: hidden;
        }}
        div[data-testid="stMain"] > div {{ background-color: transparent !important; }}
        section[data-testid="stSidebar"] {{
            background: linear-gradient(180deg, rgba(248, 250, 252, 0.98) 0%, rgba(226, 234, 243, 0.97) 100%);
            border-right: 1px solid #CBD5E1;
        }}
        .admin-header {{
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.98) 0%, rgba(244, 247, 251, 0.97) 100%);
            border: 1px solid #CBD5E1;
            border-left: 6px solid #1E3A5F;
            border-radius: 12px;
            padding: 18px 22px;
            margin-bottom: 12px;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        }}
        .admin-tag {{
            display: inline-block;
            font-size: 0.74rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #1E3A5F;
            background-color: #E0E7FF;
            border: 1px solid #C7D2FE;
            padding: 3px 10px;
            border-radius: 999px;
            margin-bottom: 7px;
        }}
        .admin-title {{ font-size: 1.55rem; font-weight: 700; color: #0F172A; margin: 0 0 5px 0; line-height: 1.25; }}
        .admin-sub {{ font-size: 0.94rem; color: #334155; margin: 0; line-height: 1.48; }}

        .cinta-superior-movil-wrap {{
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.98) 0%, rgba(241, 245, 249, 0.97) 100%);
            border: 1px solid #CBD5E1;
            border-left: 5px solid #1E3A5F;
            border-radius: 12px;
            padding: 8px 0;
            margin-bottom: 14px;
            overflow: hidden;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
        }}
        .cinta-superior-item {{
            display: inline-flex;
            align-items: center;
            padding: 2px 34px;
            white-space: nowrap;
        }}
        .cinta-superior-logo-img {{
            height: 48px;
            width: auto;
            max-width: 150px;
            object-fit: contain;
            border-radius: 8px;
        }}

        .cinta-institucional-pista {{
            display: flex;
            width: max-content;
            will-change: transform;
            animation: desplazarCintaContinua 42s linear infinite;
        }}
        .cinta-footer-wrap {{
            background: linear-gradient(135deg, #090E21 0%, #111A38 100%);
            border: 1px solid #1E293B;
            border-left: 5px solid #38BDF8;
            border-radius: 12px;
            padding: 10px 0;
            margin-top: 14px;
            margin-bottom: 8px;
            overflow: hidden;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.12);
        }}
        .cinta-footer-item {{
            display: inline-flex;
            align-items: center;
            gap: 12px;
            padding: 2px 28px;
            font-size: 0.86rem;
            font-weight: 600;
            color: #F8FAFC;
            white-space: nowrap;
        }}
        .cinta-footer-logo {{
            height: 36px;
            width: auto;
            border-radius: 7px;
            border: 1px solid rgba(148, 163, 184, 0.45);
            object-fit: cover;
        }}
        .cinta-footer-badge {{
            font-size: 0.75rem;
            font-weight: 700;
            padding: 3px 11px;
            border-radius: 999px;
            background-color: rgba(56, 189, 248, 0.18);
            color: #7DD3FC;
            border: 1px solid rgba(125, 211, 252, 0.45);
        }}

        .admin-card {{
            background-color: rgba(255, 255, 255, 0.97);
            border: 1px solid #CBD5E1;
            border-radius: 12px;
            padding: 15px 17px;
            margin-bottom: 12px;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
            transition: all 0.2s ease;
        }}
        .status-listo {{
            border-left: 5px solid #0F766E !important;
            background: linear-gradient(90deg, rgba(240, 253, 250, 0.98) 0%, rgba(255, 255, 255, 0.98) 38%) !important;
        }}
        .status-tramite {{
            border-left: 5px solid #B45309 !important;
            background: linear-gradient(90deg, rgba(255, 251, 235, 0.98) 0%, rgba(255, 255, 255, 0.98) 38%) !important;
        }}
        .status-pendiente {{
            border-left: 5px solid #64748B !important;
            background-color: rgba(255, 255, 255, 0.98) !important;
        }}
        .badge-estado {{
            display: inline-block; font-size: 0.72rem; font-weight: 700;
            padding: 2px 9px; border-radius: 999px; margin-bottom: 6px;
        }}
        .badge-listo {{ background-color: #CCFBF1; color: #115E59; border: 1px solid #5EEAD4; }}
        .badge-tramite {{ background-color: #FEF3C7; color: #92400E; border: 1px solid #FCD34D; }}
        .badge-pendiente {{ background-color: #F1F5F9; color: #334155; border: 1px solid #CBD5E1; }}
        .course-banner {{
            background: linear-gradient(135deg, #F0F6FC 0%, #E6EFF8 100%);
            border: 1px solid #BFD3E6; border-left: 5px solid #1E3A5F;
            border-radius: 10px; padding: 13px 15px; margin-bottom: 14px; color: #0F172A;
        }}
        .sub-group-title {{
            font-size: 0.84rem; font-weight: 700; text-transform: uppercase;
            letter-spacing: 0.04em; color: #1E3A5F; background-color: #E8EEF5;
            border: 1px solid #C5D3E2; border-radius: 8px; padding: 7px 12px; margin: 12px 0 10px 0;
        }}
        .privacy-box {{
            background: linear-gradient(135deg, #F0FDFA 0%, #F8FAFC 100%);
            border: 1px solid #99F6E4; border-left: 5px solid #0F766E;
            border-radius: 10px; padding: 13px 15px; margin: 10px 0 12px 0;
            color: #0F172A; font-size: 0.87rem; line-height: 1.48;
        }}
        .section-heading {{
            font-size: 1.04rem; font-weight: 700; color: #0F172A;
            margin: 0 0 12px 0; padding-bottom: 7px; border-bottom: 2px solid #E2E8F0;
        }}
        .doc-title {{ font-size: 0.98rem; font-weight: 700; color: #0F172A; margin-bottom: 4px; }}
        .doc-meta {{ font-size: 0.87rem; color: #334155; line-height: 1.45; }}

        input, textarea, [data-baseweb="input"] input, [data-baseweb="textarea"] textarea {{
            background-color: #FFFFFF !important; color: #0F172A !important;
            border-color: #94A3B8 !important; border-radius: 8px !important;
            font-size: 16px !important;
        }}
        input:focus, textarea:focus, [data-baseweb="input"] input:focus, [data-baseweb="textarea"] textarea:focus {{
            background-color: #FFFFFF !important; color: #0F172A !important;
            border-color: #1E3A5F !important; box-shadow: 0 0 0 2px rgba(30, 58, 95, 0.16) !important;
        }}
        [data-baseweb="select"] > div {{
            background-color: #FFFFFF !important; color: #0F172A !important;
            border-color: #94A3B8 !important; border-radius: 8px !important;
            min-height: 42px !important;
        }}
        [data-baseweb="select"] span, [data-baseweb="select"] div {{ color: #0F172A !important; }}
        ul[data-baseweb="menu"] li, div[data-baseweb="popover"] li {{
            background-color: #FFFFFF !important; color: #0F172A !important;
        }}
        .stButton > button {{
            background-color: #F8FAFC; color: #0F172A; border: 1px solid #CBD5E1;
            border-radius: 8px; font-weight: 500; text-align: left; transition: all 0.15s ease;
            min-height: 42px;
        }}
        .stButton > button:hover {{ background-color: #EBF2F8; color: #1E3A5F; border-color: #8BA7C4; }}
        .stButton > button[kind="primary"] {{
            background: linear-gradient(135deg, #1E3A5F 0%, #152A46 100%);
            color: #FFFFFF; border-color: #1E3A5F; font-weight: 600; text-align: center;
        }}
        .stButton > button[kind="primary"]:hover {{
            background: linear-gradient(135deg, #264975 0%, #1C3658 100%); color: #FFFFFF;
        }}
        div[data-testid="stMetricValue"] {{ font-size: 1.25rem; font-weight: 700; color: #1E3A5F; }}

        @media (max-width: 768px) {{
            .block-container {{
                padding: 0.75rem 0.7rem 2rem 0.7rem !important;
            }}
            .admin-header {{
                padding: 13px 14px;
                border-left-width: 4px;
                border-radius: 10px;
                margin-bottom: 10px;
            }}
            .admin-tag {{
                font-size: 0.66rem;
                padding: 2px 8px;
            }}
            .admin-title {{
                font-size: 1.22rem;
            }}
            .admin-sub {{
                font-size: 0.84rem;
                line-height: 1.4;
            }}
            .cinta-superior-movil-wrap {{
                padding: 6px 0;
                margin-bottom: 10px;
                border-radius: 10px;
            }}
            .cinta-superior-item {{
                padding: 2px 18px;
            }}
            .cinta-superior-logo-img {{
                height: 36px;
                max-width: 110px;
            }}
            .admin-card {{
                padding: 12px 13px;
                border-radius: 10px;
                margin-bottom: 10px;
            }}
            .section-heading {{
                font-size: 0.98rem;
                margin-bottom: 10px;
            }}
            .course-banner {{
                padding: 10px 12px;
                margin-bottom: 10px;
            }}
            .doc-title {{
                font-size: 0.93rem;
            }}
            .doc-meta {{
                font-size: 0.83rem;
            }}
            button[data-baseweb="tab"] {{
                padding: 8px 10px !important;
                font-size: 0.8rem !important;
            }}
            .cinta-footer-wrap {{
                padding: 8px 0;
                margin-top: 10px;
                border-radius: 10px;
            }}
            .cinta-footer-item {{
                gap: 8px;
                padding: 2px 16px;
            }}
            .cinta-footer-logo {{
                height: 28px;
            }}
            .cinta-footer-badge {{
                font-size: 0.68rem;
                padding: 2px 8px;
            }}
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None
MODELOS_CANDIDATOS = [
    "gemini-3.5-flash-lite",
    "gemini-3-flash-preview",
    "gemini-2.5-flash-lite",
]


def generar_con_respaldo(contents, config=None):
  if client is None:
    raise RuntimeError("No se encontró GEMINI_API_KEY en el entorno.")
  ultimo_error = None
  for nombre_modelo in MODELOS_CANDIDATOS:
    try:
      return client.models.generate_content(
          model=nombre_modelo, contents=contents, config=config
      )
    except Exception as exc:
      ultimo_error = exc
      if "404" in str(exc) or "NOT_FOUND" in str(exc):
        continue
      raise
  raise ultimo_error


@st.cache_data(show_spinner=False)
def cargar_ley_21659():
  bloques, cargados = [], []
  rutas_pdf = buscar_archivos_coincidentes(
      [
          "data/ley_21659.pdf",
          "datos/ley_21659.pdf",
          "datos/datalley_21659.pdf",
          "data/decreto_209.pdf",
          "datos/decreto_209.pdf",
      ],
      ("ley_21659", "decreto_209"),
      extensiones=(".pdf",),
  )
  for ruta in rutas_pdf:
    try:
      reader = PdfReader(ruta)
      total_pags = len(reader.pages)
      tiene_texto = False
      for idx_pag, pagina in enumerate(reader.pages, start=1):
        contenido = (pagina.extract_text() or "").strip()
        if contenido:
          tiene_texto = True
          bloques.append(f"[{ruta} | Página {idx_pag}/{total_pags}]\n{contenido}")
      if tiene_texto:
        cargados.append(f"{ruta} ({total_pags} págs.)")
    except Exception:
      continue
  return "\n\n".join(bloques), cargados


texto_normativa, archivos_cargados = cargar_ley_21659()


def obtener_imagen_guardia():
  candidatas = buscar_archivos_coincidentes(
      [
          "data/guardia_bot.jpg",
          "datos/guardia_bot.jpg",
          "data/guardia_bot.png",
          "datos/guardia_bot.png",
      ],
      ("guardia_bot", "guardia"),
  )
  for ruta in candidatas:
    try:
      with open(ruta, "rb") as f:
        raw = f.read()
      if raw:
        return io.BytesIO(raw)
    except Exception:
      continue
  return None


def cifrar_visual(valor: str) -> str:
  if not valor:
    return "No registrado"
  token = base64.urlsafe_b64encode(valor.encode("utf-8")).decode("ascii")
  return f"••••• [{token[:8]}…]"


def mostrar_dato_sensible(valor: str, revelar: bool) -> str:
  if not valor:
    return "Sin registrar"
  return valor if revelar else cifrar_visual(valor)


def estilo_por_estado(estado: str):
  if estado == "Listo":
    return "status-listo", "badge-listo", "Listo"
  if estado == "En trámite":
    return "status-tramite", "badge-tramite", "En trámite"
  return "status-pendiente", "badge-pendiente", "Por obtener"


def campos_faltantes_perfil(exp_data: dict):
  campos = [
      ("nombre", "Nombre completo"),
      ("rut", "RUT"),
      ("domicilio", "Domicilio"),
      ("comuna", "Comuna"),
  ]
  return [
      etiqueta
      for clave, etiqueta in campos
      if not (exp_data.get(clave) or "").strip()
  ]


PUENTE_DOCUMENTOS = [
    {
        "id": "claveunica",
        "documento": "ClaveÚnica",
        "para_que": (
            "Autenticación digital para ingresar a portales del Estado y"
            " descargar certificados en línea."
        ),
        "como_recuperar": (
            "Entra al portal oficial, selecciona 'Activar' o 'Recuperar' y"
            " sigue el flujo de validación."
        ),
        "boton": "Abrir ClaveÚnica ↗",
        "url": "https://claveunica.gob.cl/",
    },
    {
        "id": "spd_portal",
        "documento": (
            "Plataforma de Seguridad Privada (SPD) — Credenciales y Trámites"
        ),
        "para_que": (
            "Consultar estado de habilitación, trámites y documentos de"
            " seguridad privada."
        ),
        "como_recuperar": (
            "Inicia sesión con ClaveÚnica en la Plataforma de Seguridad Privada"
            " y revisa tu perfil."
        ),
        "boton": "Abrir Plataforma SPD ↗",
        "url": "https://segprivada.minsegpublica.gob.cl/",
    },
    {
        "id": "spd_descargables",
        "documento": "Formularios y Documentos Descargables Oficiales (SPD)",
        "para_que": (
            "Revisar y descargar formatos oficiales publicados por la"
            " autoridad del sector."
        ),
        "como_recuperar": (
            "Ingresa a la sección de descargables y ubica el documento"
            " correspondiente a tu gestión."
        ),
        "boton": "Abrir Descargables SPD ↗",
        "url": "https://segprivada.minsegpublica.gob.cl/descargables",
    },
    {
        "id": "antecedentes",
        "documento": "Certificado de Antecedentes para Fines Especiales",
        "para_que": (
            "Acreditar requisitos de idoneidad solicitados para trámites o"
            " postulaciones."
        ),
        "como_recuperar": (
            "Entra al Registro Civil con RUN y ClaveÚnica, selecciona"
            " 'Antecedentes' y elige 'Fines Especiales'."
        ),
        "boton": "Abrir Registro Civil ↗",
        "url": "https://www.registrocivil.cl/",
    },
    {
        "id": "estudios",
        "documento": "Certificado Anual de Estudios / Licencia Enseñanza Media",
        "para_que": "Acreditar el nivel educacional exigido por la Ley N° 21.659.",
        "como_recuperar": (
            "Ingresa al portal de certificados de MINEDUC con ClaveÚnica o"
            " datos requeridos y descarga el PDF."
        ),
        "boton": "Abrir Certificados MINEDUC ↗",
        "url": "https://certificados.mineduc.cl/",
    },
    {
        "id": "ley_bcn",
        "documento": (
            "Texto Oficial Ley N° 21.659 (Biblioteca del Congreso Nacional)"
        ),
        "para_que": (
            "Consultar directamente el texto legal vigente y sus artículos"
            " oficiales."
        ),
        "como_recuperar": (
            "Abre la ficha de la Ley N° 21.659 en BCN para revisar artículos,"
            " definiciones y disposiciones."
        ),
        "boton": "Abrir Ley 21.659 (BCN) ↗",
        "url": "https://www.bcn.cl/leychile/navegar?idNorma=1202067",
    },
]

CURSOS_CONFIG = {
    "Curso Guardia de Seguridad": {
        "etiqueta": "Entorno: Curso Guardia de Seguridad",
        "titulo_seccion_docs": (
            "Documentos y Portales Requeridos — Guardia de Seguridad"
        ),
        "subtitulo_seccion_docs": (
            "Prioriza acceso digital, idoneidad, estudios y consulta en la"
            " Plataforma SPD."
        ),
        "grupo_principal_titulo": (
            "1. Documentos Requeridos para Habilitación / Postulación"
        ),
        "grupo_secundario_titulo": "2. Plataformas SPD y Respaldo Legal",
        "campo_extra_label": "Turno o tipo de recinto de interés",
        "campo_extra_placeholder": "Ej: Turno rotativo / Condominio o comercio",
        "resumen_extra_label": "Recinto / Turno",
        "enfoque": (
            "Formación o habilitación base para control de accesos, rondas,"
            " prevención y reporte operativo."
        ),
        "prioridades": (
            "ClaveÚnica, Antecedentes Fines Especiales, Licencia/Estudios y"
            " consulta en Plataforma SPD."
        ),
        "docs_principales_ids": ["claveunica", "antecedentes", "estudios"],
        "docs_secundarios_ids": ["spd_portal", "spd_descargables", "ley_bcn"],
        "ajustes_docs": {},
        "checklist": [
            (
                "Cédula de identidad vigente y copia legible lista para"
                " presentación."
            ),
            (
                "Certificado de antecedentes para fines especiales emitido"
                " recientemente."
            ),
            (
                "Certificado anual de estudios o licencia de enseñanza media"
                " descargado."
            ),
            (
                "Verificación de requisitos y pasos vigentes en la Plataforma"
                " SPD."
            ),
            (
                "Revisión de fechas, arancel y condiciones antes de inscribir el"
                " curso."
            ),
        ],
        "faq_indices": [1, 2, 3, 6, 0, 5, 7, 8, 4, 9],
    },
    "Curso Operador CCTV": {
        "etiqueta": "Entorno: Curso Operador CCTV",
        "titulo_seccion_docs": "Documentos y Portales Requeridos — Operador CCTV",
        "subtitulo_seccion_docs": (
            "Enfocado en identidad digital, antecedentes vigentes, estudios y"
            " directrices SPD."
        ),
        "grupo_principal_titulo": (
            "1. Documentos Base para Operación y Monitoreo CCTV"
        ),
        "grupo_secundario_titulo": (
            "2. Formatos SPD, Escolaridad y Marco Legal"
        ),
        "campo_extra_label": "Tipo de central o sistema de monitoreo",
        "campo_extra_placeholder": "Ej: Central de cámaras / Monitoreo remoto",
        "resumen_extra_label": "Central / CCTV",
        "enfoque": (
            "Capacitación orientada a vigilancia electrónica, detección de"
            " incidencias, protocolos de aviso y registro."
        ),
        "prioridades": (
            "ClaveÚnica, Antecedentes Fines Especiales, respaldo de estudios y"
            " lineamientos SPD."
        ),
        "docs_principales_ids": ["claveunica", "antecedentes", "spd_portal"],
        "docs_secundarios_ids": ["estudios", "spd_descargables", "ley_bcn"],
        "ajustes_docs": {},
        "checklist": [
            (
                "ClaveÚnica activa y comprobada para trámites y consultas en"
                " línea."
            ),
            (
                "Certificado de antecedentes para fines especiales al día"
                " para postulación."
            ),
            (
                "Respaldo de estudios o certificaciones previas reunido en"
                " carpeta digital."
            ),
            (
                "Revisión de obligaciones de reserva y protocolos en la"
                " Plataforma SPD."
            ),
            (
                "Confirmación de horario, modalidad y temario del programa de"
                " monitoreo."
            ),
        ],
        "faq_indices": [6, 2, 8, 3, 1, 5, 0, 9, 4, 7],
    },
    "Curso Supervisor de Seguridad": {
        "etiqueta": "Entorno: Curso Supervisor de Seguridad",
        "titulo_seccion_docs": (
            "Documentos y Portales Requeridos — Supervisor de Seguridad"
        ),
        "subtitulo_seccion_docs": (
            "Prioriza consulta en Plataforma SPD, descargables oficiales e"
            " idoneidad vigente."
        ),
        "grupo_principal_titulo": (
            "1. Plataforma SPD, Descargables e Idoneidad para Supervisión"
        ),
        "grupo_secundario_titulo": (
            "2. Identidad Digital, Escolaridad y Ley Vigente"
        ),
        "campo_extra_label": "Área operativa o dotación a supervisar",
        "campo_extra_placeholder": "Ej: Supervisión de turnos / Zona asignada",
        "resumen_extra_label": "Área / Dotación",
        "enfoque": (
            "Orientado a coordinación de equipos, verificación de consignas,"
            " control de turnos y reporte."
        ),
        "prioridades": (
            "Estado vigente en Plataforma SPD, Antecedentes Fines Especiales y"
            " formularios SPD."
        ),
        "docs_principales_ids": [
            "spd_portal",
            "spd_descargables",
            "antecedentes",
        ],
        "docs_secundarios_ids": ["claveunica", "estudios", "ley_bcn"],
        "ajustes_docs": {},
        "checklist": [
            (
                "Estado y vigencia consultados directamente en la Plataforma"
                " SPD."
            ),
            (
                "Formularios o documentos descargables oficiales revisados en"
                " SPD."
            ),
            (
                "Certificado de antecedentes para fines especiales vigente y"
                " descargado."
            ),
            (
                "Respaldos de trayectoria, acreditaciones anteriores y"
                " documentación ordenados."
            ),
            (
                "Revisión de reglas de fiscalización y deberes en la Ley N°"
                " 21.659."
            ),
        ],
        "faq_indices": [3, 9, 5, 6, 4, 2, 1, 8, 7, 0],
    },
    "Curso Vigilante Privado": {
        "etiqueta": "Entorno: Curso Vigilante Privado",
        "titulo_seccion_docs": (
            "Documentos y Portales Requeridos — Vigilante Privado"
        ),
        "subtitulo_seccion_docs": (
            "Reúne identidad digital, antecedentes fines especiales, licencia"
            " media y consulta SPD/BCN."
        ),
        "grupo_principal_titulo": (
            "1. Requisitos Documentales Clave para Vigilante Privado"
        ),
        "grupo_secundario_titulo": (
            "2. Plataforma SPD, Formularios y Texto de Ley"
        ),
        "campo_extra_label": "Instalación o entidad de interés",
        "campo_extra_placeholder": "Ej: Recinto estratégico / Entidad obligada",
        "resumen_extra_label": "Instalación",
        "enfoque": (
            "Enfocado en resguardo de recintos de mayor exigencia,"
            " procedimientos y cumplimiento normativo."
        ),
        "prioridades": (
            "ClaveÚnica, Antecedentes Fines Especiales, Licencia Media y"
            " revisión legal."
        ),
        "docs_principales_ids": ["claveunica", "antecedentes", "estudios"],
        "docs_secundarios_ids": ["spd_portal", "ley_bcn", "spd_descargables"],
        "ajustes_docs": {},
        "checklist": [
            (
                "Licencia o certificado de enseñanza media descargado desde"
                " MINEDUC."
            ),
            (
                "Certificado de antecedentes para fines especiales reciente"
                " obtenido."
            ),
            (
                "Revisión de inhabilidades, requisitos y reglas de medios en la"
                " Ley N° 21.659."
            ),
            (
                "Verificación de directrices y trámites aplicables en la"
                " Plataforma SPD."
            ),
            (
                "Confirmación de antecedentes solicitados por la entidad o"
                " empleador."
            ),
        ],
        "faq_indices": [1, 5, 7, 3, 9, 6, 2, 8, 4, 0],
    },
    "Otro curso / Acreditación": {
        "etiqueta": "Entorno: Otro curso o acreditación",
        "titulo_seccion_docs": (
            "Documentos y Portales Requeridos — Trámite Personalizado"
        ),
        "subtitulo_seccion_docs": (
            "Revisa portales de identidad, certificados y seguridad privada"
            " según tu trámite."
        ),
        "grupo_principal_titulo": "1. Portales y Certificados de Uso Frecuente",
        "grupo_secundario_titulo": (
            "2. Plataforma SPD, Descargables y Normativa"
        ),
        "campo_extra_label": "Nombre del curso o trámite específico",
        "campo_extra_placeholder": "Ej: Actualización o especialidad",
        "resumen_extra_label": "Curso / Trámite",
        "enfoque": (
            "Revisión flexible de requisitos documentales y consultas sobre la"
            " Ley N° 21.659."
        ),
        "prioridades": (
            "ClaveÚnica, Antecedentes Fines Especiales, Plataforma SPD y"
            " descargables."
        ),
        "docs_principales_ids": ["claveunica", "antecedentes", "estudios"],
        "docs_secundarios_ids": ["spd_portal", "spd_descargables", "ley_bcn"],
        "ajustes_docs": {},
        "checklist": [
            "Identificación del curso o trámite específico a realizar.",
            "Revisión de certificados y claves requeridas en portales del Estado.",
            "Consulta de formatos o avisos en la Plataforma SPD.",
            "Verificación de fechas y plazos de vencimiento de referencia.",
        ],
        "faq_indices": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    },
}

FAQ_PREGUNTAS = [
    "1. ¿Qué regula la Ley N° 21.659 en materia de seguridad privada?",
    (
        "2. ¿Qué requisitos generales exige la Ley N° 21.659 al personal de"
        " seguridad privada?"
    ),
    "3. ¿Qué funciones o categorías de personal contempla la Ley N° 21.659?",
    "4. ¿Qué deberes y obligaciones generales establece la Ley N° 21.659?",
    (
        "5. ¿Qué rol cumple el Ministerio de Seguridad Pública y la"
        " Subsecretaría de Prevención del Delito según la ley?"
    ),
    (
        "6. ¿Qué inhabilidades o prohibiciones se contemplan para desempeñarse"
        " en seguridad privada?"
    ),
    (
        "7. ¿Qué señala la Ley N° 21.659 sobre acreditación, certificación o"
        " capacitación?"
    ),
    (
        "8. ¿Qué reglas o limitaciones existen respecto del uso de medios,"
        " elementos o armamento?"
    ),
    (
        "9. ¿Qué deber de reserva o confidencialidad menciona la Ley N° 21.659?"
    ),
    "10. ¿Qué infracciones, sanciones o fiscalización contempla la Ley N° 21.659?",
]


def estado_inicial_expediente():
  return {
      "nombre": "",
      "rut": "",
      "domicilio": "",
      "comuna": "",
      "curso": "Curso Guardia de Seguridad",
      "campo_extra": "",
      "fecha_venc": str(datetime.date.today() + datetime.timedelta(days=180)),
      "estados": {d["id"]: "Por obtener" for d in PUENTE_DOCUMENTOS},
      "checks_curso": {},
      "notas_curso": "",
      "faq_respuesta": "",
      "faq_pregunta_activa": "",
  }


def limpiar_todo_y_reiniciar():
  st.session_state.exp = estado_inicial_expediente()
  for k in [
      "inp_nombre",
      "inp_rut",
      "inp_dom",
      "inp_comuna",
      "inp_campo_extra",
      "inp_faq_libre",
      "inp_filtro_faq",
      "txt_notas_curso",
  ]:
    st.session_state.pop(k, None)


if "exp" not in st.session_state:
  st.session_state.exp = estado_inicial_expediente()

exp = st.session_state.exp
for clave, valor in estado_inicial_expediente().items():
  exp.setdefault(clave, valor)


def consultar_bot_ley_21659(pregunta):
  if client is None:
    return "No encontré `GEMINI_API_KEY` configurada en el entorno."
  if not texto_normativa:
    return (
        "No encontré texto legible en `ley_21659.pdf` dentro de tu carpeta de"
        " archivos."
    )

  instrucciones = (
      "Eres un asistente de consulta normativa de seguridad privada en Chile"
      " enfocado estrictamente en los documentos cargados (Ley N° 21.659)."
      " Responde ÚNICAMENTE con información respaldada en el texto cargado,"
      " citando siempre fuente y página (ej: [ley_21659.pdf | Página X])"
      " y artículo si aparece. Si no consta en el texto, indícalo expresamente"
      " sin inventar datos. Usa viñetas claras y lenguaje directo."
  )
  prompt = (
      f"FRAGMENTOS OFICIALES CARGADOS:\n{texto_normativa[:480000]}\n\nPREGUNTA:\n{pregunta}"
  )
  resp = generar_con_respaldo(
      contents=prompt,
      config=types.GenerateContentConfig(
          system_instruction=instrucciones, temperature=0.1
      ),
  )
  return resp.text


def renderizar_lista_documentos(
    doc_ids, cfg_actual, exp_actual, filtro_estado="Todos"
):
  docs_por_id = {d["id"]: d for d in PUENTE_DOCUMENTOS}
  ajustes = cfg_actual.get("ajustes_docs", {})
  mostrados = 0

  for doc_id in doc_ids:
    base_item = docs_por_id.get(doc_id)
    if not base_item:
      continue
    estado_actual = exp_actual["estados"].get(base_item["id"], "Por obtener")
    if filtro_estado != "Todos" and estado_actual != filtro_estado:
      continue

    mostrados += 1
    override = ajustes.get(doc_id, {})
    para_que_texto = override.get("para_que", base_item["para_que"])
    como_obtener_texto = override.get("como_recuperar", base_item["como_recuperar"])
    clase_card, clase_badge, texto_badge = estilo_por_estado(estado_actual)

    st.markdown(f'<div class="admin-card {clase_card}">', unsafe_allow_html=True)
    c_info, c_est, c_btn = st.columns([2.3, 1.15, 1.35], gap="small")
    with c_info:
      st.markdown(
          f'<span class="badge-estado {clase_badge}">{texto_badge}</span>'
          f'<div class="doc-title">{base_item["documento"]}</div>'
          f'<div class="doc-meta"><b>Uso:</b> {para_que_texto}</div>',
          unsafe_allow_html=True,
      )
      with st.expander("Ver cómo obtenerlo"):
        st.markdown(
            f'<div class="doc-meta">{como_obtener_texto}</div>',
            unsafe_allow_html=True,
        )
    with c_est:
      nuevo_estado = st.selectbox(
          "Estado",
          ["Por obtener", "En trámite", "Listo"],
          index=["Por obtener", "En trámite", "Listo"].index(estado_actual),
          key=f"estado_{base_item['id']}",
          label_visibility="collapsed",
      )
      if nuevo_estado != estado_actual:
        exp_actual["estados"][base_item["id"]] = nuevo_estado
        st.toast(
            f"Estado actualizado: {base_item['documento']} → {nuevo_estado}",
            icon="✅",
        )
        st.rerun()
    with c_btn:
      st.link_button(base_item["boton"], base_item["url"], use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

  if mostrados == 0:
    st.caption(
        f"No hay documentos en este grupo con estado '{filtro_estado}'."
    )


# --- SIDEBAR ---
with st.sidebar:
  st.markdown("### 🛡️ Tu asistente personal de tramites y normativa")
  st.caption("Panel de respaldo, privacidad y estado normativo.")

  if client is None:
    st.warning("Configura `GEMINI_API_KEY` para activar el bot normativo.")
  if ruta_fondo_activa:
    st.success(f"Fondo activo: `{ruta_fondo_activa}`")
  else:
    st.info("Sin fondo detectado (se usa fondo base).")
  if ruta_logo_carabineros:
    st.caption(f"Logo Carabineros: `{ruta_logo_carabineros}`")
  if ruta_logo_spd:
    st.caption(f"Logo Subsecretaría Prevención del Delito: `{ruta_logo_spd}`")
  if ruta_logo_anza:
    st.caption(f"Logo ANZA Seguridad: `{ruta_logo_anza}`")
  if ruta_logo_dev:
    st.caption(f"Imagen de cinta inferior: `{ruta_logo_dev}`")
  if archivos_cargados:
    st.success(f"Fuentes verificadas: {', '.join(archivos_cargados)}")
  else:
    st.warning("No se detectó texto en `ley_21659.pdf`.")

  st.divider()
  st.markdown("**Respaldo Personal (.json)**")
  st.download_button(
      "💾 Descargar expediente",
      data=json.dumps(exp, ensure_ascii=False, indent=2),
      file_name="expediente_ley_21659.json",
      mime="application/json",
      use_container_width=True,
  )
  upload_exp = st.file_uploader("📂 Subir respaldo (.json)", type=["json"])
  if upload_exp is not None:
    try:
      loaded = json.load(upload_exp)
      if isinstance(loaded, dict):
        st.session_state.exp.update(loaded)
        st.toast("Expediente restaurado correctamente", icon="📂")
        st.success("Expediente restaurado.")
    except Exception:
      st.error("Archivo JSON inválido.")

  if st.button("🔄 Reiniciar sesión y borrar datos", use_container_width=True):
    limpiar_todo_y_reiniciar()
    st.toast("Sesión reiniciada y datos limpiados", icon="🔄")
    st.rerun()

# --- ENCABEZADO ---
st.markdown(
    """
    <div class="admin-header">
        <div class="admin-tag">Ley N° 21.659 • Gestión Administrativa, Normativa y Privacidad</div>
        <h1 class="admin-title">Tu asistente personal de tramites y normativa</h1>
        <p class="admin-sub">
            Columna izquierda para datos personales enmascarados y selección de curso, columna central para portales,
            checklist de requisitos y responsabilidad, y columna derecha con el bot FAQ trazable.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --- CINTA SUPERIOR MÓVIL CONTINUA ---
logos_superior = [
    (logo_spd_activo, "Subsecretaría de Prevención del Delito"),
    (logo_carabineros_activo, "Carabineros de Chile"),
    (logo_anza_activo, "ANZA Seguridad"),
]
contenido_superior = "".join(
    f'<span class="cinta-superior-item">'
    f'<img class="cinta-superior-logo-img" src="{url_logo}" alt="{alt_logo}">'
    f"</span>"
    for _ in range(4)
    for url_logo, alt_logo in logos_superior
)
st.markdown(
    f'<div class="cinta-superior-movil-wrap"><div class="cinta-institucional-pista">{contenido_superior}</div></div>',
    unsafe_allow_html=True,
)

curso_actual = exp.get("curso", "Curso Guardia de Seguridad")
cfg_curso = CURSOS_CONFIG.get(
    curso_actual, CURSOS_CONFIG["Curso Guardia de Seguridad"]
)
faltantes_perfil = campos_faltantes_perfil(exp)
dias_ref = (
    datetime.date.fromisoformat(exp["fecha_venc"]) - datetime.date.today()
).days

# --- TRES COLUMNAS ---
col_izq, col_centro, col_der = st.columns([1.05, 1.85, 1.15], gap="small")

with col_izq:
  st.markdown('<div class="admin-card">', unsafe_allow_html=True)
  st.markdown(
      '<div class="section-heading">🔒 Datos Personales y Curso</div>',
      unsafe_allow_html=True,
  )
  revelar_datos = st.checkbox(
      "Mostrar datos en claro temporalmente", value=False, key="chk_revelar_datos"
  )

  lista_cursos = list(CURSOS_CONFIG.keys())
  curso_sel = st.selectbox(
      "Curso que deseas realizar",
      lista_cursos,
      index=lista_cursos.index(curso_actual) if curso_actual in lista_cursos else 0,
      key="inp_curso",
  )
  cfg_dinamica = CURSOS_CONFIG.get(
      curso_sel, CURSOS_CONFIG["Curso Guardia de Seguridad"]
  )
  tipo_input = "default" if revelar_datos else "password"

  nombre = st.text_input(
      "Nombre completo",
      value=exp.get("nombre", ""),
      type=tipo_input,
      key="inp_nombre",
  )
  rut = st.text_input(
      "RUT",
      value=exp.get("rut", ""),
      placeholder="Ej: 16.789.123-4",
      type=tipo_input,
      key="inp_rut",
  )
  domicilio = st.text_input(
      "Domicilio",
      value=exp.get("domicilio", ""),
      placeholder="Calle y número",
      type=tipo_input,
      key="inp_dom",
  )
  comuna = st.text_input(
      "Comuna",
      value=exp.get("comuna", ""),
      placeholder="Ej: Santiago",
      type=tipo_input,
      key="inp_comuna",
  )
  campo_extra = st.text_input(
      cfg_dinamica["campo_extra_label"],
      value=exp.get("campo_extra", ""),
      placeholder=cfg_dinamica["campo_extra_placeholder"],
      key="inp_campo_extra",
  )
  fecha_venc = st.date_input(
      "Fecha de vencimiento de referencia",
      value=datetime.date.fromisoformat(exp["fecha_venc"]),
      key="inp_fecha",
  )

  if st.button(
      "💾 Guardar datos cifrados/ocultos",
      type="primary",
      use_container_width=True,
  ):
    exp.update({
        "curso": curso_sel,
        "nombre": nombre,
        "rut": rut,
        "domicilio": domicilio,
        "comuna": comuna,
        "campo_extra": campo_extra,
        "fecha_venc": str(fecha_venc),
    })
    st.toast("Datos guardados y ocultos en pantalla", icon="🔒")
    st.rerun()

  listos = sum(1 for v in exp["estados"].values() if v == "Listo")
  total_docs = len(PUENTE_DOCUMENTOS)
  porcentaje_docs = int((listos / total_docs) * 100) if total_docs else 0

  st.divider()
  st.markdown("**Resumen rápido (protegido)**")
  st.markdown(f"- **Curso:** {exp['curso']}")
  st.markdown(
      f"- **Nombre:** {mostrar_dato_sensible(exp['nombre'], revelar_datos)}"
  )
  st.markdown(f"- **RUT:** {mostrar_dato_sensible(exp['rut'], revelar_datos)}")
  st.markdown(
      f"- **Domicilio:** {mostrar_dato_sensible(exp['domicilio'], revelar_datos)}"
  )
  st.markdown(
      f"- **Comuna:** {mostrar_dato_sensible(exp['comuna'], revelar_datos)}"
  )
  st.markdown(
      f"- **{cfg_curso['resumen_extra_label']}:**"
      f" {exp['campo_extra'] or 'Sin registrar'}"
  )
  st.markdown(f"- **Días a fecha ref.:** {dias_ref} d")

  if not faltantes_perfil:
    st.caption("✅ Perfil completo.")
  else:
    st.caption(
        f"⚠️ Faltan {len(faltantes_perfil)} campo(s):"
        f" {', '.join(faltantes_perfil)}."
    )

  st.markdown("**Avance documental**")
  st.progress(
      porcentaje_docs / 100.0,
      text=f"{listos} de {total_docs} listos ({porcentaje_docs}%)",
  )
  st.markdown("</div>", unsafe_allow_html=True)

with col_centro:
  st.markdown('<div class="admin-card">', unsafe_allow_html=True)
  st.markdown(
      '<div class="section-heading">📋 Centro de Información y Trámites</div>',
      unsafe_allow_html=True,
  )
  st.markdown(
      f"""
        <div class="course-banner">
            <div class="doc-title">{cfg_curso["etiqueta"]}</div>
            <div class="doc-meta">
                <b>Enfoque:</b> {cfg_curso["enfoque"]}<br>
                <b>Prioridades del curso:</b> {cfg_curso["prioridades"]}
            </div>
        </div>
        """,
      unsafe_allow_html=True,
  )

  sub_docs, sub_checklist, sub_responsabilidad = st.tabs([
      "🌐 Documentos y Portales",
      "✅ Checklist de Requisitos",
      "⚖️ Responsabilidad y Datos",
  ])

  with sub_docs:
    st.markdown(
        f'<div class="doc-title">{cfg_curso["titulo_seccion_docs"]}</div>',
        unsafe_allow_html=True,
    )
    st.caption(cfg_curso["subtitulo_seccion_docs"])
    filtro_estado_docs = st.selectbox(
        "Filtrar documentos por estado:",
        ["Todos", "Por obtener", "En trámite", "Listo"],
        key="sel_filtro_estado_docs",
    )
    st.markdown(
        f'<div class="sub-group-title">{cfg_curso["grupo_principal_titulo"]}</div>',
        unsafe_allow_html=True,
    )
    renderizar_lista_documentos(
        cfg_curso["docs_principales_ids"], cfg_curso, exp, filtro_estado_docs
    )
    st.markdown(
        f'<div class="sub-group-title">{cfg_curso["grupo_secundario_titulo"]}</div>',
        unsafe_allow_html=True,
    )
    renderizar_lista_documentos(
        cfg_curso["docs_secundarios_ids"], cfg_curso, exp, filtro_estado_docs
    )

  with sub_checklist:
    st.markdown(
        f'<div class="doc-title">Checklist de Requisitos — {curso_actual}</div>',
        unsafe_allow_html=True,
    )
    st.caption(
        f"Fecha de referencia: {exp['fecha_venc']} ({dias_ref} días"
        " restantes)."
    )
    checks_curso = exp["checks_curso"].setdefault(curso_actual, {})
    items_checklist = cfg_curso.get("checklist", [])
    completados_check = 0

    for idx_chk, texto_chk in enumerate(items_checklist):
      clave_item = f"item_{idx_chk}"
      valor_actual = bool(checks_curso.get(clave_item, False))
      nuevo_valor = st.checkbox(
          texto_chk, value=valor_actual, key=f"chk_{curso_actual}_{idx_chk}"
      )
      if nuevo_valor != valor_actual:
        checks_curso[clave_item] = nuevo_valor
        st.toast("Checklist actualizado", icon="✅")
      if nuevo_valor:
        completados_check += 1

    if items_checklist:
      st.progress(
          completados_check / len(items_checklist),
          text=(
              f"Requisitos marcados: {completados_check} de"
              f" {len(items_checklist)}"
          ),
      )

    notas_actuales = st.text_area(
        "Notas o recordatorios de vencimiento / trámite:",
        value=exp.get("notas_curso", ""),
        height=110,
        placeholder=(
            "Ej: Revisar vigencia de certificados, horarios o consultas"
            " pendientes."
        ),
        key="txt_notas_curso",
    )
    if notas_actuales != exp.get("notas_curso", ""):
      exp["notas_curso"] = notas_actuales

  with sub_responsabilidad:
    st.markdown(
        """
        <div class="privacy-box">
            <div class="doc-title">Responsabilidad de Tratamiento y Protección de Datos Personales</div>
            <p class="doc-meta">
                Esta aplicación opera bajo los principios de <b>finalidad</b>, <b>licitud</b>, <b>proporcionalidad</b>,
                <b>calidad/exactitud</b>, <b>confidencialidad</b> y <b>seguridad</b> previstos en la normativa chilena
                sobre protección de datos personales (Ley N° 19.628 y Ley N° 21.719).
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        "- **Finalidad exclusiva:** Tus datos se emplean solo para organizar tu"
        " seguimiento personal.\n"
        "- **Protección visual:** Los campos personales se ocultan por defecto"
        " en pantalla.\n"
        "- **Derechos del titular:** Puedes corregir o borrar tus datos en"
        " cualquier momento o reiniciar sesión.\n"
        "- **Veracidad normativa:** Las respuestas citan fuente y página de los"
        " archivos cargados.\n"
        "- **Resguardo local:** El archivo `.json` descargado queda bajo tu"
        " propio control."
    )

  st.markdown("</div>", unsafe_allow_html=True)

with col_der:
  st.markdown('<div class="admin-card">', unsafe_allow_html=True)
  st.markdown(
      '<div class="section-heading">👮 Bot FAQ — Ley N° 21.659</div>',
      unsafe_allow_html=True,
  )
  img_guardia = obtener_imagen_guardia()
  if img_guardia:
    st.image(
        img_guardia,
        caption="Asistente normativo de seguridad privada",
        use_container_width=True,
    )
  else:
    st.info("No se detectó imagen de guardia.")

  if exp.get("faq_respuesta"):
    st.divider()
    st.markdown(f"**Pregunta:** {exp.get('faq_pregunta_activa', '')}")
    with st.container(height=260, border=True):
      st.markdown(exp["faq_respuesta"])
    if st.button(
        "🧹 Limpiar respuesta", key="btn_limpiar_faq", use_container_width=True
    ):
      exp["faq_respuesta"] = ""
      exp["faq_pregunta_activa"] = ""
      st.rerun()

  mostrar_faq_lista = st.checkbox(
      "Mostrar listado de 10 preguntas frecuentes",
      value=not bool(exp.get("faq_respuesta")),
      key="chk_mostrar_faq_lista",
  )

  if mostrar_faq_lista:
    filtro_faq = st.text_input(
        "Filtrar preguntas frecuentes:",
        placeholder="Ej: requisitos, sanciones, capacitación...",
        key="inp_filtro_faq",
    )
    preguntas_ordenadas = [
        FAQ_PREGUNTAS[i]
        for i in cfg_curso["faq_indices"]
        if 0 <= i < len(FAQ_PREGUNTAS)
    ]
    if filtro_faq.strip():
      termino = filtro_faq.strip().lower()
      preguntas_mostradas = [
          p for p in preguntas_ordenadas if termino in p.lower()
      ]
    else:
      preguntas_mostradas = preguntas_ordenadas

    st.caption(
        f"Mostrando {len(preguntas_mostradas)} de"
        f" {len(preguntas_ordenadas)} preguntas:"
    )
    for idx, pregunta_faq in enumerate(preguntas_mostradas):
      if st.button(
          pregunta_faq,
          key=f"faq_10_{curso_actual}_{idx}",
          use_container_width=True,
      ):
        with st.spinner("Consultando fuentes y citando página..."):
          exp["faq_pregunta_activa"] = pregunta_faq
          exp["faq_respuesta"] = consultar_bot_ley_21659(pregunta_faq)
          st.rerun()

  pregunta_libre = st.text_input(
      "Consulta personalizada:",
      placeholder="Escribe tu pregunta sobre la ley...",
      key="inp_faq_libre",
  )
  if (
      st.button("Consultar bot", type="primary", use_container_width=True)
      and pregunta_libre.strip()
  ):
    with st.spinner("Consultando fuentes y citando página..."):
      exp["faq_pregunta_activa"] = pregunta_libre.strip()
      exp["faq_respuesta"] = consultar_bot_ley_21659(pregunta_libre.strip())
      st.rerun()

  st.markdown("</div>", unsafe_allow_html=True)

# --- CINTA MÓVIL INFERIOR: SOLO IMAGEN Y DERECHOS RESERVADOS ---
derechos_footer = [
    "Todos los derechos reservados",
    "© 2026 • Todos los derechos reservados",
]
contenido_footer = "".join(
    f'<span class="cinta-footer-item">'
    f'<img class="cinta-footer-logo" src="{logo_footer_activo}" alt="Logo">'
    f'<span class="cinta-footer-badge">{texto_der}</span>'
    f"</span>"
    for _ in range(3)
    for texto_der in derechos_footer
)
st.markdown(
    f'<div class="cinta-footer-wrap"><div class="cinta-institucional-pista">{contenido_footer}</div></div>',
    unsafe_allow_html=True,
)