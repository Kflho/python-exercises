a = 'hello'
print(a,type(a))
a1 = a.encode()
print (a1)
print(type(a1))

st = "this is kf"
st_encode = st.encode("utf-8")
print(st_encode)
st_decode = st_encode.decode("utf-8")
print(st_decode)

print("10" + "10")
name_1 = "f"
name_2 = "k"
print(name_1 + name_2)
print("kf\n"*5, sep = "")

print('a' in "kf")
print('f' in "kf")
print('a' not in "kf")

name = "kflho"
print(name[1])
print(name[0])

print(name[0:6:2])
print(name[-1::-1])

name = "kflho"
print(name.find("i"))
print(name.find("l",0, 3))
print(name.find("k",0, 3))
# print(name.index("K"))
print(name.index("k", 0, 3))
print(name.count("k"))
print(name.startswith("k"))
print(name.startswith("k", 1))

print(name.replace("f", "l"))
print(name.replace("l", "f", 0))
print(name.split("l"))
print(name)
print(name.capitalize)
print(name.lower())
print(name.upper())

list = ["k", "f", "l", "h", "o"]
print(list, type(list))
sb = input("input sb")
if sb in list:
        print(f"sb {name} sb")
else:
    print("not in kflho")
    list.append(sb)
print(list)
[print (i*5) for i in list if i == "k"]
new_list = []
[new_list.append(i) for i in name]
print(new_list)