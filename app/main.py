from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Rental Property Management API",
        "version": "0.1"
        }