import streamlit as st
from datetime import datetime, timedelta

st.set_page_config(page_title="Agenda de Reuniones", layout="centered")

st.title("📅 Agenda tu Reunión")

st.markdown("Programa una cita rápida con solo llenar los siguientes campos.")

with st.form("form_cita"):
    nombre = st.text_input("👤 Tu nombre")
    correo = st.text_input("✉️ Correo electrónico")
    fecha = st.date_input("📆 Fecha de la reunión", min_value=datetime.today())
    hora = st.time_input("⏰ Hora de la reunión", value=datetime.now().time())

    motivo = st.text_area("📝 Motivo de la reunión")

    enviado = st.form_submit_button("Agendar")

    if enviado:
        st.success(f"✅ Reunión agendada para {nombre} el {fecha.strftime('%d/%m/%Y')} a las {hora.strftime('%H:%M')}")
        st.info(f"Se enviará una notificación a {correo} (simulado).")
