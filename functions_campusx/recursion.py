# def mult(a,b):
#     if b == 1:
#         return a
#     else :
#         return a+mult(a,b-1)
    
# print(mult(4,5))
# print(mult(4,5))
# print(mult(4,1))

# WAR TO PRINT FACTORIAL ------------------------>
# def print_fact(num):
#     if (num == 0 or num == 1):
#         return 1
#     else:
#         return print_fact(num-1)*num
    
# print(print_fact(5))

# WAR TO FIND PALINDROME --------------------->
# def palindrome(text):
#     if len(text) == 1 :
#         print("Its a plaindrome")
#     else:
#         if (text[0] == text[-1]):
#             return palindrome(text[1:-1])
#         else:
#             print("Not a palindrome")

# palindrome("MadaM")
# palindrome("H")
# palindrome("Hello")

# WAP TO WRITE A FIBINACCI SERIES ---------------------->(NOT CORRECT CODE FOR EVERY TIME)
# import time
# def fibo(num):
#     if num == 0 or num == 1 :
#         return 1
#     else :
#         return fibo(num-1)+fibo(num-2)
# start = time.time()
# print(fibo(12))
# print(time.time()-start)

# WAP TO WRITE A FIBINACCI SERIES ---------------------->(WE CAN USE IT EVERY TIME)
# import time
# def memo(m,d):
#     if m in d :
#         return d[m]
#     else :
#         d[m] = memo(m-1,d) + memo(m-2,d)
#         return d[m]

# d = {0:1,1:1}
# start = time.time()
# print(memo(500,d))
# print(time.time()-start)