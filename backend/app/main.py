from fastapi import FastAPI
from app.collectors.health import HealthCollector
from fastapi.middleware.cors import CORSMiddleware
from app.api.websocket import router as ws_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ws_router)

@app.get("/api/health")
def health():
    return HealthCollector().collect()