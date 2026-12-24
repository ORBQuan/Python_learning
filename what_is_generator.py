class MyIterator:
    def __init__(self):
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.num > 3:
            raise StopIteration

        result = self.num
        self.num += 1
        return result


it = MyIterator()

print(next(it))  # 1
print(next(it))  # 2
print(next(it))  # 3

# 这个例子里面，你需要自己维护：
# - 当前执行到哪里了。
# - 下一次返回什么。
# - 什么时候结束。
# - 抛出 StopIteration。
# 如果逻辑复杂，这些状态维护起来就比较麻烦。


# 而 yield 可以让 Python 帮我们维护这些状态。
def my_generator():
    yield 1
    yield 2
    yield 3

gen = my_generator()
print(next(gen))
print(type(gen))

def my_range(start, end):
    while start < end:
        yield start
        start += 1

gen = my_range(1, 5)
for num in gen:
    print(num)