print(10 + 10)
print("10" + "10")
class Animal(object):
# Kururun
    def shout(self):
        print("animals can shout")
    @staticmethod
    def Kururun():
        print("say Kururun")
    @classmethod
    def seadog(cls):
        print("cls:", cls)

class Cat(Animal):
    def shout(self):
        print("meow")

class Dog(Animal):
    def shout(self):
        print("wolf wolf")

def test(obj):
    obj.shout()

cat = Cat()
cat.shout()
dog = Dog()
dog.shout()
test(cat)
test(dog)
Animal.Kururun()
haigou = Animal()
haigou.Kururun()
haigou.seadog()