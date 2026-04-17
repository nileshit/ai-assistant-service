from fastapi import FastAPI
from app.routers.ai_routes import router as ai_router
from fastapi.responses import JSONResponse
from fastapi import Request,HTTPException


app = FastAPI()

app.include_router(ai_router)

@app.get("/")
def home():
    return {"message": "AI service running"}

@app.get("/health")
def health():
    return {"status": "ok"}


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):

    if isinstance(exc, HTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "status": "error",
                "message": exc.detail
            }
        )

    return JSONResponse(
        status_code=500,
        content={
            "status": "error",
            "message": str(exc)
        }
    )