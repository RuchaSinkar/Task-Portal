import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.file_routes import router as file_router
from routes.code_routes import router as code_router
from routes.pdf_routes import router as pdf_router
from routes.email_routes import router as email_router


app = FastAPI(
    title="Python Task Portal",
    description="Centralized portal for executing Python tasks",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        os.getenv("FRONTEND_URL", "")
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Python Task Portal API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(file_router)
app.include_router(code_router)
app.include_router(pdf_router)
app.include_router(email_router)
