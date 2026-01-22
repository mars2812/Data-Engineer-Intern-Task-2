'''Task 3: Create an abstract base class Employee (use ABC) with:
Abstract method calculate_salary()
Abstract method get_role()
Concrete method display_info() that uses the abstract methods
Class variable company_name
Create inheritance hierarchy:
Employee
├── FullTimeEmployee (has annual_salary, benefits)
│   └── Manager (has team_size, bonus_percentage)
│       └── Director (has department, additional_stock_options)
└── ContractEmployee (has hourly_rate, hours_worked, contract_duration)

Each subclass must:
Implement all abstract methods differently
Override work() method with specific behavior
Call parent's init using super()
Add at least one unique method
Demonstrate:
Polymorphism: store different employee types in a list and call methods
Method resolution order (MRO) by printing it
Creating instances of all concrete classes (not abstract Employee)
Show how each calculates salary differently'''


from abc import ABC, abstractmethod

class Employee(ABC):
    company_name = "TechCorp"
    
    @abstractmethod
    def calculate_salary(self):
        pass
    
    @abstractmethod
    def get_role(self):
        pass
    
    def display_info(self):
        return f"{self.get_role()} at {self.company_name}"
    
    @abstractmethod
    def work(self):
        pass

class FullTimeEmployee(Employee):
    def __init__(self, name, annual_salary, benefits):
        super().__init__()
        self.name = name
        self.annual_salary = annual_salary
        self.benefits = benefits
    
    def calculate_salary(self):
        return self.annual_salary / 12
    
    def get_role(self):
        return "Full-Time Employee"
    
    def work(self):
        return "Working full-time"
    
    def get_benefits(self):
        return self.benefits

class Manager(FullTimeEmployee):
    def __init__(self, name, annual_salary, benefits, team_size, bonus_percentage):
        super().__init__(name, annual_salary, benefits)
        self.team_size = team_size
        self.bonus_percentage = bonus_percentage
    
    def calculate_salary(self):
        base = super().calculate_salary()
        return base + (base * self.bonus_percentage / 100)
    
    def get_role(self):
        return "Manager"
    
    def work(self):
        return "Managing team"
    
    def conduct_meeting(self):
        return "Conducting team meeting"

class Director(Manager):
    def __init__(self, name, annual_salary, benefits, team_size, 
                 bonus_percentage, department, stock_options):
        super().__init__(name, annual_salary, benefits, team_size, bonus_percentage)
        self.department = department
        self.stock_options = stock_options
    
    def calculate_salary(self):
        manager_salary = super().calculate_salary()
        return manager_salary + self.stock_options
    
    def get_role(self):
        return "Director"
    
    def work(self):
        return "Directing department"
    
    def make_strategic_decision(self):
        return "Making strategic decisions"

class ContractEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked, contract_duration):
        super().__init__()
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked
        self.contract_duration = contract_duration
    
    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked
    
    def get_role(self):
        return "Contract Employee"
    
    def work(self):
        return "Working on contract"
    
    def get_contract_info(self):
        return f"Contract for {self.contract_duration} months"

# Demonstration
employees = [
    FullTimeEmployee("Alice", 60000, "Health Insurance"),
    Manager("Bob", 80000, "Health + Dental", 5, 15),
    Director("Charlie", 120000, "Full Package", 20, 20, "Engineering", 20000),
    ContractEmployee("David", 50, 160, 6)
]

# Polymorphism
for emp in employees:
    print(f"{emp.name}: {emp.calculate_salary():.2f}")

# MRO
print(Director.__mro__)