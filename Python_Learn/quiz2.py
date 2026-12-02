list1 = [1,2,3,9]
list2 = [3,4,5,1,0]
a = set()
b = set()
for i in list1:
    a.add(i)
for i in list2:
    b.add(i)

print(f"两列表的交集是{a & b}")
print(f"两列表的并集是{a | b}")
print(f"两列表的差集是{a.difference(b)}")
