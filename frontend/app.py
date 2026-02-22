# frontend/app.py
import streamlit as st
import requests
import os

backend_url = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Simulador de Stress - Observabilidade")

if st.button("Executar Carga de CPU"):
    st.info("Disparando stress no backend...")
    response = requests.get(f"{backend_url}/stress?n=10000000")
    st.success(f"Concluído! Duração: {response.json()['duration']:.2f}s")

if st.button("Verificar Saúde"):
    response = requests.get(f"{backend_url}/")
    st.json(response.json())