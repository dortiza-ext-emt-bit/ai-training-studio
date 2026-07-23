# app.py
# Proyecto 1: AI Training Studio (Generador de Capacitaciones con IA)
# Desarrollado con Streamlit, Python y la API de Google Gemini.
# Este archivo único contiene toda la lógica de interfaz web y procesamiento con IA.

import os
import streamlit as st
import google.generativeai as genai

# Configuración de la página de Streamlit
st.set_page_config(
    page_title="AI Training Studio",
    page_icon="🎓",
    layout="wide"
)

# Estilos CSS personalizados para darle un aspecto corporativo y estético
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        font-weight: 700;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #4B5563;
        margin-bottom: 30px;
    }
    .card {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Título y descripción de la aplicación
st.markdown('<p class="main-header">🎓 AI Training Studio</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Transforma manuales y políticas corporativas en material de capacitación completo mediante Inteligencia Artificial.</p>', unsafe_allow_html=True)

# Barra lateral para configuración de credenciales y parámetros
with st.sidebar:
    st.header("⚙️ Configuración")
    api_key_input = st.text_input("Ingresa tu Gemini API Key", type="password", help="Puedes obtener una clave gratuita en Google AI Studio.")
    
    st.markdown("---")
    st.markdown("### 📋 Opciones de Generación")
    gen_presentation = st.checkbox("Estructura de Presentación", value=True)
    gen_quiz = st.checkbox("Examen de Evaluación", value=True)
    gen_h5p = st.checkbox("Preguntas Interactivas H5P", value=True)
    gen_script = st.checkbox("Guion para Video / Speech", value=True)

# Área principal de la aplicación
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown("### 1. Sube tu documento de referencia")
    uploaded_file = st.file_uploader("Sube el archivo de política, manual o guía (TXT o PDF)", type=["txt", "pdf"])
    
    # Área de texto alternativa si el usuario prefiere pegar el contenido directamente
    manual_text_input = st.text_area("O pega el texto del procedimiento aquí:", height=200, placeholder="Ejemplo: Política de atención al cliente y escalamiento de casos de Addi...")

with col2:
    st.markdown("### 2. Contexto del Entrenamiento")
    target_audience = st.selectbox("Público objetivo", ["Agentes de Soporte N1", "Líderes de Equipo", "Especialistas N2", "Onboarding General"])
    training_objective = st.text_input("Objetivo del entrenamiento", placeholder="Ejemplo: Reducir el tiempo de primera respuesta y estandarizar el proceso de escalamiento.")
    
    generate_btn = st.button("🚀 Generar Material de Capacitación", type="primary", use_container_width=True)

# Lógica de procesamiento al hacer clic en el botón
if generate_btn:
    # Validar API Key
    if not api_key_input:
        st.error("⚠️ Por favor ingresa tu Gemini API Key en la barra lateral para continuar.")
    else:
        # Obtener el contenido del texto a procesar
        text_content = ""
        if uploaded_file is not None:
            try:
                # Lectura básica para archivos de texto plano o simulación de extracción
                text_content = uploaded_file.read().decode("utf-8", errors="ignore")
            except Exception as e:
                text_content = f"Error leyendo el archivo: {str(e)}"
        elif manual_text_input:
            text_content = manual_text_input

        if not text_content.strip():
            st.warning("⚠️ Debes subir un archivo o ingresar texto para que la IA pueda generar el material.")
        else:
            # Configurar el cliente de Gemini
            genai.configure(api_key=api_key_input)
            
            # Usar el modelo eficiente Gemini 2.5 Flash o el estándar disponible
            model_name = 'gemini-2.5-flash'
            
            with st.spinner("🤖 Analizando contenido y generando activos pedagógicos con IA..."):
                try:
                    model = genai.GenerativeModel(model_name)
                    
                    # Prompt maestro estructurado para requerir una respuesta organizada por secciones
                    prompt = f"""
                    Actúa como un Diseñador Instruccional Senior y Experto en Automatización de Procesos de Negocio.
                    A partir de la siguiente información de referencia y contexto, genera material de capacitación profesional.
                    
                    Contexto del público: {target_audience}
                    Objetivo del entrenamiento: {training_objective}
                    
                    Información base:
                    {text_content[:8000]}  # Limitamos caracteres para asegurar estabilidad en la respuesta
                    
                    Por favor, estructura tu respuesta detalladamente usando Markdown con las siguientes secciones claramente diferenciadas:
                    
                    1. [ESTRUCTURA DE PRESENTACIÓN] (3 a 5 diapositivas con título, puntos clave e ideas visuales para cada una).
                    2. [EXAMEN DE EVALUACIÓN] (5 preguntas de opción múltiple con sus respectivas respuestas correctas y justificación).
                    3. [PREGUNTAS H5P] (2 escenarios interactivos de tipo ramificado o arrastrar/soltar para práctica).
                    4. [GUION PARA VIDEO] (Un speech fluido y corporativo de 1 minuto para introducir este protocolo a los equipos).
                    """
                    
                    response = model.generate_content(prompt)
                    
                    st.success("¡Material generado exitosamente!")
                    st.markdown("---")
                    st.markdown("### 📦 Resultados Generados")
                    
                    # Mostrar la respuesta estructurada de la IA
                    st.markdown(response.text)
                    
                    # Botón de exportación del contenido generado
                    st.download_button(
                        label="📥 Descargar Paquete de Capacitación (Markdown)",
                        data=response.text,
                        file_name="paquete_capacitacion_ia.md",
                        mime="text/markdown",
                        use_container_width=True
                    )

                except Exception as e:
                    st.error(f"Ocurrió un error al comunicarse con la API de Gemini: {str(e)}")

# Pie de página informativo para el portafolio en GitHub
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #9CA3AF; font-size: 0.9rem;'>AI Training Studio | Diseñado para automatización de procesos de formación corporativa</p>", 
    unsafe_allow_html=True
)
```eof
