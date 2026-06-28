from fastapi import FastAPI
from app.routers.tours import router

app = FastAPI(
    title="Travel Agency API",
    version="1.0"
)

app.include_router(router)

@app.get("/")
async def root():
    return { "message": "Travel Agency API работает!"}