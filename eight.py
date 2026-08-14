# class Student :
#     name = "Harshal"

# s1 = Student()
# s2 = Student()
# print(s1.name)
# print(s2.name)



# class Car :
#     colour = "Blue"
#     brand = "Mercedes"

# car1 = Car()
# print(car1.colour)
# print(car1.brand)

# _ _ INIT _ _ FUNCTION ------------------------------------------------------------------------->

# class Student :
#     def __init__(self,fullname):
#         self.name = fullname
#         print("adding a new student in database ..")

# s1 = Student("karan")
# print(s1.name)

# s2 = Student("arjun") 
# print(s2.name)


# -------------------------------------------------------------------------------------------------------------
# class Student :
#     # DEFAULT CONSTRUCTORS --------------------------->
#     def __init__(self):
#         pass
#     # PARAMETERISED CONSTRUTORS ---------------------------------------->
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#         print("adding a new student in database ..")

# s1 = Student("karan",96)
# print(s1.name,s1.marks)

# s2 = Student("arjun",99) 
# print(s2.name,s2.marks)

# CREATE STUDENT CLASS THAT TAKES  NAME AND MARKS OF 3 SUBJETCS AS ARGUMENT IN CONSTRUCTOR . THEN CREATE A METHOD TO PRINT THE AVERAGE .

# class Student :
    # CONSTTRUCTOR --------------------------------------------->
    # def __init__(self,name,marks):
    #     self.name = name 
    #     self.marks = marks 

    # METHOD ---------------------------------------------------->
#     def get_avg(self) :
#         sum = 0 
#         for val in self.marks :
#             sum += val 
#         print("Hi" , self.name , " your avg score is :- " , sum/3)

# s1 = Student("Harshal",[99,98,97])
# print(s1.name , s1.marks)
# s1.get_avg()    

#  STATIC METHODS ------------------------------------------------------------------------------------>
# METHODS THAT DO NOT USE THE SELF PARAMETER (work at class level)
# class Student :
#     @staticmethod # decorator
#     def hello() :
#         print("hello")


# PRACTICE QUESTION ----------------------------------------------------------->
# QUE .. ---> CREATE ACCOUNT CLASS WITH 2 ATTRIBUTES --> BALANCE AND ACCOUNT NO. CRATE METHODS  FOR DEBIT , CREDITS & PRINTING THE BALANCE .
class Account :
    def __init__(self,balance,account):
        self.balance = balance
        self.account = account

    # DEBIT METHOD ------------------------>
    def debit(self,ammount):
         self.balance -= ammount
         print("Rs.",ammount,"was Debited")
         print("TOTAL BALANCE = ", self.balance)

    # CREDIT METHOD -------------------------->
    def credit(self,ammount):
        self.balance += ammount
        print("Rs.",ammount,"was Credited")
        print("TOTAL BALANCE = ", self.balance)

    # get balance ------------------------------>
    def get_bal(self):
        return self.balance


acc1 = Account(2000000,12345)
# print(acc1.balance)
# print(acc1.account)

acc1.debit(5000)
acc1.credit(4000)
