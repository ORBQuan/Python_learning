def outer():
    message = "Hello Python"

    def inner():
        print(message)

    return inner

# 闭包会让内部函数保留对外部函数中所引用变量的访问能力
func = outer()
func()