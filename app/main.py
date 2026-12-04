from fastapi import FastAPI
from app.api.routes import requests
app = FastAPI()


app.include_router(requests.router)