import pdfplumber
import streamlit as st

from core.analyzer import extraer_geometria
from core.translator import generar_bloque_reportlab

st.set_page_config(page_title="Generador de Plantillas ReportLab", layout="wide")
st.title("🤖 Automatizador de Código ReportLab")

uploaded_file = st.file_uploader("Sube tu plantilla PDF (Ej: STA.RH.R.01)", type="pdf")

if uploaded_file:
    with pdfplumber.open(uploaded_file) as pdf:
        # Selector de página (tu documento tiene 3 páginas)
        num_pag = st.sidebar.number_input(
            "Página a procesar", min_value=1, max_value=len(pdf.pages), value=1
        )
        pagina = pdf.pages[num_pag - 1]

        # Procesamiento con nuestros módulos
        with st.spinner("Analizando geometría del documento..."):
            datos = extraer_geometria(pagina)
            codigo_final = generar_bloque_reportlab(datos, pagina.width, pagina.height)

        col1, col2 = st.columns([1, 2])

        with col1:
            st.info(
                f"Elementos detectados:\n- {len(datos['text'])} Palabras\n- {len(datos['rects'])} Cuadros\n- {len(datos['lines'])} Líneas"
            )
            if st.button("Copiar código"):
                st.toast("¡Código listo para usar!")

        with col2:
            st.subheader("Código Python Generado")
            st.code(codigo_final, language="python")
