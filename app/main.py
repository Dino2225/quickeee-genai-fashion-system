from fastapi import FastAPI

from app.api.style_api import router

app = FastAPI(
    title="Quickeee Luxury Stylist Concierge",
    version="1.0.0"
)

app.include_router(
    router,
    prefix="/api/v1"
)