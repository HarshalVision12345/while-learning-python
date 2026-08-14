# USES OF DEL KEY WORD IN OOPS ---------------------------------------------------->
# class Student :
#     def __init__(self,name):
#         self.name = name 

# s1 = Student("Harshal")
# del s1.name
# print(s1.name) 

# PUBLIC AND PRIVATE --------------------------------------------------------------->
# class Account :
#     def __init__(self,acc_no,__acc_pass) :
#         self.acc_no = acc_no
#         self.__acc_pass = __acc_pass # by using two underscore before acc_pass makwe it private

#     def reset_pass(self) :
#         print(self.__acc_pass)

# acc1 = Account("12345","abcde")
# print(acc1.acc_no)
# print(acc1.reset_pass())

# ------------------------------------------------------------------------------------------------------
# class person :
#     __name = "Harshal"

#     def __hello(self) : 
#         print("hello person !")

#     def welcome(self) :
#         self.__hello()

# p1 = person()

# print(p1.welcome())

# INHERITANCE CONCEPT ------------------------------------------------------------------------->
# class Car :
#     color = "Red"
#     @staticmethod
#     def start():
#         print("car started ..!")

#     @staticmethod
#     def stop() :
#         print("car stoped ..!")

# class Toyota_car(Car):
#     def __init__(self,name):
#         self.name = name

# car1 = Toyota_car("Mercedes")
# car2 = Toyota_car("Benzs")

# print(car1.name)
# print(car1.start())


# MULTI LEVEL INHERITANCE ----------------------------------------------------------------->
# class car :
#     color = "Red"
#     @staticmethod
#     def start():
#         print("car started ..!")

#     @staticmethod
#     def stop() :
#         print("car stoped ..!")

# class Toyota_car(car):
#     def __init__(self,brand):
#         self.brand = brand

# car1 = Toyota_car("Mercedes")
# car2 = Toyota_car("Benzs")

# class Fortuner(Toyota_car):
#     def __init__(self,type):
#         self.type = type

# car1 = Fortuner("Diesel")
# car1.start()

# MULTIPLE INHERITANCE ----------------------------------------------------------------------->
# class A :
#     varA = "welcome to class A"

# class B :
#     varB = "welcome to class B"

# class C(A,B) :
#     varC = "welcome to class C"

# c1 = C()
# print(c1.varC)
# print(c1.varB)
# print(c1.varA)

# CLASS METHODS ------------------------------------------------------------------------------->
# FIRST METHOD ----------------------->
# class person :
#     name = "anonymous"

#     def chaqngeName(self,name):
#         person.name = name 

# p1 = person()
# p1.chaqngeName("Hrashal")
# print(p1.name)
# print(person.name)

# SECOND METHOD ----------------------------->
# class person :
#     name = "anonymous"

#     def chaqngeName(self,name):
#         self.__class__.name = name

# p1 = person()
# p1.chaqngeName("Hrashal")
# print(p1.name)
# print(person.name)

# CLASS METHOD DECORATOR ----------------------------------------------------->
# class person :
#     name = "anonymous"

#     @classmethod
#     def changeName(cls,name):
#         cls.name = name
# p1 = person()
# p1.changeName("Hrashal")
# print(p1.name)
# print(person.name)

# PROPERTY DECORATOR ---------------------------------------------------------------->
# class Student :
#     def __init__(self,phy,chem,math):
#         self.phy = phy 
#         self.chem = chem 
#         self.math = math
        
#     @property
#     def percentage(self):
#         return str((self.phy+self.chem+self.math)/3) +"%"

# stu1 = Student(98,99,100)
# print(stu1.percentage)

# stu1.phy = 86
# print(stu1.percentage)


# POLYMORPHISM ----------------------------------------------------------------------------------------->
# AND USE OF DUNTER FUNCTION --------------------------------------------------->
# class Complex :
#     def __init__(self,real,img):
#         self.real = real 
#         self.img = img 

#     def showNum(self) :
#         print(self.real,"i +", self.img ,"j")

#     def __add__(self,num2):               #DUNTER FUNCTION 
#         newReal = self.real + num2.real
#         newImg = self.img + num2.img
#         return Complex(newReal,newImg)
    
#     def __sub__(self,num2):
#         newReal = self.real - num2.real
#         newImg = self.img - num2.img
#         return Complex(newReal,newImg)


# num1 = Complex(1,3)
# num1.showNum()

# num2 = Complex(4,2)
# num2.showNum()

# num3 = num1 + num2 
# num3.showNum()

# PRACTICE QUESTIONS ---------------------------------------------------------------------->
# DEFINE A CIRCLE CLASS TO CREATE A CIRCLE WITH RADIUS r USING THE CONSTRUCTOR . DEFINE AN AREA() METHOD OF THE CLASS WHICH CALCULATES THE AREA OF THE CIRCLE . DEFINE A perimeter() method of the class which allows you to calculate the perimeter of the circle ......
# class Circle :
#     def __init__(self,radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius **2
    
#     def perimeter(self):
#         return 2*3.14*self.radius

# c1 = Circle(21)
# print(c1.area())
# print(c1.perimeter()) 




