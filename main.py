import requests

from fastapi import FastAPI
from data.employee_data_reader import read_employee_data
from services.nordlight_service import NordlightService
from routers import nordlight_router


app = FastAPI()
nordlight_service = NordlightService()
app.state.nordlight_service = nordlight_service

app.include_router(
    nordlight_router.router
)
