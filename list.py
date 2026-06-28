# mylist=["bio","che","phy"]
# print(mylist)


##()
# thislist=["apple","banana","kiwi"]
# print(thislist)

##(list_length)
# thislist = ["apple", "banana", "cherry"]
# print(len(thislist))


##(List Items - Data Types)
# list1=["apple","kiwi","banana"]
# list2=[1,2,3,4,5]
# list3=[True,False,False]
# print(list)


##(Access Items) (topuce_2)
# thislist=["apple","liche","orange"]
# print(thislist)


##q1()
# thislist = ["apple", "banana", "cherry"]
# print(thislist[1])


##(Negative Indexing)
# thislist=["liche","orange","kiwi"]
# print(thislist[-1])


##(Range of Indexes)
# thislist=["apple","banana","kiwi","orange","liche","mango"]
# print(thislist[2:5])
# print(thislist[:4])
# print(thislist[-4:-1])



##(Check if Item Exists)
# thislist=["apple","banana","cherry"]
# if "apple"in thislist:
#     print(" yes,'apple' is in the fruits list")



##(Change List Items)  (topice_3)
# thislist = ["apple", "banana", "cherry"]
# thislist[1] = "blackcurrant"
# print(thislist)


##()
# thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
# thislist[1:3] = ["blackcurrant", "watermelon"]
# thislist[1:3] = ["watermelon"]
# print(thislist)



##(Insert Items)
# thislist=["shahil","saad","shadam"]
# thislist.insert(2,"warermelon")
# print(thislist)



##(Append Items)  (topice_4)
# thislist=["banana","mango","liche","kiwi"]
# thislist.append("orange")
# print(thislist)



##(insert_items)
# thislist=["banana","mango","liche","kiwi"]
# thislist.insert(3,"apple")
# print(thislist)

##(Extend List)
# thislist=["apple","banana","liche","kiwi","orange"]
# tropical=["pineapple","mango","papaya"]
# thislist.extend(tropical)
# print(thislist)


##q1()
# thislist = ["apple", "banana", "cherry"]
# thistuple = ("kiwi", "orange")
# thislist.extend(thistuple)
# print(thislist)


##q2()
# mylist = ['apple', 'banana', 'cherry']
# mylist.insert(0, 'orange')
# print(mylist[1])



##(Remove List Items)  (topice_5)
# thislist=["apple","banana","kawi","papaya"]
# thislist.remove("papaya")
# print(thislist)


##q1()
# thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
# thislist.remove("banana")
# print(thislist)


##(Remove Specified Index_pop)
# thislist=["apple","banana","kiwi","liche"]
# thislist.pop(1)
# print(thislist)


##q1()
# thislist = ["apple", "banana", "cherry"]
# thislist.pop()
# print(thislist)


##()
# thislist=["apple","banana","cherry"]
# del thislist[1]
# print(thislist)



##(Clear the List)
# thislist=["cherry","kiwi","banana"]
# thislist.clear()
# print(thislist)



##(Loop Lists)  (topice-5)
# thislist=["apple","liche","kiwi"]
# for x in thislist:
#     print(x) 

 ##(use the range_len)
# thislist=["apple","banana","liche"]
# for i in range(len(thislist)):
#     print( i,thislist[i])


##(Using a While Loop)
# thislist=["apple","banana","liche"]
# i=0
# while i<len(thislist):
#     print(thislist[i])
#     i=i+1
 


##(List Comprehension) (topice_6)
# fruits=["banana","kiwi","liche","apple","mango"]
# newlist=[]
# for i in fruits:
#     if "a" in i :
#         newlist.append(i)
#         print(newlist)

##q1()
# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# newlist = [x for x in fruits if "a" in x]

# print(newlist)
 # newlist = [x for x in range(10)] #3range().


##(Sort Lists) (topice_7)
# thislist=["orange","mango","kiwi","apple"]
# thislist.sort()
# print(thislist)


##q1()
# thislist=[56,34,23,54,43,12,21,11,10,19,]
# thislist.sort()
# print(thislist)


##(Sort Descendi
# thislist=["orange","banana","kiwi","applw","liche"]
# thislist.sort(reverse=True)
# print(thislist)


##q1()
# thislist=[12,1,2,21,34,43,23,44,45,54,56,76,78,87,]
# thislist.sort(reverse=True)
# print(thislist)

##(Sort Function)
# def namefunc(n):
#     return abs(n-50)
# thislist=[100,40,65,56]
# thislist.sort(key=namefunc)
# print(thislist)

##(Case Insensitive Sort)
# thislist=["apple","banana","kiwi","cherry"]
# thislist.sort()
# print(thislist)


##()
# thislist=["banana","orage","kiwi","cherry"]
# thislist.sort(key=str.lower)
# print(thislist)


##(Reverse Order)
# thislist=["banana","orange","kiwi","cherry"]
# thislist.reverse()
# print(thislist)


##(Copy Lists) (toopice_7)
# thislist = ["apple", "banana", "cherry"]
# mylist = thislist.copy()
# print(mylist)


##q1()
# thislist=[1,21,31,21,32,43,54,65,]
# mylist=thislist.copy()
# print(thislist)


##(Use the list() method)
# thislist=["apple","banana","cherry","kiwi"]
# mylist=list(thislist)
# print(mylist)


##(Use the slice Operator)
# thislist=["shahil","shadam","arif","shamee","rahual"]
# mylist=thislist[:]
# print(mylist)



##(Join Lists) (topice_9)
# list1=["a","b","c"]
# list2=[1,2,3]
# list3=list1 + list2
# print(list1)


##q1()
# list1=["ac","ab","db","af"]
# list2=[1,2,3,4]
# for i in list2:
#     list1.append(i)
#     print(list1)

    ##q2(extend )
# list1=["a","v","f"]
# list2=[1,2,3]
# list1.extend(list2)
# print (list2)


##q1(extend)
list1=["shahil","sufiyan","sakib","samee"]
list2=[0,1,2,3,4]
list2.extend(list1)
list3=list1+list2
print(list2)
