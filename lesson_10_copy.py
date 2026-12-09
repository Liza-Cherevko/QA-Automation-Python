
class Animal():
    
    def __init__(self, name, color, **kwargs):
        self.name = name
        self.color = color
        super().__init__(**kwargs)

    def call_myname(self):
        print('My name is', self.name)


class Cat(Animal):
    def __init__(self, has_tail, **kwargs):
        self.has_tail = has_tail
        super().__init__(**kwargs)

    def cat_sounds(self):
        print('Meow')


class Dog(Animal):
    def __init__(self, is_happy, **kwargs):
        self.is_happy = is_happy
        super().__init__(**kwargs)

    def dog_sounds(self):
        print('Woof')


class CatDog(Cat, Dog):
    def __init__(self, is_catdog, **kwargs):
        self.is_catdog = is_catdog
        super().__init__(**kwargs)



# Cat
#cat_1 = Cat(name="Whiskers", color="Gray", has_tail=True)

# Dog
#dog_1 = Dog(name="Buddy", color="Brown", is_happy=True)

# CatDog
cat_dog_1 = CatDog( name="Fluffy", color="White",is_catdog=True, has_tail=True, is_happy=True)


#cat_1.call_myname()
#dog_1.call_myname()
cat_dog_1.call_myname()
cat_dog_1.cat_sounds()
cat_dog_1.dog_sounds()

print(CatDog.mro())



class Car:
    def __init__(self, age, color, **kwargs):
        self.age = age
        self.color = color
        super().__init__(**kwargs)

    def start_engine(self):
        print(f"{self.age} {self.color} car engine started.")

class Ford:
    def __init__(self, car:Car, model):
        self.car=car
        self.model=model

car_1=Car(1997, 'Red')
mustang= Ford(car_1, 'Mustang')
print(mustang.car.start_engine())


