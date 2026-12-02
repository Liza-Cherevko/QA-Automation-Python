class Student:
    def __init__(self, first_name, last_name,grades):
        self.first_name=first_name
        self.last_name=last_name
        self.grades=grades

    def __setattr__(self, name, value):
        if name == 'grades':
            for i in value: 
              if i<1 or i >12: 
               raise ValueError('Grade must be between 1 and 12')
        object.__setattr__(self, name, value)

    def add_grade(self,grade):
       return self.grades.append(grade)
    def get_average(self):
       return sum(self.grades)/len(self.grades)
    def get_fullname(self): 
       return self.first_name+' '+ self.last_name
      
       


          

        

student= Student('Liza', 'Cherevko', [1,2,3,4,5])   
student.add_grade(12)
print(student.grades)            
print(student.get_average())
print(student.get_fullname())



class Animal:
   def __init__(self,name,age):
      self.name=name
      self.age=age

   def make_sound(self):
    return 'Some sound'
   
class Dog(Animal):
   def make_sound(self):
      return('Woof!')

class Cat(Animal):
   def make_sound(self):
      return('Meeow!')
class Cow(Animal):
   def make_sound(self):
      return('Mooo!')



dog = Dog("Rex", 5)
cat = Cat("Murka", 3)
print(dog.name)
print(dog.make_sound()) 
print(cat.make_sound())
        

class Employee:
   def __init__(self,name, salary):
      self.name=name
      self.salary=salary

   def get_salary(self):
      return self.salary
   

class Developer(Employee):
   def get_salary(self):
      return super().get_salary()*1.2

class Manager(Employee):
   def get_salary(self):
      return super().get_salary()*1.3



developer = Developer("Liza", 2000)
manager = Manager("Alex", 2000)
print(developer.get_salary())  
print(manager.get_salary()) 

class Shape:
   def calculate_area(self):
      pass

class Circle(Shape):

   def __init__(self, radius):
      self.radius=radius

   def calculate_area(self):
      return 3.14 * self.radius ** 2

class Rectangle(Shape):
   def __init__(self, width, height):
      self.width=width
      self.height=height
    
   def calculate_area(self):
      return self.width * self.height

class Square(Shape):
   def __init__(self, side):
      self.side=side
    
   def calculate_area(self):
      return self.side**2

shapes = [
    Circle(5),
    Rectangle(4, 6),
    Square(5)
]
for shape in shapes:
   print(shape.calculate_area())
      