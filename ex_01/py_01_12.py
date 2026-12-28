def add():
    s = 0
    for i in range(1, 101):
        s += i
    print(s)
add()
def add_2(n):
    if n != 1:
        return n + add_2(n - 1)
    else:
        return 1

print(add_2(100))

def add_f(n):
    if n != 1 & n != 2:
        return add_f(n-1) + add_f(n - 2)
    else:
        return 1

print(add_f(3))


def outer():
    n = 10
    def inner():
        print(n)
    return inner
print(outer())
outer()()

def outer_2(m):
    n = 10
    def inner(o):
        print(f"the solution is {m + n + o}")
    return inner

print(outer_2(20)(20))

a = 1
print(id(a))
a = 2
print(id(a))

def outer_3(m):
    print("the m in outer_3 is %d"%(m))
    def inner(n):
        nonlocal m 
        print("the n in inner is %d"%(n))
        m = m + n
        return m
    return inner

ot = outer_3(10)
print(ot(10))
print(ot(10))
print(ot(10))

def test():
    print("开始注册")
    print("login")


def test_new():
    print("send mails")


def wrapper(func):
    def inner(*args, **kwargs):
        func()
        test_new()
    return inner    

wrapper(test)()

def outer_4(fn):
    def inner(name):
        print(f"{name} is the parameter of the inner function")
        fn(name)
    return inner

#@outer_4
def func(name):
    print("this is the function which is being decorated")

#func("Kflho")

ot_2 = outer_4(func)
print(ot_2)
ot_2("Kflho")

def outer_5(fn):
    def inner(*args, **kwargs):
        print("the func_5 has been decorated")
        fn(*args, **kwargs)
    return inner

def outer_6(fn):
    def inner(*args, **kwargs):
        print("the func_5 has been decorated twice")
        fn(*args, **kwargs)
    return inner

@outer_5
@outer_6
def func_5(*args, **kwargs):
    print(args)
    print(kwargs)

func_5("sb", "bitch", name = "Kflho")