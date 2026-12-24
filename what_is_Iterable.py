numbers = [10, 20, 30]

for num in numbers:
    print(num)

# 这里的 numbers 就是一个可迭代对象
# list tuple str dict set range

# 使用 iterator 迭代器访问
numbers = [10, 20, 30]
it = iter(numbers)
print(next(it))
print(next(it))
print(next(it))
