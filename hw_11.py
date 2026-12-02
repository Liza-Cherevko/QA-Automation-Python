#task1

class Employee:
    def __init__(self, name, salary, **kwargs):
        self.name = name
        self.salary = salary
        super().__init__(**kwargs)

class Manager(Employee):
    def __init__(self,department, **kwargs):
        self.department = department
        super().__init__(**kwargs)


class Developer(Employee):
    def __init__(self,programming_language, **kwargs):
        self.programming_language = programming_language
        super().__init__(**kwargs)


class TeamLead(Manager, Developer):
    def __init__(self, team_size, **kwargs):
        self.team_size = team_size
        super().__init__(**kwargs)

team_lead=TeamLead(team_size=5, name="John Doe", salary=50000, department="Engineering", programming_language="Python")
assert hasattr(team_lead, 'department')
assert hasattr(team_lead, 'programming_language')
assert hasattr(team_lead, 'name')
assert hasattr(team_lead, 'salary')
assert hasattr(team_lead, 'team_size')

#task2
from abc import ABC, abstractmethod
import math


class Shape(ABC):

    @abstractmethod
    def figure_area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass



class Square(Shape):
    def __init__(self, __side):
        self.__side = __side

    def figure_area(self):
        return self.__side ** 2

    def perimeter(self):
        return 4 * self.__side



class Rectangle(Shape):
    def __init__(self, __side1, __side2):
        self.__side1 = __side1
        self.__side2 = __side2

    def figure_area(self):
        return self.__side1 * self.__side2

    def perimeter(self):
        return 2 * (self.__side1 + self.__side2)


class Circle(Shape):
    def __init__(self, __radius):
        self.__radius = __radius

    def figure_area(self):
        return  round(math.pi * self.__radius ** 2)

    def perimeter(self):
        return round(2 * math.pi * self.__radius)


figures = [Square(4), Rectangle(3, 5), Circle(2)]
for figure in figures:
    print(f"Area:{figure.figure_area()} Perimeter:{figure.perimeter()}")