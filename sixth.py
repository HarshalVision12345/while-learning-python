#FUNCTIONS ------------------------------------------------------------------------>
# FUNCTION FOR ADDITION OF TWO NUMBERS -------------------------------------------->
# def calc_sum(a,b):
#     sum = a+b
#     print(sum)
#     return sum

# calc_sum(3,5)
# calc_sum(4,2)

#FUNCTION FOR CALCULATION OF AVERAGE OF THREE NUMBERS ---------------------------------------------------->

# def calc_avg(a,b,c):
#     avg = (a+b+c)/3
#     print(avg)
#     return avg 

# calc_avg(1,2,4)

# -----------------------------------------------------------------------------------------------------------------------------------------------------
# WAF TO PRINT THE LENGTH OF A LIST(LIST IS THE PARAMETER)---------------------------------------------------
# cities = ["delhi","gurgoan","raipur","hyderabad","noida","bengaluru"]
# heroies = ["thor","Iron man","saktiman","captain america"]

# def print_len(list):
#     print(len(list))

# print_len(cities)
# print_len(heroies)

#WAF TO PRINT THE ELEMENTS OF A LIST IN A SINGLE LINE .(list is the parameter)
cities = ["delhi","gurgoan","raipur","hyderabad","noida","bengaluru"]
heroies = ["thor","Iron man","saktiman","captain america"]

def print_list(list):
    for item in list :
        print(item ,end="\n ")

print_list(heroies)
print_list(cities)


# WAF TO FIND THE FACTORIAL OF n.(n is the parameter)---------------------------------------------->
# def calc_fact(n):
#     fact = 1 
#     for i in range(1,n+1):
#         fact *= i
#     print(fact)
#     return fact
    
# calc_fact(5)
# calc_fact(4)

#WAF TO CONVERT USD TO INR -------------------------------------------------------------------------->
# def converter(usd_val):
#     inr_val = usd_val*83
#     print(usd_val,"USD=",inr_val,"INR")

# converter(5)

# -------------------------------------------------------------------------------------------------------------->
# PRACTICE QUESTION -------------------------------------------------------------->
# def find_even_odd(n):
#     if(n%2==0):
#         print("The number is even")
#     if(n%2!=0):
#         print("The number is odd")

# find_even_odd(4)
# find_even_odd(9)

# RECURSION ----------------------------------------------------------------------------->
# PRINT n TO 1 BACKWARD ----------------------------------------------------------------->
# def show(n):
#     if(n==0):
#         return 0
#     print(n)
#     show(n-1)

# show(5)

#FIND THE FACTORIAL -------------------------------------------------------------------------->
# def fact(n):
#     if(n==1 & n==0) :
#         return 1
#     else :
#         factorial =  n * fact(n-1)
#         return factorial
# print(fact(5))


#WRITE A RECURSSIVE FUNCTION TO CALCULATE THE SUM OF FIRST n NATURAL NUMBERS --------------------------->
# def calc_sum(n):
#     if(n==0):
#         return 0
#     else:
#         return n + calc_sum(n-1)
    
# print (calc_sum(5))


# WRITE A RECURSSIVE FUNCTION TO PRINT ALL ELEMENT IN A LIST -------------------------------------------->

# def print_list(list,idx):
#     if(idx == len(list)):
#         return 
#     print(list[idx])
#     print_list(list,idx+1)

# fruits = ["mango", "banana", "lichi" , "guava" , "apple"]

# print_list(fruits,0)