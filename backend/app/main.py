from fastapi import FastAPI
from app.api.auth import router as auth_router

app = FastAPI(
    title="Wing It API",
    description="Send anonymous wings worldwide",
    version="0.1.0"
)

app.include_router(auth_router)


@app.get("/")
async def root():
    return {"message": "Wing It API is flying"}

@app.get("/health")
async def health():
    return {"status": "ok"}
