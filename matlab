# import numpy as np 
# from matplotlib import pyplot as plt

# x = np.arange(1,11)
# print(x)
# y = x*2
# print(y)

# plt.plot(x,y)
# plt.title("LINE PLOT")
# plt.xlabel("x-label")
# plt.ylabel("y-label")
# plt.show()

# CHANGING COLOR AND TYPE OF LINE AND WIDTH ------------------------------------------------------->
# plt.plot(x,y,color="red",linestyle=":",linewidth=2)
# plt.title("LINE PLOT")
# plt.xlabel("x-label")
# plt.ylabel("y-label")
# plt.show()

# TWO LINE GRAPH ---------------------------------------------------------->
# x = np.arange(1,11)
# y1=2*x
# y2 = 3*x
# plt.plot(x,y1,color="r",linestyle=":",linewidth=2)
# plt.plot(x,y2,color="g",linestyle="-",linewidth=3)
# plt.title("LINE PLOT")
# plt.xlabel("x-label")
# plt.ylabel("y-label")
# plt.grid(True)
# plt.show()

# ADDING SUB-PLOT---------------------------------------------------------->(TWO COL AND ONE ROW)
# x = np.arange(1,11)
# y1=2*x
# y2 = 3*x

# plt.subplot(1,2,1)
# plt.plot(x,y1,color="r")
# plt.grid(True)

# plt.subplot(1,2,2)
# plt.plot(x,y2,color="b")

# plt.title("LINE PLOT")
# plt.xlabel("x-axis")
# plt.ylabel("y-label")
# plt.grid(True)
# plt.show()



# ADDING SUB-PLOT---------------------------------------------------------->(TWO ROW AND ONE COL)
# x = np.arange(1,11)
# y1=2*x
# y2 = 3*x

# plt.subplot(2,1,1)
# plt.plot(x,y1,color="r")
# plt.grid(True)

# plt.subplot(2,1,2)
# plt.plot(x,y2,color="b")

# plt.title("LINE PLOT")
# plt.xlabel("x-axis")
# plt.ylabel("y-label")
# plt.grid(True)
# plt.show()

# BAR PLOT-------------------------------------------------------------------------------->(vertical plot)
# student = {"BOB":80,"MAD":90,"CAD":50}
# names = list(student.keys())
# marks = list(student.values())

# plt.bar(names,marks)
# plt.title("BAR PLOT")
# plt.xlabel("x-label")
# plt.ylabel("y-label")
# plt.grid(True)
# plt.show()

# BAR PLOT-------------------------------------------------------------------------------->(horizontal plot)
# student = {"BOB":80,"MAD":90,"CAD":50}
# names = list(student.keys())
# marks = list(student.values())

# plt.barh(names,marks,color="red")
# plt.title("BAR PLOT")
# plt.xlabel("x-label")
# plt.ylabel("y-label")
# plt.grid(True)
# plt.show()

# SCATTER PLOT -------------------------------------------------------------->
# x = [10,20,30,40,50,60,70,80,90]
# a = [8,4,0,3,1,6,9,5,2]

# plt.scatter(x,a)
# plt.grid(True)
# plt.show()

# # SCATTER PLOT -------------------------------------------------------------->(changing color ,size ,marker)
# x = [10,20,30,40,50,60,70,80,90]
# a = [8,4,0,3,1,6,9,5,2]

# plt.scatter(x,a,marker ="*",s=100,c="r")
# plt.grid(True)
# plt.show()

# SCATTER PLOT -------------------------------------------------------------->(ADDING TWO MARKERS IN SAME PLOT)
# x = [10,20,30,40,50,60,70,80,90]
# a = [8,4,0,3,1,6,9,5,2]
# b = [2,5,3,7,9,6,4,3,3]

# plt.scatter(x,a,marker ="*",s=100,c="r")
# plt.scatter(x,b,c="b",s=50)
# plt.grid(True)
# plt.show()


# SCATTER PLOT -------------------------------------------------------------->(ADDING SUB-PLOT)
# x = [10,20,30,40,50,60,70,80,90]
# a = [8,4,0,3,1,6,9,5,2]
# b = [2,5,3,7,9,6,4,3,3]
# plt.subplot(1,2,1)
# plt.scatter(x,a,marker ="*",s=100,c="r")
# plt.subplot(1,2,2)
# plt.scatter(x,b,c="b",s=50)
# plt.grid(True)
# plt.show()

# PLOTING HISTOGRAM ------------------------------------------------------------------>
# l1 = {1,2,3,2,2,2,5,6,7,8,6,7,5}
# plt.hist(l1,bins=6)
# plt.show()

# BOX PLOT-------------------------------------------------------------------------------->
# l1 = [1,2,3,4,5,6,7,8,9]
# l2 = [3,4,5,4,7,5]
# l3 = [9,6,7,5,8]

# data = list([l1,l2,l3])
# plt.boxplot(data)
# plt.show()

# VIOIN PLOT METHOD ----------------------------------------------------------------------->
# l1 = [1,2,3,4,5,6,7,8,9]
# l2 = [3,4,5,4,7,5]
# l3 = [9,6,7,5,8]

# data = list([l1,l2,l3])
# plt.violinplot(data,showmedians = True)
# plt.show()

# # PIE - CHAT -------------------------------------------------------------->
# fruit = ["Mango","Banana","Guava","Grapes","Apple"]
# quantity = [50,76,34,87,45]

# plt.pie(quantity,labels=fruit)
# plt.show()


# PIE - CHAT -------------------------------------------------------------->(CHANGING AESTHETICS)
# fruit = ["Mango","Banana","Guava","Grapes","Apple"]
# quantity = [50,76,34,87,45]

# plt.pie(quantity,labels = fruit ,autopct = '%0.1f%%',colors=["yellow","blue","red","green","orange"])
# plt.show()

# DOUGHNUT- CHAT --------------------------------------------------------------------------------->
# fruit = ["Mango","Banana","Guava","Grapes","Apple"]
# quantity = [50,76,34,87,45]

# plt.pie(quantity,labels = fruit ,radius = 1)
# plt.pie([1],colors=['w'],radius=0.5)
# plt.show()

