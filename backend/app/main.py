from fastapi import FastAPI
from app.api.routes.health import apiRouter as routes
from app.core.config import settings
app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
)

app.include_router(routes)
@app.get("/")
def root():
    return {"message": "datathon api"}