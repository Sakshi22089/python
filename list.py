list1=[1,2,3,4,5]#it is a immutable(its change a list)
list2=[9,8,7,7,0]
print(list1,list2)

print(id(list1),id(list2))
list1.append(6)
print(list1,list2)
print(id(list1),id(list2))