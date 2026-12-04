import pandas as pd
import pytest

from services.nordlight_service import NordlightService

# I want to have my tests automated

# functions/methods I want to test:
# employee_changes
# employee_change_magnitude



def test_employee_changes():
    service = NordlightService()

    before = pd.DataFrame({
        "employee_id": ["EMP1", "EMP2", "EMP3"],
        "A_score": [3.0, 2.5, 4.0]
    })

    after = pd.DataFrame({
        "employee_id": ["EMP1", "EMP2", "EMP3"],
        "A_score": [4.0, 2.0, 4.0]
    })

    result = service.employee_changes(before, after, "A_score")

    assert result["boosted"] == 1
    assert result["dragged"] == 1
    assert result["unchanged"] == 1

def test_comparing_quarters():
    service = NordlightService()

    before = pd.DataFrame({
        "employee_id": ["EMP1", "EMP2", "EMP3"],
        "A_score": [3.0, 2.5, 4.0],
        "B_score": [2.0, 5.0, 3.0],
        "C_score": [4.0, 2.0, 4.0]
    })
    before["measured"]=2024

    after = pd.DataFrame({
        "employee_id": ["EMP1", "EMP2", "EMP3"],
        "A_score": [4.0, 2.0, 4.0],
        "B_score": [2.0, 5.0, 3.0],
        "C_score": [4.0, 2.0, 4.0]
    })
    after["measured"]=2025

    result = service.comparing_quarters(before, after)

    assert result["A_score"]["median"][2024] == float(3.0)
    assert result["A_score"]["median"][2025] == float(4.0)



def test_comparing_quarters_full():
    service = NordlightService()

    before = pd.read_csv("data/org_health_survey.csv")
    before["measured"]=2024

    after = pd.read_csv("data/smelter_sparks_participants.csv")
    after["measured"]=2025

    result = service.comparing_quarters(before, after)


    assert result.keys().__len__() == 145
