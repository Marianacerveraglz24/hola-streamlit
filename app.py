import pandas as pd
import streamlit as st

# --- Personaliza aquí ---
MI_NOMBRE = "Tu nombre"
LUGAR = "Paseo de Montejo, Mérida"
LATITUD = 20.9800
LONGITUD = -89.6190

st.set_page_config(page_title=f"Hola mundo de {MI_NOMBRE}", page_icon="👋")
st.title(f"Hola mundo de {MI_NOMBRE}")

# 1. Saludo
st.header("1. Saludo")
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Gracias por visitar mi app.")

# 2. Gráfica que cambia con el deslizador
st.header("2. Gráfica de barras")
cantidad = st.slider("Elige un número", min_value=1, max_value=10, value=5)
datos = pd.DataFrame(
    {"valor": [cantidad * i for i in range(1, 6)]},
    index=["A", "B", "C", "D", "E"],
)
st.bar_chart(datos)

# 3. Mapa con mi lugar favorito
st.header("3. Mi lugar favorito")
st.write(f"📍 {LUGAR}")
st.map(pd.DataFrame({"lat": [LATITUD], "lon": [LONGITUD]}), zoom=14)

# 4. Globos
st.header("4. Celebremos")
if st.button("Lanzar globos 🎈"):
    st.balloons()

# 5. Datos curiosos de Yucatán
st.header("5. Datos curiosos de Yucatán")
datos_curiosos = [
    "🦖 En la costa norte está el cráter de Chicxulub, dejado por el asteroide "
    "que hace unos 66 millones de años contribuyó a la extinción de los dinosaurios.",
    "💧 Casi no hay ríos en la superficie: el agua corre bajo tierra y sale "
    "a la luz en miles de cenotes.",
    "🏛️ Chichén Itzá fue elegida en 2007 como una de las Nuevas Siete "
    "Maravillas del Mundo.",
]
for dato in datos_curiosos:
    st.markdown(f"- {dato}")
