my_list = [1, 2, 3, 6, 6, 6, 8, 8, 0, 0, 2 , 5, 8, 7]
# 方法1
result_list = list(set(my_list))
print(result_list)
# 方法2
new_list = []
for i in my_list:
    x = 0
    for j in new_list:
        if i == j:
            x = 1
            break
    if x == 0:
        new_list.append(i)
print(new_list)
