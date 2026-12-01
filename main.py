import requests

from fastapi import FastAPI
from data.employee_data_reader import read_employee_data

app = FastAPI()


EMPLOYEES = read_employee_data()

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


@app.get("/employees")
async def get_employees():
    return {"employees": EMPLOYEES}

@app.get("/employees/happy/{level}")
async def get_employee(level: int):
    result = []
    for employee in EMPLOYEES:
        if level > employee["happy"]:
            result.append(employee)
    return result


@app.get("/externalDataDemo")
async def get_external_data():
    API_URL="https://api.elhub.no/energy-data/v0/consumption-groups"
    response = requests.get(url=API_URL)
    return response.json()

@app.get("/externalMunicipalitiesDemo")
async def get_municipalities_data():
    API_URL = "https://api.elhub.no/energy-data/v0/municipalities"
    start_date = "2025-01-01T00:00:00+01:00"
    end_date = "2025-01-02T00:00:00+01:00"

    parameters = {
        "dataset": "CONSUMPTION_PER_GROUP_MUNICIPALITY_HOUR",
        "startDate": start_date,
        "endDate": end_date,
        "consumptionGroup": "industry"
    }
    response = requests.get(
        API_URL,
        params=parameters,
        timeout=30
    )

    # Check for HTTP errors
    response.raise_for_status()

    # Convert JSON response to Python dictionary
    data = response.json()
    return data
