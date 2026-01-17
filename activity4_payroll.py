class Employee:
    def __init__(self,name,salary):
        self.name=name 
        self.salary=salary
    def calculate_pay(self):
        return self.salary
class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus=bonus
    def calculate_pay(self):
        return self.salary + self.bonus
employee=Employee("juma",1500000)
manager=Manager("hamza",1500000,500000)

print("employee salarary is", employee.calculate_pay())
print("manager salary is" , manager.calculate_pay())