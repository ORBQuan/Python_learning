from typing import TypeVar

# 1. TypeVar("T")：创建一个名称为 "T" 的类型变量对象。
# 2. T =：将创建出来的对象赋值给 Python 变量 T。
T = TypeVar("T")

# 参数items是一个T类型的列表
def get_first(items: list[T]) -> T:
    return items[0]

a = get_first([1, 2, 3])
b = get_first(["hello", "world"])