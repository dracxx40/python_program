class Animal:
    def eat(self):
        print("Eating")

class  Dog (Animal):
    def bark(self):
        print("Bark")

class  Fish (Animal):
    def swim(self):
        print("Swimming")

Dog = Dog()
Dog.eat()
Dog.bark()

Fish = Fish()
Fish.eat()
Fish.swim()