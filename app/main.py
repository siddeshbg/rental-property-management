from fastapi import FastAPI

app = FastAPI()

properties = [
    {
        "id": 1,
        "name": "Bellandur Commercial",
        "city": "Bengaluru"
    },
    {
        "id": 2,
        "name": "Kalkere",
        "city": "Bengaluru"
    }
]

units = [
    {
        "id": 1,
        "property_id": 1,
        "name": "Basement - 1",
        "floor": "Basement",
        "status": "Occupied"
    },
    {
        "id": 2,
        "property_id": 1,
        "name": "Ground Floor - 1",
        "floor": "Ground Floor",
        "status": "Vacant"
        
    }
]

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