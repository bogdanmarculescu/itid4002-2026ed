import requests

from fastapi import FastAPI
from data.employee_data_reader import read_employee_data
from services.employee_service import EmployeeService
from routers import nordlights_routes

app = FastAPI()

employee_service = EmployeeService()
app.state.employee_service = employee_service

app.include_router(nordlights_routes.router)
