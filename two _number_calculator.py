n1=int(input("enter the frist number:"))
n2=int(input ("enter the second number:"))
print("\n1 .add")
print("2.substr")
print("3.multpy")
print("4.divide")
choice=input("1/2/3/4:")
if  choice=="1":
    print("result=",n1+n2)
elif choice=="2":
    print("result=",n1-n2)
elif choice=="3":
    print("result=",n1*n2)
elif choice=="4":
    print("result=",n1/n2)
else:
    print("galt choice")            
