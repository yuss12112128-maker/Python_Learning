# 基本语法 if 条件:    必须要打英文冒号
#     执行代码
from tkinter import BitmapImage

age = int(input("what is your age?"))
if age >= 18:
    print("you are old enough to deposit $50,00")
else:
    print("go home kid")

##if语句使用文本缩进来区分是否属于if函数的管辖范围
if age >= 18:
    print("you can watch pron, young man. Congrats")
else:
    print("Dont make me send you back to your parents")
print(age)#该行不属于if或者else管辖，怎么都能运行

##多条件，用来区分更多层级
score = float(input("Enter your score:"))
if score >= 90:
    print(f"damn you're good you got a {score:.2f}.")
elif score >= 80:
    print(f"that is ok, you got a {score:.3f}.")
elif score >= 60:
    print(f"just so so. you got a {score:.4f}.")
else:
    print(f"you're doomed! you got a {score:.5f}.")

##
# 条件符号（必须记住）
# 符号	含义
# ==	等于
# !=	不等于
# >	    大于
# <	    小于
# >=	大于等于
# <=	小于等于

##使用目前所学做一个BMI计算器
height = float(input("Enter your height(m):"))
weight = float(input("Enter your weight(kg):"))

BMI = weight / (height **2)
if BMI < 18.5:
    print("you are underweight")
if BMI >= 18.5 and BMI <= 25:       #要对其，否则判断不对
        print("you are normal")
elif BMI >= 25 and BMI <= 30:
        print("you are overweight")
else:
    print("you are obese")

#判断奇偶数
if age % 2 == 0: # %作为运算符的意思是“取余数”
    print("you are an even")
else:
    print("you are an odd")