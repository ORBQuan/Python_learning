def outer():
    def inner():
        print("Hello")

    return inner

func = outer();
func()