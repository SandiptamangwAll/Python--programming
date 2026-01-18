def outer_fun(text):
    message = "hello" +text

    def inner_fun():
        print(message)
    
    inner_fun()

outer_fun("World!")