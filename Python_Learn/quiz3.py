dit = {"张三":11, "李四":32, "王五":67}
a = []
for i in dit:
    a.append((i,dit[i]))
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[j][1] > a[i][1]:
            a[i], a[j] = a[j], a[i]
print(dict(a))