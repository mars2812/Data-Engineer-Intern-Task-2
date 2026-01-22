'''
 Create an Employee class with class variable company = "GrowByData"
Implement a classmethod to change company name with validation:
   
Must be 3-50 characters
Must contain only letters, numbers, and spaces
Add instance attributes: name, email, employee_id, salary, department
Implement a classmethod to generate unique employee IDs (format: EMP-YYYY-XXXX)
Add a class variable to track all employees and department counts'''
import re
from datetime import datetime

class Employee:
    company = "GrowByData"
    employees = []
    dept_counts = {}
    id_counter = 0
    
    def __init__(self, name, email, salary, department):
        self.name = name
        self.email = email
        self.salary = salary
        self.department = department
        self.employee_id = self.generate_id()
        
        # Track employee
        Employee.employees.append(self)
        
        # Track department
        Employee.dept_counts[department] = Employee.dept_counts.get(department, 0) + 1
    
    @classmethod
    def change_company_name(cls, new_name):
        if not (3 <= len(new_name) <= 50):
            raise ValueError("Name must be 3-50 characters")
        if not re.match("^[A-Za-z0-9 ]+$", new_name):
            raise ValueError("Only letters, numbers, and spaces allowed")
        cls.company = new_name
        return f"Company name changed to {new_name}"
    
    @classmethod
    def generate_id(cls):
        year = datetime.now().year
        cls.id_counter += 1
        return f"EMP-{year}-{cls.id_counter:04d}"
    
    def display_info(self):
        return f"ID: {self.employee_id}, Name: {self.name}, Dept: {self.department}"
    
    @classmethod
    def get_department_stats(cls):
        return cls.dept_counts