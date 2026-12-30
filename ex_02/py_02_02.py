class Person:
    age = 18
    name = "Kflho"
    def __init__(self, name, age, height):
        print("this is the init function")
        self.age = age
        self.name = name
        self.height = height
    def play(self):
        print("playing")
    def introduce(self):
        print(f"{self.name}'s age is {self.age}")
    def __del__(self):
        print(f"{self.name} has been deleted")
kf = Person("kflho", "18", "200000")
kf.sex = "chiotto"
print(kf.sex)
kf.play()
kf.introduce()
del kf