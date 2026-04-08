class Employee:
    def __init__(self,name,salary):
        self._name=name
        self._salary=salary
emp=Employee("swetha",70000)
print(emp._salary)
print(emp._name)
class Manager(Employee):
    def show_salary(self):
        print(f"salary:{self._salary}")
mgr=Manager("swetha", 80000)
mgr.show_salary()
