from fastapi import FastAPI
from app.data import properties, units

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Rental Property Management API"
    }

@app.get("/properties")
def get_properties():
    return properties

@app.get("/units")
def get_units():
    return units