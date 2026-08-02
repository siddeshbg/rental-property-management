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

@app.get("/")
def home():
    return {
        "message": "Rental Property Management API"
    }

@app.get("/properties")
def get_properties():
    return properties