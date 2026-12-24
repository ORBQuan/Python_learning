from typing import Protocol

# 继承关键字 Protocol 的类，规定一个对象必须具备什么能力
class Flyable(Protocol):
    def fly(self) -> None:
        print()

class Bird:
    def fly(self) -> None:
        print("鸟在飞")

class Airplane:
    def fly(self) -> None:
        print("飞机在飞")

# 使用示例: 参数obj 类型Flyable类，只需要对象有fly函数即可，不需要是Flyable的子类
def make_it_fly(obj: Flyable):
    obj.fly()

# 调用函数，将Bird的对象作为参数传递
make_it_fly(Bird())

