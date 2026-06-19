#布尔值只有两种状态：True 和 False
#大部分时间他们是被运算出来的,like:
print(5>3)
print(5<3)

#常见的比较符号
# >   大于
# <   小于
# >=  大于等于
# <=  小于等于
# ==  等于（注意是两个等号）   ！！！注意， = 用于赋值；== 用于比较，判断
# !=  不等于

#布尔值一般存在变量里
price = float(input("Enter your price:"))
ma = 100
is_buy = (price<ma)
is_breakout = (price>ma)
is_stop_loss = (price<95)
is_holding = (price==ma)
print(f"is_buy:{is_buy}"
      f"\nis_breakout:{is_breakout}"# 多出 \n 是为了另起一行
      f"\nis_stop_loss:{is_stop_loss}"
      f"\nis_holding:{is_holding}")

#常见的转义字符
# \n	换行	"Hello\nWorld" → 两行
# \t	制表符（Tab）	"A\tB" → A B
# \\	反斜杠本身	"C:\\Users" → C:\Users
# \"	双引号	"He said \"Hi\"" → He said "Hi"
# \'	单引号	'It\'s good' → It's good
# \r	回车符	较少使用
# \b	退格	较少使用

#循环
#当一个变量不是一个数字，而是一列数字的时候，like:
prices= [100, 101, 102, 103, 104, 105, 106]# 这类似一个多维向量？
# 如果要输出这个price，一个个手动输入太蠢了
# 此时引入循环：
# for 变量 in 数据 这儿的变量是新定义的，不同于price的新变量，而数据指的就是原来的price
#     执行代码，like:
for p in prices:
    if p>102.5:
        print(f"buy in @ price:{p:.2f}")
    else:
        print(f"not buy in @ price:{p:.2f}")