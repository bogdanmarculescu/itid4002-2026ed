import pandas as pd
from pandas import DataFrame
from scipy import stats
from data import employee_data_reader
from model.employee import Employee
from model.quarter import Quarter


class NordlightService:
    def __init__(self):
        self.employees = employee_data_reader.read_employee_data()
        self.quarters = employee_data_reader.read_quarter_data("division_performance.csv")

    def get_employees(self) -> list[Employee]:
        return self.employees

    def update_employees(self):
        self.employees = employee_data_reader.read_employee_data()

    def get_quarters(self) -> list[Quarter]:
        return self.quarters

    def update_quarters(self):
        self.quarters = employee_data_reader.read_quarter_data("division_performance.csv")

    def comparing_quarters(self, d1: DataFrame, d2: DataFrame):
