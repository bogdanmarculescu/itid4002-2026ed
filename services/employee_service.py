from data.employee_data_reader import read_employee_data

class EmployeeService:

    def __init__(self):
        self.employee_data = read_employee_data()
        print(f"Loaded {len(self.employee_data)} employees")

    def get_employee_data(self):
        return self.employee_data

    def update_employee_data(self):
        self.employee_data=read_employee_data()

