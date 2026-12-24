# list
# employees = ["Anna", "John", "Kate", "Peter"]
# print(employees[1])

# dict
# employee = {"name": "Anna", "salary": 1500, "age": 25}
# print(employee["name"])
# for key in employee:
# print(key)
# print(employee["name"])


# list of dicts
# employees = [
#    {"name": "Anna", "salary": 1500},
#   {"name": "John", "salary": 2500},
#  {"name": "Kate", "salary": 3000},
# ]
# for employee in employees:
#   print(employee["name"])

# Class


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employees = [Employee("Anna", 1500), Employee("John", 2500), Employee("Kate", 3000)]

for employee in employees:
    print(employee.name)
    collect_salary = sum(employee.salary for employee in employees)
    highest_salary = max(employees, key=lambda employee: employee.salary)
print(collect_salary)
print(highest_salary)
