# class Phone :
#     def make_call(self) :
#         print("making calling")
    
#     def play_game(self) :
#         print("playing game")

# p1 = Phone()
# p1.make_call()
# p1.play_game()

# ADDING PARAMETER TO THE CLASS ------------------------------------------------
# class Phone():
#     def set_color(self,color):
#         self.color = color
    
#     def set_cost(self,cost):
#         self.cost = cost 

#     def show_color(self):
#         return self.color
    
#     def show_cost(self):
#         return self.cost
    
#     def make_call(self):
#         print("making call")
#     def play_game(self):
#         print("playing game")

# p = Phone()
# p.set_color("blue")
# p.set_cost(1000)
# print(p.show_color())

# CREATING A CLASS WITH CONSTRUCTOR --------------------------------------------------------------
# class Employee :
#     def __init__(self,name,age,salary,gender):
#         self.name = name 
#         self.age = age
#         self.salary = salary 
#         self.gender = gender
#     def employee_details(self):
#         print("Name of employee is :",self.name)
#         print("Age of employee is:",self.age)
#         print("Salary of employee is :",self.salary)
#         print("Gender of employee is :",self.gender)

# p1 = Employee("Harshal",18,10000000000000000000000,"male")
# print(p1.employee_details())

# INHERITANCE EXAMPLE -----------------------------------------------------------------------------
# PARENT CLASS --------------------------->
# class Vehicle:
#     def __init__(self,mileage,cost):
#         self.mileage = mileage
#         self.cost = cost 

#     def show_details(self):
#         print("Hi I am vehicle")
#         print("Mileage of vehicle is :",self.mileage)
#         print("Cost of vehicle is :",self.cost)
# # v1 = Vehicle(400,600)
# # v1.show_details()

# # CHILD CLASS ---------------------------->
# class Car(Vehicle):
#     def show_car(self):
#         print("I am Car")
# c1 = Car(130,500)
# c1.show_details()
# c1.show_car()


# MUTIPLE INHERITANCE -----------------------------------------------------------------------
# class Parent1() :
#     def assign_str1(self,str1):
#         self.str1 = str1

#     def show_str_one(self):
#         return self.str1
    
# class Parent2():
#     def assign_str2(self,str2):
#         self.str2 = str2 

#     def show_str_two(self):
#         return self.str2
    
# class Derived(Parent1,Parent2):
#     def assign_str3(self,str3):
#         self.str3 = str3

#     def show_str_three(self):
#         return self.str3
    

# c1 = Derived()
# c1.assign_str1("one")
# c1.assign_str2("two")
# c1.assign_str3("three")

# print(c1.show_str_one())
# print(c1.show_str_two())
# print(c1.show_str_three())

# ARRAY IN PYTHON --------------------------------------------------------------------------->
# num = int(input("enter the number of elements :"))
# arr = [] 
# print("enter",num,"elements",end=" ")
# for i in range(num):
#     element = input()
#     arr.append(element)
# print("the elements of the array are :")
# for i in range(num):
#     print(arr[i],end = " ")

# 2-D ARRAY ----------------------------------------------------------------------------->
# r_num = int(input("enter the number of rows :"))
# c_num = int(input("enter the number of coloums :"))
# arr = [[0 for col in range(c_num)]for row in range(r_num)]

# for row in range(r_num):
#     for col in range(c_num):
#         arr[row][col] = row*col 

# print(arr)

# SORTING OF ARRAY ----------------------------------------------------------------------------->
# arr = [2,5,6,3,1,9]
# print("The array is :")
# for i in range(0,len(arr)):
#     print(arr[i],end = " ")
# for i in range(0,len(arr)):
#     for j in range(i+1,len(arr)):
#         if(arr[i] > arr[j]):
#             arr[i],arr[j] = arr[j],arr[i]
# print("The sorted array is :")
# for i in range(0,len(arr)):
#     print(arr[i],end = " ")

