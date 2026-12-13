"""Carga y aplica los estilos de la app (tokens y componentes en styles.css)."""

from pathlib import Path
from typing import Optional

import streamlit as st

_RUTA_CSS = Path(__file__).with_name("styles.css")
_FUENTES = (
    "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800"
    "&family=Plus+Jakarta+Sans:wght@700;800&display=swap');"
)
_FONDO_BASE = "linear-gradient(160deg,#F1F6FB 0%,#E8F1F9 100%)"


@st.cache_data(show_spinner=False)
def _leer_css() -> str:
  return _RUTA_CSS.read_text(encoding="utf-8")


def inyectar_estilos(
    fondo_uri: Optional[str] = None, lectura_amplia: bool = False
) -> None:
  """Inyecta el CSS. Llamar una vez, justo después de st.set_page_config()."""
  escala = 1.18 if lectura_amplia else 1.0
  if fondo_uri:
    fondo = (
        "linear-gradient(180deg,rgba(241,246,251,.93),rgba(232,241,249,.95)),"
        f'url("{fondo_uri}")'
    )
  else:
    fondo = _FONDO_BASE
  variables = f":root{{--escala:{escala};--fondo:{fondo};}}"
  # @import debe ir primero en la hoja de estilos.
  st.markdown(
      f"<style>{_FUENTES}\n{variables}\n{_leer_css()}</style>",
      unsafe_allow_html=True,
  )