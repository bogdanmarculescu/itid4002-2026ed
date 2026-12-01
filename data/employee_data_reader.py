import csv
from pathlib import Path
from unittest import case

from model.employee import Employee
from model.quarter import Quarter


def read_quarter_data() -> list[Quarter]:
    data_dir = Path(__file__).parent

    filename = 'division_performance.csv'
    file_path = data_dir / filename
    result = []
    with open(file_path) as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            quart = Quarter(
                division=handle_division(row['division']),
                quarter=row['quarter'],
                oee_pct=float(row['oee_pct']),
                scrap_rate_pct=float(row['scrap_rate_pct']),
                absenteeism_rate_pct=float(row['absenteeism_rate_pct']),
                employee_turnover_ann_pct=float(row['employee_turnover_ann_pct']),
            )
            result.append(quart)
    return result


def handle_division(division: str) -> int:
    if division == 'Division 1':
        return 1
    elif division == 'Division 2':
        return 2
    elif division == 'Division 3':
        return 3
    else:
        return 0

def read_employee_data() -> list[Employee]:
    # some code to read from the file

    data_dir = Path(__file__).parent

    filename = 'org_health_survey.csv'
    file_path = data_dir / filename
    result = []

    with open(file_path) as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            emp = Employee(
                employee_id=row['employee_id'],
                division=row['division'],
                tenure_years=float(row['tenure_years']),
                role_level=row['role_level'],
                role_type=row['role_type'],
                shift=row['shift'],
                union_member=bool(row['union_member']),
            )
            result.append(emp)
            #employees.append(Employee(row))

    # some definition of what I expect in return
    # -> list employees

    return result
