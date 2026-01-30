from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import data

app = FastAPI(title="AgriDoctor API", version="0.1.0")

app.include_router(data.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to AgriDoctor API"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
