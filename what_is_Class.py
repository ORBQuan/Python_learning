class Person:
    # 初始化函数，类似于C++中的构造函数
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"I am {self.name}, {self.age} years old now!")

person = Person("Tom", 25)
person.introduce()

# 不同的方法类型
class Example:

    def normal_method(self):
        pass

    @classmethod
    def class_method(cls):
        pass

    @staticmethod
    def static_method():
        pass