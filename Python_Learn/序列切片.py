str = "月薪过万，就来黑马程序员，学python"
print(str)
ter1 = str.index("黑")
ter2 = str.index("员")
str1 = str[ter1:ter2+1]
str = str1[-1::-1]
print(str)