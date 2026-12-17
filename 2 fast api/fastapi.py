
from fastapi import FastAPI
import json

app = FastAPI()

# Helper function to load patient data
def load_data():
    with open("patients.json", "r") as f:
        data = json.load(f)

    return data


# Home endpoint
@app.get("/")
def home():
    return {"message": "Patient Management System API"}


# About endpoint
@app.get("/about")
def about():
    return {
        "message": "API to manage patient records"
    }


# View all patients
@app.get("/view")
def view():
    data = load_data()
    return data
