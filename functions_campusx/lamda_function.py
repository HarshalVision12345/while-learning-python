# LAMBDA FUNCTION --------------------------------->
x = lambda x : x**2
# print(x(7))

# DIFFERENCE BETWEEN LAMBDA FUNCTION AND NORMAL FUNCTION -------------------->
# 1. lambda has no return value 
# print(type(x)) #<class 'function'>
# 2.one line code only 
# 3.not used for code reusability
# 4. lambda function has no name 


# WHY WE USE LAMBDA FUNCTION ----------------------------->
# ---> along with higher order function 

# WAF TO FIND THE FIRST CHARACTER OF STRING IS (A) OR NOT ---------->

# b = lambda x : x[0]=='a'
# print(b('apple'))#True
# print(b("guava"))#False

# z = lambda x : "Even" if x%2 == 0 else "Odd"
# print(z(46284289))

# HIGHER ORDER FUNCTION ------------------------->
# l = [11,21,34,56,87,99,100]

# def calc_sum(func,l):
#     result = 0 

#     for i in l:
#         if func(i):
#             result = result+i
#     return result
# x = lambda x : x%2 ==0 
# y = lambda x : x%2 != 0 
# z = lambda x : x%3 == 0

# print(calc_sum(x,l))
# print(calc_sum(y,l))
# print(calc_sum(z,l))

# MAP FUNCTION IN PYTHON ------------->
# L = [1,2,3,4,5,6,7,8,9,10]
# Map = map(lambda x:x**2,L) #<map object at 0x0000015988F94880>
# print(Map)
# for  see the above in list we have to write list before it 
# print(list(Map)) #[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# print(list(Map(lambda x : x%2 == 0,L)))


# FILTER FUNCTION IN PYTHON -------------------->
# l = [1,2,3,4,5,6,7]
# print(filter(lambda x:x>4,l)) #<filter object at 0x0000015193FEBC40>
# print(list(filter(lambda x:x>4,l))) #[5, 6, 7]

# fruits = ["Mango","Guava","Apple","Banana","Dragon fruit"]
# print(list(filter(lambda fruit:"e" in fruit,fruits))) #['Apple']
# print(list(filter(lambda fruit:"o" in fruit,fruits))) #['Mango', 'Dragon fruit']
# print(list(filter(lambda fruit:"g" in fruit,fruits))) #['Mango', 'Dragon fruit']


# REDUCE FUNCTION IN PYTHON -------------------------------->
import functools
l = [1,2,3,4,5,6,7]

print(functools.reduce(lambda x,y:x+y,l))