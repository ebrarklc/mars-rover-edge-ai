from fastapi import FastAPI
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# RAM'DE TUTULAN VERİLER
# =========================
last_sensor_data = None
last_ai_result = None

# =========================
# SENSOR DATA ENDPOINTS
# =========================
@app.post("/api/sensor-data")
def receive_sensor_data(data: dict):
    global last_sensor_data
    last_sensor_data = data

    print("📡 SENSOR VERİSİ GELDİ:", data)

    return {
        "status": "ok",
        "received_at": datetime.now().isoformat()
    }

@app.get("/api/sensor-data")
def get_last_sensor_data():
    return {
        "last_received": last_sensor_data,
        "server_time": datetime.now().isoformat()
    }

# =========================
# AI RESULT ENDPOINTS
# =========================
@app.post("/api/ai-result")
def receive_ai_result(data: dict):
    global last_ai_result
    last_ai_result = data

    print("🤖 AI SONUCU GELDİ:", data)

    return {
        "status": "ok",
        "received_at": datetime.now().isoformat()
    }

@app.get("/api/ai-result")
def get_last_ai_result():
    return {
        "last_received": last_ai_result,
        "server_time": datetime.now().isoformat()
    }
## python -m uvicorn api_server:app --host 0.0.0.0 --port 8080
