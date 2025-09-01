#main.py
# C:\Users\USER keypair

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import server

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(server.router)

@app.get("/")
def hello_world():
    return {"message": "hello world!"}