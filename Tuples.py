# mytuple=["apple","banana","cherry","liche"]
# print(mytuple)

##q1(len)
# thistuple=["shahil","sadam","ata","mustak","saad","sufiyan","sakib"]
# print(len(thistuple))


##q1(one item tuple remember the comma)
# thistuple=("apple")
# print(type(thistuple))

# ##not a tuple

# thistuple=("apple")
# print(type(thistuple))


##(data_type)
# tuple1=("apple","banana","cherry","liche")
# tuple2=(3,5,6,7,8)
# tuple3=(True,False,False)
# print(tuple3)

##(type)
# thistuple=("shahil","sakib","sufiyan","aftab")
# print(type(thistuple))

##(The tuple() Constructor)
# thistuple=tuple(("apple","banana","liche"))#note the double roundbrackets
# print(thistuple)


##(update tuples)  (topice_2)
# x={"apple","banana","cherry"}
# y=list(x)
# y[1]="kiwi"
# x=tuple(y)
# print(x)


##(add items)
# thistuple=("apple","banana","cherry","kiwi")
# y=list(thistuple)
# y.append("orange")
# thistuple=tuple(y)
# print(y)


##(q2)
# thistupel=(92,45,21,12,44)
# y=list(thistuple)
# y.append(78)
# thistuple=tuple(y)
# print(y)


##(q3)
# thistuple=("apple","banana","cherry","kiwi")
# y=("orange",)
# thistuple+=y
# print(thistuple)


##(Remove Items)
# thistuple=("apple","banana","cherry","kiwi")
# y=list(thistuple)
# y.remove("kiwi")
# thistuple=tuple(y)
# print(y)

##(Unpacking a Tuple)  (topice_3)
# fruits=("apple","banana","cherry","kiwi")
# print(fruits)

##(q2)
# fruits=("cherry","kiwi","liche","orange")
# (green,yellow,red)=fruits
# print(green)
# print(yellow)
# print(red)


##(Loop Tuples)
# thistuple=("apple","banana","cherry","kiwi")
# for x in thistuple:
#     print(thistuple)


##(range_len)
# thistuple=("banana","cherry","kiwi")
# for x in  range (len(thistuple)):
#     print(thistuple[x])


    ##(Using a While Loop)
# thistuple=("shahil","shadam","sufiyan","ata")
# i=0
# while i< len (thistuple):
#     print(thistuple[i])
#     i=i+1


##(Join Tuples)
tuple1=("a","c","d","f")
tuple2=(23,44,55,22,11)
tuple3=tuple1+tuple2
print(tuple)


##(Multiply Tuples)
tuple=("orange","cherry","kiwi")
mytuple=tuple*2
print(mytuple)

