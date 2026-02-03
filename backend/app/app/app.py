from fastapi import FastAPI, HTTPException
from .db import Base,engine
from app.routers import product , category


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task")

app.include_router(product.router)
app.include_router(category.router)