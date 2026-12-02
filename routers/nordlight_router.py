from fastapi import APIRouter
from services import nordlight_service

router = APIRouter(
    prefix="/nordlight",
    tags=["nordlight"],
)

nordlight_service = nordlight_service.NordlightService()

@router.get("/employees")
async def get_employees():
    #I want to get the data for all employees
    # an external service
    return nordlight_service.get_employees()


