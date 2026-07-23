from fastapi import FastAPI
from app.api.routes.health import apiRouter as routes
from app.core.config import settings
from app.api.routes.case import router as case_router
app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
)

app.include_router(case_router)
app.include_router(routes)
@app.get("/")
def root():
    return {"message": "datathon api"}