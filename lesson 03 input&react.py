#input 的本质
age = input("What is your age?")
print(f"the age is {age} and its a {type(age)} ")
#用户输入的东西被默认为一个字符串，因此此时输出的是<class 'str'>

#如果需要计算，则需要进行类型转换
age = int(age)
print(f"10 years later you will be {age+10} and now its a {type(age)}")

#其他的类型转换
height = float(input("what is your height (m)?"))
weight = float(input("what is your weight (kg)?"))
print(f"the height is {height} m and its a {type(height)}")
print(f"the weight is {weight} kg and its a {type(weight)}")
BMI = weight/(height**2)
print(f"BMI is {BMI} and it's {type(BMI)}")

#将结果保留两位小数，转换成百分比等
print("Now keep 2 digits:")
print(f"the height is {height:.2f} m and its a {type(height)}")
print(f"the weight is {weight:.2f} kg and its a {type(weight)}")
print(f"BMI is {BMI:.2%} and it's {type(BMI)}")