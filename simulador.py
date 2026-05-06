import streamlit as st
import random

# 1. Configuración de la página
st.set_page_config(page_title="Simulador de Agencias", layout="centered")

# 2. Inicializar la "Memoria" (Base de datos temporal de la sesión)
if 'monedas' not in st.session_state:
    st.session_state.monedas = 100  # Saldo inicial
if 'insignias' not in st.session_state:
    st.session_state.insignias = []
if 'imprevisto_actual' not in st.session_state:
    st.session_state.imprevisto_actual = None

# 3. Panel Lateral (Perfil de la Agencia)
st.sidebar.header("🏢 Tu Agencia: Los Titanes")
st.sidebar.metric(label="Socio-Coins disponibles", value=st.session_state.monedas)
st.sidebar.subheader("🏅 Tus Insignias")
if not st.session_state.insignias:
    st.sidebar.write("Aún no has ganado insignias.")
else:
    for insignia in st.session_state.insignias:
        st.sidebar.success(f"✅ {insignia}")

# 4. Título Principal
st.title("🏆 Simulador: Concurso Público")

# SECCIÓN A: Licitación
st.header("1. Entrega del Proyecto")
st.write("Sube el dossier de prevención de riesgos para el Ayuntamiento.")
archivo = st.file_uploader("Sube tu archivo PDF aquí")
if archivo:
    st.success("¡Dossier entregado! Has recibido 20 Socio-Coins de bonificación.")
    # Nota: En una app completa, aquí sumaríamos las monedas.

st.divider()

# SECCIÓN B: Cartas de Imprevisto
st.header("2. Gestión de Crisis")
st.write("Pulsa el botón para revelar un evento aleatorio que afectará a vuestro evento.")

cartas = [
    {"titulo": "🌧️ Lluvia Torrencial", "efecto": "Se inundan las pistas exteriores. Gastas 20 monedas en lonas.", "valor": -20},
    {"titulo": "♿ Subvención Inclusiva", "efecto": "El Ayuntamiento premia vuestra rampa de acceso. Ganas 30 monedas.", "valor": 30},
    {"titulo": "🔥 Proveedor Cancelado", "efecto": "El DJ contratado no aparece. Gastas 10 monedas en uno de urgencia.", "valor": -10}
]

if st.button("🚨 Sacar Carta de Imprevisto"):
    carta = random.choice(cartas)
    st.session_state.imprevisto_actual = carta
    st.session_state.monedas += carta["valor"]
    st.rerun() # Actualiza la página para reflejar el nuevo saldo

if st.session_state.imprevisto_actual:
    st.warning(f"**{st.session_state.imprevisto_actual['titulo']}**: {st.session_state.imprevisto_actual['efecto']}")

st.divider()

# SECCIÓN C: Economía y Tienda
st.header("3. Inversión de Socio-Coins")
col1, col2 = st.columns(2)

with col1:
    st.info("⏱️ **Asesoría Premium**\n\nCoste: 40 Coins\n\n15 min extra con el profesor.")
    if st.button("Comprar Asesoría"):
        if st.session_state.monedas >= 40:
            st.session_state.monedas -= 40
            st.success("¡Comprada! Avisa al profesor para agendar.")
            st.rerun()
        else:
            st.error("No tienes suficientes monedas.")

with col2:
    st.info("🌟 **Insignia 'Cero Riesgos'**\n\nCoste: 100 Coins\n\nDesbloquea una pista para el examen.")
    if st.button("Desbloquear Insignia"):
        if st.session_state.monedas >= 100:
            if "Cero Riesgos" not in st.session_state.insignias:
                st.session_state.monedas -= 100
                st.session_state.insignias.append("Cero Riesgos")
                st.success("¡Insignia obtenida!")
                st.rerun()
            else:
                st.warning("Ya tienes esta insignia.")
        else:
            st.error("No tienes suficientes monedas.")
