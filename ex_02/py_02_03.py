# 封装
class Person:
    name = "Kflho"
    __age = "22"
    _sex = "megumin"
    def introduce(self):
        print(f"{self.__age} is 22")
    def __play(self):
        print("sb")
    def _megumegu(self):
        print("megumegu")
# 开放属性
pe = Person()
print(pe.name)
Person.name = "chiotto"
print(pe.name)
# 隐藏属性
print(pe.introduce())
# 私有属性
print(pe._sex)
# print(pe.__play())
print(pe._megumegu())

class Megu:
    def maimai(self):
        print("到底干嘛")
class Megumegu(Megu):
    def maimai(self):
        Megu.maimai(self)
        print("到底想干嘛"*5)

megumin = Megumegu()
megumin.maimai()

class Chiotto():
    def chiotto(self):
        print("chiotto"*5)

class Naren(Megumegu, Chiotto):
    pass

naren = Naren()
naren.maimai()
naren.chiotto()


class Kururun():
    name = "Kururun"
    def say_kurun(self):
        print(f"{self.name} say \"kururun\"")

haigou = Kururun()
haigou.say_kurun()