from fastapi import FastAPI # Importing FastAPI class
from .routers import router as orders_router # Importing orders router

app = FastAPI(title="Online Order Management API")
app.include_router(orders_router, prefix="/orders", tags=["orders"])


@app.get("/")
def root():
    return {"message": "Online Order Management API"}
