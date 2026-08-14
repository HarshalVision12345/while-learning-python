# DIABETIES PROBLEM -------------------------------------------------->
# import numpy as np 
# import matplotlib.pyplot as plt 
# from sklearn import datasets , linear_model
# from sklearn.metrics import mean_squared_error

# diabeties = datasets.load_diabetes() 
# # print(diabeties.keys())
# # print(diabeties.DESCR)

# diabeties_X = diabeties.data[ : , np.newaxis , 2 ]

# diabeties_X_train = diabeties.data[-30:]
# diabeties_X_test = diabeties.data[:-30]

# diabeties_Y_train = diabeties.target[-30:]
# diabeties_Y_test = diabeties.target[:-30]

# model = linear_model.LinearRegression()

# model.fit(diabeties_X_train,diabeties_Y_train)
# diabeties_Y_predicted = model.predict(diabeties_X_test)

# print("Mean Square Error is :- ",mean_squared_error(diabeties_Y_test,diabeties_Y_predicted))
# print("Weight :-",model.coef_)
# print("Intercept :- ",model.intercept_)

# plt.scatter(diabeties_X_test,diabeties_Y_test)
# plt.plot(diabeties_X_test,diabeties_Y_predicted)
# plt.show()
# -------------------------------------------------------------------------------------------------
# data for breast cancer ------------------------------------------>
import numpy as np 
import matplotlib.pyplot as plt 
from sklearn import datasets , linear_model
from sklearn.metrics import mean_squared_error 

breast = datasets.load_breast_cancer()

# print(breast.keys())

breast_X = breast.data[: , np.newaxis , 2]
breast_X_train = breast_X[:-30]
breast_X_test = breast_X[-20:]

breast_Y_train = breast.target[:-30]
breast_Y_test = breast.target[-20:]

model = linear_model.LinearRegression() 
model.fit(breast_X_train,breast_Y_train)

breast_Y_predict = model.predict(breast_X_test)

print("Mean square error is :-",mean_squared_error(breast_Y_test,breast_Y_predict))
print("Weight :-",model.coef_)
print("Intercept :-",model.intercept_)

plt.scatter(breast_X_test,breast_Y_test)
plt.plot(breast_X_test,breast_Y_predict)
plt.show()