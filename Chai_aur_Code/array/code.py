from array import *

val = array('i', [1,2,3,4,5,6])

for i in range(0,len(val)):
    print(val[i], end=" ")

print("\n")

for x in val:
    print(x, end=" , ")
#typecode of an array
print(val.typecode)


#reverse the array
val.reverse()
for i in range(0,len(val)):
    print(val[i], end=" ")

print("\n")

print(val)

print("-----------------------------------------------------------")
#updating an array

val.insert(1,50)
for i in range(0,len(val)):
    print(val[i], end=" ")

print("\n")
val.append(100)
for i in range(0,len(val)):
    print(val[i], end=" ")

print("\n")

val[2]= 12435
for i in range(0,len(val)):
    print(val[i], end=" ")

print("\n")
print("--------------Deleting elements from array------------------")

val.pop(2)
for i in range(0,len(val)):
    print(val[i], end=" ")
print("\n")
#let say i  want remove the element "100" and idk the index
val.remove(100)
for i in range(0,len(val)):
    print(val[i], end=" ")
print("\n")

print("---------Copying the array------------")
copyArray = array(val.typecode, (x for x in val))

for i in range(0,len(copyArray)):
    print(copyArray[i], end=" ")


print("\n")
print("-------------Slicing the array-------------")

