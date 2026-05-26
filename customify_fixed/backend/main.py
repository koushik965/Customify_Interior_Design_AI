"""
Customify — AI Interior Designer
Backend API  (FastAPI + SQLite)
Run:  uvicorn main:app --reload --port 8000
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import uvicorn, os

load_dotenv()

from routers import auth, design, blueprint, products
from models.database import init_db   # Fix: explicitly call init_db at startup

app = FastAPI(
    title       = "Customify API",
    description = "AI Interior Designer — Backend",
    version     = "1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins     = [
        "http://localhost:3000", "http://localhost:5173",
        "http://127.0.0.1:3000", "http://127.0.0.1:5173",
        # Fix: also allow the Docker service hostname
        "http://frontend:3000",
    ],
    allow_credentials = True,
    allow_methods     = ["*"],
    allow_headers     = ["*"],
)

# Fix: ensure DB is created before any request is handled
init_db()

# Serve uploaded & generated images as static files
os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
app.mount("/outputs", StaticFiles(directory="outputs"), name="outputs")

app.include_router(auth.router,      prefix="/api/auth",      tags=["Auth"])
app.include_router(design.router,    prefix="/api/design",    tags=["Design"])
app.include_router(blueprint.router, prefix="/api/blueprint", tags=["Blueprint"])
app.include_router(products.router,  prefix="/api/products",  tags=["Products"])

@app.get("/")
def root():
    return {"status": "Customify API running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
