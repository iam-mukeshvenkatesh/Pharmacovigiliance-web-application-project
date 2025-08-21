from fastapi import FastAPI
from application.routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI-Powered Pharmacovigilance API",
    description="Automated AER extraction and narrative generation",
    version="1.0"
)

origins = [

    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(

    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)