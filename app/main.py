from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import engine, Base
from app.api import auth, employees, attendance, biometric

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="EkipGO Biometric API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(employees.router)
app.include_router(attendance.router)
app.include_router(biometric.router)

@app.get("/")
def read_root():
    return {"status": "EkipGO Biometric API is running"}
