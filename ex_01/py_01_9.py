def login():
    print("this is a function for login")
def say_hello():
    print("hello")
    print("bingbing")
    print("18 years old")
def buy():
    return "a cup of fruit tea"

def funa():
    print (123)
    print (456)
    return 123
    return 456 

def add():
    a = 1
    b = 2
    print(a + b)
    return a + b

def funa(name1, name2, name3):
    print(name1)
    print(name2)
    print(name3)

def funb(name1 = 'sb'):
    print(name1)

def func(*args):
    print(*args)

def fund(**kwargs):
    print(kwargs)
    print(type(kwargs))

def study():
    print('study')

def course():
    study()
    print('python')

def study_python():
    print('study')
    def course():
        print('python')
    course()

login()
login()
funa('s', 'b', 'w')
fund(name = 'kflho', age = '18')
