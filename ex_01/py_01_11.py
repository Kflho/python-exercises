
# def funa():
#     raise Exception("a error")
#     print("111")

# funa()

def login():
    pwd = input("please input your password")
    if len(pwd) >= 6:
        return "密码输入成功"
    else:
        error = Exception("长度不足六位，密码输入失败")
        raise error

try:
    print(login())
except Exception as error:
    print(error)

print(12345)
import pyex
print(pyex.name)
pyex.funa()
pyex.test()

import packex.login
packex.login.login()

