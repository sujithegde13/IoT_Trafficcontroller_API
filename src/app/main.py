from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import random

app = FastAPI()

# Enable CORS (optional, but useful if you build a dashboard later)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/weather")
def get_weather():
    return {
        "sensor_id": "weather-1",
        "temperature": random.randint(20, 40),
        "humidity": random.randint(30, 90),
        "ts": datetime.utcnow().isoformat()
    }

@app.get("/flights")
def get_flights():
    return {
        "flight_id": "AI202",
        "status": random.choice(["on_time", "delayed", "boarding"]),
        "eta_minutes": random.randint(0, 120),
        "ts": datetime.utcnow().isoformat()
    }
