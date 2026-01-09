#shallow means a same bag with same item
#deep means a same bag with different item

#shallow copy
import copy
a = [[1, 2],[ 3, 4]]
box1=[1,2]
box2=[3,4]
b = a.copy()

#deep copy
c = copy.deepcopy(a)

a[0][0] = 15
print("a:", a)
print("b:", b)
print("c:", c)