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

@app.get("/properties/{property_id}/units")
def get_units_by_property(property_id: int):
    filtered_units = []

    for unit in units:
        if unit['property_id'] == property_id:
            filtered_units.append(unit)

    return filtered_units