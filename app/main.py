from fastapi import FastAPI
from app.api.routes import requests
#this file creates FastApi app instance
app = FastAPI()

#this line connects router which lets the Main app acces its endpoints 
app.include_router(requests.router)

