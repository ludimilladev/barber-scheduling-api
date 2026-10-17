from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.barber import router as barber_router
from app.routers.service import router as service_router
from app.routers.client import router as client_router

app = FastAPI(title="Barber scheduling API")

app.include_router(barber_router, prefix="/api/v1")
app.include_router(service_router, prefix="/api/v1")
app.include_router(client_router, prefix="/api/v1")

# falta completar
app.add_middleware(CORSMiddleware, allow_methods=["GET", "POST", "PUT", "DELETE"])


@app.get("/")
def home_api():

    return {"message": "Barber scheduling API"}
