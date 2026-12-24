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
    @wraps(func)
    def wrapper(*args, **kwargs):
        
        start = time.perf_counter()
        
        try:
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
