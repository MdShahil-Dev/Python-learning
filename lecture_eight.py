# class student:
#     name = "shahill"
# s1=student()
# print(s1.name)

# s2=student()

# print(s2.name)



# class car:
#     color="blue"
#     brand="merceds"
# car1=car()
# print(car1.color)
# print(car1.brand)


# class student:
#     name="shahil" 
# def __int__(self):
#     print(self)
#     print("adding new student in darabase..")
# s1=student() 
# print(s1)   
    





class account:
    def __init__(self,bal,acc):
          self.balance=bal
          self.account_no=acc

def  debit(self,amount):
    self .balance-=amount
    print("Rs.",amount,"was debited")
    print("total balance =".self.get _balance())
    
    def  credit(self,amount):
        self.balance+=amount
    print("Rs.",amount,"was credit")
    print("total balance=".self.get balance())

    def get_balance(self):
        return self.balance
    
    acc1= account(10000,12345)
    print(acc1.balance)
    print(acc1.account_no)