# CLASS ------------------> CLASS IS A BULEPRINT
# CLASS IS SHOULD BE IN PASCAL CASE --------->

# OBJECT -------> OBJECT IS AN INSTANCE OF THE CLASS 
# functions inside class are called methods ........
# class Atm:
#     # constructor ----------> __init__
#     # instance varaible ---------> jo bhi variables hum constructor ke andar banate hain usko instance variable bolte hain .
#     def __init__(self):
#         self.__pin = ""
#         self.__balance = 0
#         print(id(self))
#         self.__menu()
#     def get_Pin(self):
#         return self.__pin
    
#     def set_pin(self,new_pin):
#         self.__pin = new_pin
#         print("PIN changed")

#     def __menu(self):
#         user_inuput = input("""
#                 Hello , How would you like to proceed ?
#                 1. Enter 1 to create PIN
#                 2. Enter 2 to DEPOSIT
#                 3. Enter 3 to WITHDRAW
#                 4. Enter 4 to CHECK BALANCE
#                 5. Enter 5 to EXIT
# """)
#         if user_inuput == "1":
#             self.Create_pin()
#         elif user_inuput == "2":
#             self.Deposit()
#         elif user_inuput == "3":
#             self.Withdraw()
#         elif user_inuput == "4":
#             self.Check_Balance()
#         else :
#             print("EXIT")

        
#     def Create_pin(self):
#         self.__pin = int(input("Enter your PIN"))
#         print("PIN set succesfully")
#         self.__menu()
#     def Deposit(self):
#         temp = int(input("Enter your PIN"))
#         if temp == self.__pin:
#             amount = int(input("Enter the amount"))
#             self.__balance = self.__balance + amount 
#             print("Deposite succesfull")
#         else:
#             print("Entered PIN is incorrect")
#         self.__menu()
#     def Withdraw(self):
#         temp = int(input("Enter your PIN"))
#         if temp == self.__pin:
#             amount = int(input("Enter the amount"))
#             if amount <= self.__balance:
#                 self.__balance = self.__balance - amount
#                 print("Operation Succecfull")
#             else :
#                 print("Insufficient Balance")
#         else:
#             print("Invalid PIN")
#         self.__menu()
#     def Check_Balance(self):
#         temp = int(input("Enter your PIN"))
#         if temp == self.__pin:
#             print(self.__balance)
#         else:
#             print("Invalid PIN")
#         self.__menu()
# SBI = Atm()
# print(SBI.get_Pin())
# print(SBI.set_pin(5372))
# print(SBI)


# FRACTION ------------------------->
# class Fraction:
#     def __init__(self,n,d):
#         self.num = n
#         self.deno = d

#     def __str__(self):
#         return "{}/{}".format(self.num,self.deno)
    
#     def __add__(self,other):
#         temp_num = self.num*other.deno + self.deno*other.num
#         temp_deno = self.deno*other.deno 
#         return "{}/{}".format(temp_num,temp_deno)
    
#     def __sub__(self,other):
#         temp_num = self.num*other.deno - self.deno*other.num
#         temp_deno = self.deno*other.deno 
#         return "{}/{}".format(temp_num,temp_deno)
    
#     def __mul__(self,other):
#         temp_num = self.num*other.num 
#         temp_deno = self.deno*other.deno 
#         return "{}/{}".format(temp_num,temp_deno)
    
#     def __truediv__(self,other):
#         temp_num = self.num*other.deno 
#         temp_deno = self.deno*other.num 
#         return "{}/{}".format(temp_num,temp_deno)
    
# x = Fraction(4,5)
# print(x)
# y = Fraction(6,4)
# print(y)

# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)

# OOPS by apna college -------------------------->
# to map with real world scenerios , we started using objects in code .
# This is called object oriented programming .

# # CREATING CLASS ------------>
# class Student:

#     # default constructor -------->
#     def __init__(): 
#         pass
#     # parameterize constructor ------->
#     colloge_name = "ABCD"
#     def __init__(self,name,marks:int):
#         self.name = name
#         self.marks = marks
#         print("adding new student in database")


# # CREATING OBJECTS ------------------>
# s1 = Student("Harshal",79)
# print(s1.name,f"Marks{s1.marks}")
# s2 = Student("Arjun",78)
# print(s2.name,f"marks{s2.marks}")
# print(s1.colloge_name) or print(Student.colloge_name)
# ---------------------------------------------------
# class Car():
#     color = "Blue"    
#     brand = "Mercedes"

# car1 = Car()
# print(car1.color)
# print(car1.brand)

# --------------------------------------------------
# class Student():
#     colloge_name = "ABCD"

#     def __init__(self,name:str,marks:int):
#         self.name = name
#         self.marks = marks

#     def welcome(self):
#         print("Welcome Student",self.name)

#     def get_marks(self):
#         return self.marks

# s1 = Student("Harshal",98)
# s1.welcome()
# print(s1.get_marks())

# ---------------------------------------------------------
# Create a student class that takes names and marks of three subject as arguments in constructor . Then create a method to print the average ----------------->

# class Student():
#     def __init__(self,name:str,marks:int):
#         self.name = name
#         self.marks = marks
#     @staticmethod # ----------------------> decorator
#     def hello():
#         print("Hello")
#     def get_avg(self):
#         sum = 0 
#         for i in self.marks:
#             sum += i
#         print(f"Hi {self.name} your average marks is {sum/3}")

# s1 = Student("Harshal",[98,86,99])
# # print(s1)
# s1.get_avg()
# s1.hello()
# s1.name = "Iron Man"
# s1.get_avg()

# ABSTRACTION -----------------------------> Hiding the implementation details of a class and only showing the essential features to the user .

# class Car():
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False
#     def start(self):
#         self.clutch = True
#         self.acc = True
#         print("Car started....")

# car1 = Car()
# car1.start()

# ENCAPSULATION -----------> Wrappping data and functions into a single unit(object).

# Lets_practice ----------------->Create Account class with 2 attributes - balance and account no. Create methods for debit,credit and printing the balance.

class Account():

    def __init__(self,balance,account):
        self.balance = 0
        self.account = account

    # debit method 
    def debit(self,amount):
        self.balance -= amount
        print(f"Rs.{amount} is debited from your account")
        print(f"Total balance{self.balance}")
    def credit(self,amount):
        self.balance += amount
        print(f"Rs. {amount} is credited to your bank account")
        print(f"Total balance{self.balance}")

    def get_balance(self):
        return self.balance

acc1 = Account(1000000000,12345)
acc1.debit(1000)
acc1.credit(10000)
