class employee:
    def __init__(self, name, deptartment, salary, ):
        self.name = name
        self.deptartment = deptartment
        self.salary = salary 
    def display_info(self):        return (f"Employee Name: {self.name}, Department: {self.deptartment}, Salary: {self.salary}")
employee1 = employee("Alice", "HR", 50000)
employee2 = employee("Bob", "IT", 60000)
print(employee1.display_info())
print(employee2.display_info())