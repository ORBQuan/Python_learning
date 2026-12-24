# @装饰器=把下面定义的函数/类作为参数，传给这个装饰器，然后把返回值重新赋值给原来的名字
def log(func):
    def wrapper():
        print("函数开始执行")
        func()

    return wrapper

@log
def hello():
    print("hello")


class A:
    @staticmethod
    def hello():
        print("hello")

if __name__ == '__main__':
    A.hello()

