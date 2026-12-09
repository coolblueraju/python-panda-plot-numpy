"""Single inheritance reference.
Expected: Company Name: Tech Solutions
then: The employee : John Doe, Company Name: Tech Solutions 
"""

# ================================================================
# INLINE EXPLANATION — Single inheritance
# ================================================================
# employee is a child class of company.
# It inherits company attributes and methods while keeping its own data.

class company:
    title: str = "consultancy"

    def __init__(self, company_name: str):
        self.company_name = company_name

    def info(self):
        print(f"Company Name: {self.company_name}")
        return f"Company Name: {self.company_name}"


class employee(company):
    def __init__(self, employee_name: str, company_name: str):
        self.employee_name = employee_name
        self.company_name = company_name

    def employee_info(self):
        response = company.info(self)
        print(f"The employee : {self.employee_name}, {response} ")


obj = employee("John Doe", "Tech Solutions")
obj.employee_info()
