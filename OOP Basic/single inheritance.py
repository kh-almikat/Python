# Base class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def display(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Derived class inheriting from Person
class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age) # Call the constructor of the Person class
        self.emp_id = emp_id
        self.salary = salary

    def display(self):
        super().display() # Call the display method of the Person class
        print(f"Employee ID: {self.emp_id}, Salary: ${self.salary}")

print('\n')
# Creating an object of Employee
employee = Employee("xyz", 21, 1001, 50000)

# Display employee details
employee.display()

print('\n')


"""
Name: xyz , Age: 21
Employee ID: 1001, Salary: $50000
"""