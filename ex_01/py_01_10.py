def outer():
    a = 5
    print(f"the num of a in outer function is {a}")
    def inner():
        nonlocal a
        a = 20
        print(f"the num of a in inner function is {a}")
    inner()
    print(f"the num of a in outer function is {a}")

outer()

add = lambda a, b:a + b
funa = lambda : '一桶水果茶'
funb = lambda name:name
func = lambda name='kflho':name
fund = lambda *args:args
fune = lambda **kwargs:kwargs

print(funa)
print(funb('name'))
print(func)
print(fund('kflho', 'megumin'))
print(fune(kflho='megumin'))

comp = lambda a, b:"a < b" if a < b else "a > b" 

# 内置函数
print(abs(-100))
print(sum([1, 2, 3]))

list_1 = [1, 2, 3]
list_2 = ['a', 'b', 'c']
print(zip(list_1, list_2))
for i in zip(list_1, list_2):
    print(i)
    print(type(i))

print(list(zip(list_1, list_2)))

def func(x):
    print(x)
    return x*5
iter1 = [1, 2, 3, 4, 5]
mp = map(func, iter1)
print(type(mp))
print(list(mp))

from functools import reduce
list_3 = [1, 2, 3, 4]
def add(x,y):
    return x + y
res = reduce(add, list_2)

list_4 = [1, 2, 3, 4]
a, *args = list_4
print(args)