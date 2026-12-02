mylist = [1,2,3,4,5,6,7,8,9,10]
print(mylist.index(5))
mylist[0] = 3
print(mylist)
mylist.insert(1,"hello")
print(mylist)
mylist.append("world")
print(mylist)
del mylist[0]
print(mylist)
mylist.pop(0)
print(mylist)
mylist.remove("world")
print(mylist)
# mylist.clear()
# print(mylist)
new = mylist[:2]
print(new)