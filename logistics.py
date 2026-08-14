# LOGISTICS REGRESSION (BINARY CALLIFICATION)

# import numpy as np 
# import pandas as pd 
# import matplotlib.pyplot as plt
# import seaborn as sns 

# insurance = pd.read_csv("term_insurance.csv")
# # print(insurance)

# insurance["Bought_Insurance"].replace({"no":0,"yes":1},inplace=True)

# # print(insurance)
# plt.scatter(x="Age",y="Bought_Insurance",data=insurance)
# # plt.show()

# from sklearn.model_selection import train_test_split 
# X_train,X_test,Y_train,Y_test = train_test_split(insurance[["Age"]],insurance["Bought_Insurance"],test_size=0.2,random_state=0)
# # print(len(X_train))
# # print(len(Y_train))
# # print(X_test)


# from sklearn.linear_model import LogisticRegression
# lr = LogisticRegression()
# lr.fit(X_train,Y_train)

# pred = lr.predict(X_test)
# # print(pred)

# -----------------------------------------------------------------------------------------------------
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
from sklearn import datasets

iris = pd.read_csv("iris.csv")
# print(iris)

# print(iris["species"].unique)
# print(iris.isnull().sum())

iris = iris[iris["species"] != "setosa"]
# print(iris.head())

iris["species"] = iris["species"].replace({"versicolor": 0, "virginica": 1})
# print(iris.head())

# SPLIT THE DATASET INTO INDEPENDENT AND DEPENDENT :--------------------------
x = iris.iloc[:,:-1]
y = iris.iloc[:,-1]
# print(x)

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=0)

from sklearn.linear_model import LogisticRegression
classifier = LogisticRegression()

