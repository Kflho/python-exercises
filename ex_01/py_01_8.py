import copy
int(1.2)
str(-1.80)
print(eval('10+10'))
print(eval('[1, 2, 3, 4]'), type(eval('[1, 2, 3, 4]')))
print(list("abcdefg"))
print(list((1, 2, 3)))
print(list({1, 2, 3}))
print(list({'name':'Kflho'}))

list_1 = [1, 2, 3, 4, [1, 2, 3]]
list_2 = list_1
list_3 = copy.copy(list_1)
list_4 = copy.deepcopy(list_1)
list_1.append(5)
print(list_2, list_3, list_4)
print(id(list_1[4]))
print(id(list_3[4]))
print(id(list_4[4]))

set = {1, 2, 3}
print(set, id(set))
dict = [1, 2, 3]
print(dict, id(dict))