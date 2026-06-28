# print("hello word")
##Varibal

# q1 = "Sahil"
# q2 = 15
# q3 = 7
# print(q1)
# print(q2)
# print(q3)


##data types
# name="shahil"
# age=15
# price=25.99
# print(type(name))
# print(type(age))
# print(type (price))

##q2
# a = "Python"
# b = 100
# c = 3.14
# d = False
# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))

##tyoe casting
# x = "20"
# y = int(x)

# print(y + 5)

# x = 15
# y = str(x)

# print(type(y))




##sum of two number
# a=5
# b=30
# sum=a+b
# print(sum)


##operators
# a=20
# b=4
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)


# a = 12
# b = 5

# print(a + b)
# print(a - b)
# print(a * b)
# print(a % b)


 ##arithetic operators
# a=5
# b=10
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)
# print(a**b)


##relation operators
# a=50
# b=20
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)

##Agla Topic: Input Function

# input() ##user se data lene ke liye use hota hai.

# name = input("Enter your name: ")

# print(name)


# num = int(input("Enter number: "))
# print(num + 10)

##strings=text(letters,words, sentences)

##string types check
# name="shahil"
# print(type(name))

##string ke  characters indexing
# name= "shahil"
# print(name[0])
# print(name[1])
# print(name[2])
# print(name[3])
# print(name[4])
# print(name[5])


##negative indexing length characters
# name="shahil"
# print(name[-1])
# print(name[-2])
# print(name[-3])
# print(name[-4])
# print(name[-5])
# print(len(name))

##string concatenation (jodna)
# first = "Md"
# last = "Sahil"

# print(first + " " + last)



# name="python"
# print(name[0])
# print(name[3])
# print(name[-1])
# print(len(name))


##string slicing
# name="python"
# print(name[0:4])
# print(name[4:8])
# print(name[5:])


##string slicing negative
# name ="python"
# print(name[-4:])
# print(name[-2:])

##reverse string
# name="python"
# print(name[::1])
# print(name[::6])

##q1
# text = "PYTHON"
# print(text[0:3])
# print(text[2:])
# print(text[-3:])



##string method(methed in 8 types)
# name="shahil"
# print(name.upper())
# print(name.lower())
# print(name.capitalize)
# print(name.title())
# print(len(name))
# print(name.count("p"))
# print(name.find("p"))
# print(name. replace("python","java"))

##q1
# text = "banana"

# print(text.upper())
# print(text.count("a"))
# print(len(text))

##list
# fruits=["apple" ,"banan","mango"]
# print(fruits)


##if statement
# age=18
# if age>=18:
#     print("you can vote")

    ##if _else statament
    # age=25
    # if age>=18:
    #     print("you can vote")
    # else:
    #     print("you cannot vote")




  ##if _elfe_else statement
        
# marks = 75

# if marks >= 90:
#     print("Grade A")
# elif marks >= 60:
#     print("Grade B")
# else:
#     print("Grade C")


##condition statement
# num = 10

# if num > 5:
#     print("Yes")

    ##q1
#     num = 7

# if num > 10:
#     print("A")
# else:
#     print("B")


    ##q2
# x=20
# if x < 10:
#     print("A")
# elif x < 30:
#     print("B")
# else:
#     print("C")




##loop for loop
# for i in range(5):
# print("hello")
#     print(i)

##q1
# for i in range(1, 6):
#     print(i)


##q2range (start, and, step)
# for i in range(1,10,2):
#     print(i)


##string with loop
# name="shahil"
# for i in name:
#     print(i)



##table in examle
# for i in range(1,11):
#     print(2*i)


##q2
# for i in range(10, 0, -2):
#     print(i)

##3
# for i in range(10, 0, -2):
#     print(i)

##q1for loop(1 se 20 even number print) 
# for i in range(2,21,2):
#     print(i)



##q2(1 to 10 number in sum)
# total=0
# for i in range(1,11):
#     total=total+i
#     print(total)


# ##q3(string characters alag _alge ptint)
# name="shahil"
# for ch in name:
#     print(ch)

##q4(reverse counting)
 # for i in range(10,0,-1):
#     print(i)

##q5(count "a")
# text= "banana"
# count=0
# for ch in text:
#     if ch =="a":
#         count+=1
#         print( count)


##while loop
# i=1
# while i<=5:
#     print(i)
#     i+=1


##q2
# i=1
# while i <=5:
#     print(i)
#     i=i+1


##q3(1 se 10 table print)
# i=2
# while i<=10:
#     print(i)
#     i=i+2
##q4
# i=5
# while i >=1:
#     print(i)
#     i=i-1
##q5(2 ks table)
# i=1
# while i <=10:
#     print(2*i)
#     i=i+1

##q6 
# i=100
# while i >=1:
#     print(i)
#     i=i-1


##q7(multiple table)
# i=1
# while i <=10:
#         print("2 x", i,"=" ,2*i)
#         i=i+1

##nested loops
# for i in range(5):
#     for j in range(2):
#         print("*")

##q1(pattern print)
# for i  in range(4):
#     for j in range(4):
#         print("*",end= " ")
#     print()

##q2
# for i in range(1,5):
#     for j in range(i):
#         print("*",end=" ")
#     print()        


##q3
# for i in range(1,6):
#     for j in range(i):
#         print( " ", end=" *")
#     print() 

    ##q4   
# for i in range (5,0,-1):
#     for j in range(i ):
#         print("*",end= " ")
#     print()





str1 ="shahil"
print(str1.islower())

