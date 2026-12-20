tua = (1, 2, 3, 4, 5)
name = "Kflho"
age = 22
info = (name, age)
print("%s is %d years old"%info)

dic = {"name":"kflho", "year":"22"}

print(dic['name'])
print(dic.get("name"))

del dic


dic = {"name":"kflho", "year":"22"}
print(dic.keys())
print(dic.values())
print(dic.items())

set = {1, 2, 3, 4, 5, 6, 1}
print(set)
set.add(100)
print(set)
set.remove(1)
print(set)