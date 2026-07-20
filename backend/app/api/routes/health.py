from fastapi import APIRouter

apiRouter = APIRouter(prefix="/health",tags=["health"])


@apiRouter.get("/")
def health():
    return {"status" : "healthy"}