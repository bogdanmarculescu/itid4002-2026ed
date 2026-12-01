from data.employee_data_reader import read_employee_data, read_quarter_data

class EmployeeService:

    def __init__(self):
        self.employee_data = read_employee_data()
        print(f"Loaded {len(self.employee_data)} employees")
        self.quarter_data=read_quarter_data()
        print(f"Loaded {len(self.quarter_data)} quarters")

    def get_employee_data(self):
        return self.employee_data

    def update_employee_data(self):
        self.employee_data=read_employee_data()


    def update_quarter_data(self, file = "division_performance.csv"):
        self.quarter_data = read_quarter_data()

    def get_quarter_data(self):
        return self.quarter_data
