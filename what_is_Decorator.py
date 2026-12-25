def hello():
    print("Hello Python")

# 以上是一个普通函数，接下来希望给他包装

def wrapper():
    print("函数开始执行")
    hello()
    print("函数执行结束")

# 使用闭包实现通用包装
def my_decorator(func):
    def wrapper():
        print("开始执行")
        func()
        print("执行结束")
    return wrapper

# 使用示例
# hello = my_decorator(hello)
# hello()

# python语法糖
@my_decorator
def hello():
    print("Hello Python")

# hello()

# 示例2
import time
from functools import wraps

def timer(func):
    # wraps 复制了什么
    # __name__	函数名称
    # __doc__	文档字符串
    # __module__	所属模块
    # __annotations__	类型注解
    # __qualname__	限定名称
    # __wrapped__	指向原函数

    @wraps(func)
    def wrapper(*args, **kwargs):
        
        start = time.perf_counter()
        
        try:
            # *args 会把多余的位置参数收集成一个 tuple（元组）
            # **kwargs 的作用是：接收任意数量的关键字参数，并将它们打包成一个字典（dict)
            # def func(**kwargs):
            # print(kwargs)
            # func(name="Tom", age=25, score=90)
            # 输出: {'name': 'Tom', 'age': 25, 'score': 90}
            return func(*args, **kwargs)

        finally:
            end = time.perf_counter()
            print(f"{func.__name__} 耗时: {end - start: .3f} 秒")

    return wrapper

# 使用
@timer
def process_data():
    time.sleep(1)

process_data()
