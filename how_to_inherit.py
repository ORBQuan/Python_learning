class Animal:
    def eat(self):
        print("eat")

# python类继承写法
# class 类名(父类)
class Dog(Animal):
    pass

dog = Dog()
dog.eat()