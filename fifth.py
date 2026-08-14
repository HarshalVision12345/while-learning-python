# WHILE LOOP USE IN PYTHON --------------------------------------------------------->>>>>>>>>>>>>>
# count = 1 
# while count <= 5 :
#     print("hello")
#     count += 1

# FOR LOOP USE IN PYTHON ----------------------------------------------------------->>>>>>>>>>>>>>>
# nums = [1,2,3,4,5]

# for val in nums :
#     print(val)

# --------------------------------------------
# veggies = ["potato" , "brinjal" , "ladyfinger" , "cucumber"]
# for veg in veggies:
#     print(veg)

# -----------------------------------------------------------------------------------------
# PRINT THE ELEMENTS OF THE FOLLOWING LIST USING A LOOP --------------------------------------------------->
# list = [1,4,9,16,25,36,49,64,81,100]
# for val in list :
#     print(val)
# --------------------------------------------------------------------------------------------
# SEARCH FOR A NUMBER X IN THE GIVEN TUPLE USING FOR LOOP ----------------------------------------------->
# tuple = (1,4,9,16,25,36,49,64,81,100)
# print("enter the searching number in the given tuple")
# s = int(input("the searching element is :-"))
# for el in tuple :
#     if(el == s):
#         print("The number you want is found")
#  ---------------------------------------------------------------------------------------------

# RANGE ----------------------------------------------------------------------------------------->

for el in range(10)  : # range(stop)
    print(el)

# for el in range(2,10)  : # range(start,stop)
#     print(el)    

# for el in range(0,10,2)  : # range(start,stop,step)
#     print(el) 


# ----------------------------------------------------------------------------------------------------
# PRACTICE QUESTION FOR RANGE USE ---------------------------------------------------------------------->
# PRINT THE NUMBERS FROM 1 TO 100---------------------------------------
# for i in range(101) :
#     print(i)

#PRINT NUMBER FROM 100 TO 1 --------------------------------------------->
# for i in range(100,0,-1) :
#     print(i)

#PRINT MULTIPLICATION TABLE BY USING RANGE -------------------------------------------------------------------->
# n = int(input("enter the number :-"))
# for i in range(1,11) :
#     print(n*i)

# WAP TO FIND THE SUM OF FIRST N NATURAL NUMBER. USING (WHILE LOOP)
# n = int(input("enter the number :- "))
# i = 0 
# sum = 0 
# while i <=n :
#     sum = sum + i 
#     i += 1
# print(sum)

#WAP TO FIND THE FACTORIAL OF FIRST N NATURAL NUMBERS . USING(FOR)
# n = 5
# fact = 1 
# for i in range(1,n+1):
#     fact*=i

# print("factorial = ",fact)