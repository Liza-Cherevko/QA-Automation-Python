class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def call_my_name(self):
        print(f'I am {self.name}')


class Cat(Animal):
    def __init__(self, name, color, has_tail, is_alive):
        super().__init__(name, color, is_alive)
        self.has_tail = has_tail

    def say_meow(self):
        print(self.has_tail)


class Dog(Animal):
    def __init__(self, name, color, is_alive):
        super().__init__(name, color)
        self.is_alive = is_alive

    def say_gav(self):
        print(self.is_alive)


class CatDog(Cat, Dog):
    def __init__(self, name, color, has_tail, is_alive, is_cat_dog):
        super().__init__(name, color, has_tail, is_alive)
        self.is_cat_dog = is_cat_dog

print(CatDog.__mro__)

cat_dog=CatDog(name="Fluffy", color="White", has_tail=True, is_alive=True, is_cat_dog=True)
print(cat_dog.name, cat_dog.color, cat_dog.has_tail, cat_dog.is_alive, cat_dog.is_cat_dog)