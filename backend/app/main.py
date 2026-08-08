from fastapi import FastAPI
from app.api.routes.health import apiRouter as routes
from app.core.config import settings
from app.api.routes.case import router as case_router
app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
)
from app.api.routes.analytics import router as analytics_router

app.include_router(case_router)
app.include_router(routes)
app.include_router(analytics_router)
@app.get("/")
def root():
    return {"message": "datathon api"}