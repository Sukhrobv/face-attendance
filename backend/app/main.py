from fastapi import FastAPI
from .api.health import router as health_router

app = FastAPI(title="Face Attendance API", version="0.1.0")

app.include_router(health_router)

@app.get("/", tags=["root"])
def root():
    return {"service": "face-attendance", "status": "ok"}
