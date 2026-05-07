month = eval(input("请输入你要查询的月份:"))
if month < 1 or month > 12:
    month = eval(input("不正确的月份，重新输入："))
monthDays = [31,28,31,30,31,30,31,31,30,31,30,31]
print(f"{month}月的天数为{monthDays[month - 1]}")