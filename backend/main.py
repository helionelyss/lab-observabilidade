# backend/main.py
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
import time
import math

app = FastAPI()

# Instrumentação automática de métricas (latência, requests, etc)
Instrumentator().instrument(app).expose(app)

@app.get("/")
def read_root():
    return {"status": "online", "message": "Backend Operacional"}

@app.get("/stress")
def simulate_stress(n: int = 5000000):
    start_time = time.time()
    # Simulação de carga de CPU (Cálculo de raízes quadradas)
    [math.sqrt(i) for i in range(n)]
    end_time = time.time()
    return {"load_simulated": n, "duration": end_time - start_time}