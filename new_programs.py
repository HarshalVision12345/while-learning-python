# countdown timer program ---------------------------------------------
# import time
# your_time = int(input("enter the time in sec"))
# for i in range(0,your_time):
#     print(i)
#     time.sleep(1)

# print("Time's UP..!")


# In reverse order -----------------------------------------------------
# import time
# your_time = int(input("enter the time in sec"))
# for i in range(your_time,0,-1):
#     seconds = i % 60
#     minutes = int(i/60) % 60
#     hours = int (i/3600)
#     print(f"{hours : 02}:{minutes : 02}:{seconds :02}")
#     time.sleep(1)

# print("Time's UP..!")

# SHOPPING CART PROGRAM ------------------------------------------------
# foods = []
# prices = []
# total = 0

# while True :
#     food = input("Enter the food or (q --> quite)")
#     if (food.lower() == 'q'):
#         break 
#     else :
#         price = float(input(f"enter the amount of {food} : $"))
#         foods.append(food)
#         prices.append(price)

# print("---------------------------------YOUR CART------------------------------------")

# for food in foods :
#     print(food,end=" ")

# for price in prices :
#     total += price 
# print()
# print(f"YOUR TOTAL BILL IS :- ${total}")

import random
n = 