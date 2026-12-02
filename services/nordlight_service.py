from data import employee_data_reader
from model.employee import Employee


class NordlightService:
    def __init__(self):
        self.employees = employee_data_reader.read_employee_data()

    def get_employees(self) -> list[Employee]:
        return self.employees

    def update_employees(self):
        self.employees = employee_data_reader.read_employee_data()