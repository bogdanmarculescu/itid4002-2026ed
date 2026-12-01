import requests
from dataclasses import asdict
from fastapi import APIRouter, HTTPException, Request

router = APIRouter(
    prefix="/nordlight",
    tags=["nordlight"],
)

@router.get("/employees")
async def get_employees(request: Request):
    #call remote function
    service = request.app.state.employee_service
    employees = service.get_employee_data()
    return [asdict(employee) for employee in employees]

@router.get("/quarters")
async def get_quarters(request: Request):
    service = request.app.state.employee_service
    quarters = service.get_quarter_data()
    return [asdict(quarter) for quarter in quarters]




# External demos:
@router.get("/externalDataDemo")
async def get_external_data():
    API_URL="https://api.elhub.no/energy-data/v0/consumption-groups"
    response = requests.get(url=API_URL)
    return response.json()

@router.get("/externalMunicipalitiesDemo")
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
