import requests
from fastapi import APIRouter, HTTPException, Request
from services import nordlight_service

router = APIRouter(
    prefix="/nordlight",
    tags=["nordlight"],
)

#nordlight_service = nordlight_service.NordlightService()

@router.get("/employees")
async def get_employees(request: Request):
    #I want to get the data for all employees
    # an external service
    ns = request.app.state.nordlight_service
    return ns.get_employees()

@router.get("/quarter")
async def get_quarter(request: Request):
    # service that handles this gets called
    ns = request.app.state.nordlight_service
    return ns.get_quarters()


@router.get("/comparison")
async def get_comparison(request: Request):
    ns = request.app.state.nordlight_service
    return ns.effect_comparison()

@router.get("/comparisonAll")
async def get_comparison_overall(request: Request):
    ns = request.app.state.nordlight_service
    return ns.employee_comparison()

@router.get("/compareParticipants")
async def get_comparison_overall(request: Request):
    ns = request.app.state.nordlight_service
    result = ns.effect_comparison()
    return result