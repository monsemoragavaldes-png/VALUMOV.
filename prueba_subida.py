"""Diagnóstico aislado de subida de archivos para VALUMOV.
No almacena, procesa ni muestra los videos subidos.
Usar únicamente videos de prueba sin datos personales.
"""
import streamlit as st

st.set_page_config(page_title="VALUMOV | Prueba de subida", page_icon="🎥")
st.title("VALUMOV — Diagnóstico de carga")
st.info("Esta página comprueba si Streamlit recibe un video sin ejecutar MediaPipe ni OpenCV. Usa un video ficticio o de prueba.")
st.caption(f"Versión de Streamlit: {st.__version__}")

try:
    max_upload = st.get_option("server.maxUploadSize")
    max_message = st.get_option("server.maxMessageSize")
    st.write(f"Límite de archivo configurado: {max_upload} MB")
    st.write(f"Límite de mensaje configurado: {max_message} MB")
except Exception as exc:
    st.warning(f"No se pudo leer la configuración: {type(exc).__name__}")

video = st.file_uploader("Sube un MP4 de prueba (idealmente menor de 5 MB)", type=["mp4"], accept_multiple_files=False)
if video is not None:
    st.success(f"Archivo recibido correctamente: {video.name} ({video.size / (1024*1024):.2f} MB)")
    st.caption("No se almacena ni analiza el contenido del video en esta página.")
