# Autor: Nicolas_Armijo (Nicolás Armijo Freres)
# Archivo de entrega: Armijo_Nicolas_6.py
# Ejecutar con: streamlit run Armijo_Nicolas_6.py

import streamlit as st
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

# ==============================================================================
# CRITERIO 1: Título en la página (0,5 pts - Opción Vibe Coding)
# ==============================================================================
st.set_page_config(page_title="EcoTrek Solutions - Reseñas GreenTote | Nicolas_Armijo", layout="wide")
st.title("EcoTrek Solutions: Análisis de Sentimiento de Reseñas (GreenTote)")
st.caption("Autor: Nicolas_Armijo (Nicolás Armijo Freres) — Analista de Datos Comerciales")

# ==============================================================================
# CRITERIO 2: Descripción de la página (0,5 pts - Opción Vibe Coding)
# ==============================================================================
st.write(
    """
    Bienvenido al panel de análisis de **EcoTrek Solutions** (EE. UU.), empresa 
    especializada en accesorios de viaje ecológicos. Este informe web analiza las 
    reseñas del producto **GreenTote** clasificándolas en **positivas** (4–5 estrellas), 
    **neutrales** (3 estrellas) y **negativas** (1–2 estrellas), e incluye nubes de 
    palabras clave por cada categoría para apoyar las estrategias de marketing y producción.
    """
)

# ------------------------------------------------------------------------------
# Carga de datos: Resenas_GreenTote.csv
# ------------------------------------------------------------------------------
ARCHIVO_CSV = "Resenas_GreenTote.csv"

@st.cache_data
def cargar_datos(ruta):
    df = pd.read_csv(ruta, encoding="utf-8")
    df["estrellas"] = pd.to_numeric(df["estrellas"], errors="coerce")
    return df

try:
    df = cargar_datos(ARCHIVO_CSV)
except FileNotFoundError:
    st.error(f"No se encontró '{ARCHIVO_CSV}'. Colócalo en la misma carpeta que este archivo .py.")
    st.stop()

def clasificar_sentimiento(estrellas):
    if estrellas >= 4:
        return "Positivas"
    elif estrellas == 3:
        return "Neutrales"
    else:
        return "Negativas"

df["Sentimiento"] = df["estrellas"].apply(clasificar_sentimiento)

with st.expander("Ver vista previa de los datos cargados"):
    st.dataframe(df.head(10))

# ==============================================================================
# CRITERIO 3 (Parte A): Visualización de la cantidad de reseñas por categoría
# (4 pts totales entre gráfico de conteo y las tres nubes de palabras)
# ==============================================================================
st.subheader("1. Cantidad de reseñas por categoría de sentimiento")

conteo = (
    df["Sentimiento"]
    .value_counts()
    .reindex(["Positivas", "Neutrales", "Negativas"], fill_value=0)
    .reset_index()
)
conteo.columns = ["Categoría", "Cantidad de Reseñas"]

fig_barras = px.bar(
    conteo,
    x="Categoría",
    y="Cantidad de Reseñas",
    color="Categoría",
    text="Cantidad de Reseñas",
    color_discrete_map={
        "Positivas": "#2E8B57",
        "Neutrales": "#F0AD4E",
        "Negativas": "#D9534F"
    },
    title="Distribución de Reseñas de GreenTote por Sentimiento"
)
fig_barras.update_traces(textposition="outside")
fig_barras.update_layout(showlegend=False, yaxis_range=[0, conteo["Cantidad de Reseñas"].max() + 4])

st.plotly_chart(fig_barras, use_container_width=True)

# ==============================================================================
# CRITERIO 3 (Parte B): Tres nubes de palabras (una por cada categoría)
# ==============================================================================
st.subheader("2. Nubes de palabras por categoría de sentimiento")

col1, col2, col3 = st.columns(3)
config_nubes = [
    ("Positivas", "BuGn", col1),
    ("Neutrales", "YlOrBr", col2),
    ("Negativas", "OrRd", col3),
]

for categoria, paleta, columna in config_nubes:
    with columna:
        st.markdown(f"#### {categoria}")
        textos = df.loc[df["Sentimiento"] == categoria, "reseña"].dropna().astype(str)
        texto_unido = " ".join(textos).strip()

        if texto_unido:
            wc = WordCloud(
                width=600,
                height=400,
                background_color="white",
                colormap=paleta,
                stopwords=STOPWORDS | {"bag", "tote", "one", "GreenTote", "it", "s"},
                max_words=80,
                min_font_size=10,
                relative_scaling=0.5
            ).generate(texto_unido)

            fig_wc, ax = plt.subplots(figsize=(6, 4))
            ax.imshow(wc, interpolation="bilinear")
            ax.axis("off")
            st.pyplot(fig_wc)
            plt.close(fig_wc)
        else:
            st.info(f"No hay reseñas suficientes en '{categoria}'.")

import streamlit as st
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

# ==============================================================================
# CRITERIO 1: Título en la página (0,5 pts - Opción Vibe Coding)
# ==============================================================================
st.set_page_config(page_title="EcoTrek Solutions - Reseñas GreenTote", layout="wide")
st.title("EcoTrek Solutions: Análisis de Sentimiento de Reseñas (GreenTote)")

# ==============================================================================
# CRITERIO 2: Descripción de la página (0,5 pts - Opción Vibe Coding)
# ==============================================================================
st.write(
    """
    Bienvenido al panel de análisis de **EcoTrek Solutions** (EE. UU.), empresa 
    especializada en accesorios de viaje ecológicos. Este informe web analiza las 
    reseñas del producto **GreenTote** clasificándolas en **positivas** (4–5 estrellas), 
    **neutrales** (3 estrellas) y **negativas** (1–2 estrellas), e incluye nubes de 
    palabras clave por cada categoría para apoyar las estrategias de marketing y producción.
    """
)

# ------------------------------------------------------------------------------
# Carga de datos: Resenas_GreenTote.csv
# ------------------------------------------------------------------------------
ARCHIVO_CSV = "Resenas_GreenTote.csv"

@st.cache_data
def cargar_datos(ruta):
    df = pd.read_csv(ruta, encoding="utf-8")
    df["estrellas"] = pd.to_numeric(df["estrellas"], errors="coerce")
    return df

try:
    df = cargar_datos(ARCHIVO_CSV)
except FileNotFoundError:
    st.error(f"No se encontró '{ARCHIVO_CSV}'. Colócalo en la misma carpeta que app.py.")
    st.stop()

def clasificar_sentimiento(estrellas):
    if estrellas >= 4:
        return "Positivas"
    elif estrellas == 3:
        return "Neutrales"
    else:
        return "Negativas"

df["Sentimiento"] = df["estrellas"].apply(clasificar_sentimiento)

with st.expander("Ver vista previa de los datos cargados"):
    st.dataframe(df.head(10))

# ==============================================================================
# CRITERIO 3 (Parte A): Visualización de la cantidad de reseñas por categoría
# (4 pts totales entre gráfico de conteo y las tres nubes de palabras)
# ==============================================================================
st.subheader("1. Cantidad de reseñas por categoría de sentimiento")

conteo = (
    df["Sentimiento"]
    .value_counts()
    .reindex(["Positivas", "Neutrales", "Negativas"], fill_value=0)
    .reset_index()
)
conteo.columns = ["Categoría", "Cantidad de Reseñas"]

fig_barras = px.bar(
    conteo,
    x="Categoría",
    y="Cantidad de Reseñas",
    color="Categoría",
    text="Cantidad de Reseñas",
    color_discrete_map={
        "Positivas": "#2E8B57",
        "Neutrales": "#F0AD4E",
        "Negativas": "#D9534F"
    },
    title="Distribución de Reseñas de GreenTote por Sentimiento"
)
fig_barras.update_traces(textposition="outside")
fig_barras.update_layout(showlegend=False, yaxis_range=[0, conteo["Cantidad de Reseñas"].max() + 4])

st.plotly_chart(fig_barras, use_container_width=True)

# ==============================================================================
# CRITERIO 3 (Parte B): Tres nubes de palabras (una por cada categoría)
# ==============================================================================
st.subheader("2. Nubes de palabras por categoría de sentimiento")

col1, col2, col3 = st.columns(3)
config_nubes = [
    ("Positivas", "BuGn", col1),
    ("Neutrales", "YlOrBr", col2),
    ("Negativas", "OrRd", col3),
]

for categoria, paleta, columna in config_nubes:
    with columna:
        st.markdown(f"#### {categoria}")
        textos = df.loc[df["Sentimiento"] == categoria, "reseña"].dropna().astype(str)
        texto_unido = " ".join(textos).strip()

        if texto_unido:
            wc = WordCloud(
                width=600,
                height=400,
                background_color="white",
                colormap=paleta,
                stopwords=STOPWORDS | {"bag", "tote", "one", "GreenTote", "it", "s"},
                max_words=80,
                min_font_size=10,
                relative_scaling=0.5
            ).generate(texto_unido)

            fig_wc, ax = plt.subplots(figsize=(6, 4))
            ax.imshow(wc, interpolation="bilinear")
            ax.axis("off")
            st.pyplot(fig_wc)
            plt.close(fig_wc)
        else:
            st.info(f"No hay reseñas suficientes en '{categoria}'.")

