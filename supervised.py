# train and test ----------------------->

# import numpy as np 
# import pandas as pd 

# df = pd.read_csv("term_insurance.csv")

# # print(df)

# x = df["age"]
# y = df["premium"]
# # print(x)
# # print(y)

# from sklearn.model_selection import train_test_split
# x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=0.2,random_state=0)

# # print(x_train)
# # print(x_test)
# # print(y_train)
# # print(y_test)

# linear regression  -----> Linear regression is one of the simplest and most widely used algorithms in machine learning and statistics. It models the relationship between a dependent variable (target) and one or more independent variables (features) by fitting a straight line through the data.

# import pandas as pd 
# import numpy as np 
# import matplotlib.pyplot as plt
# from sklearn import datasets 

# iris = datasets.load_iris()
# # print(iris)

# df = pd.DataFrame(data=iris.data, columns=iris.feature_names)#- data=iris.data: This grabs the main numerical data of the dataset—each row represents a flower sample, and each column is a measurement like petal length, sepal width, etc.

# #[columns=iris.feature_names]-----> - This assigns names to the columns in the DataFrame using the dataset’s feature names (like "sepal length (cm)", "petal width (cm)", etc.). Without this, the columns would be just numbers (0, 1, 2…), which isn’t very readable or useful for analysis.

# # print(df)

# # INDEPENDENT AND DEPENDENT FEATURES ----->
# x = iris.data
# y = iris.target
# # print(x)
# # print(y)

# # TRAIN TEST SPLIT ---------->
# from sklearn.model_selection import train_test_split
# x_train , x_test , y_train ,y_test = train_test_split(x,y,test_size=0.3,random_state=0)

# # # Standarlizing the dataset ----------->
# from sklearn.preprocessing import StandardScaler
# scaler = StandardScaler()
# x_train = scaler.fit_transform(x_train)
# # print(x_train)
# x_test = scaler.transform(x_test)

# from sklearn.linear_model import LinearRegression
# regression = LinearRegression()
# regression.fit(x_train,y_train)

# ## Cross validation --------->
# # Cross-validation is like giving your machine learning model a mini exam before the final test.
# # Think of it like practicing with different sets of questions before the real exam—you get a more reliable idea of how ready you are.

# from sklearn.model_selection import cross_val_score
# mes = cross_val_score(regression,x,y,scoring="neg_mean_squared_error",cv=10)
# # print(mes)
# np.mean(mes)

# ## prediction ----------->
# reg_pred = regression.predict(x_test)

# #print(reg_pred)
# import seaborn as sns 
# sns.displot(reg_pred-y_test,kind="kde")
# # plt.show()

# from sklearn.metrics import r2_score 

# score = r2_score(reg_pred,y_test)
# print(score)

## LINEAR REGRESSION IN MULTIVARAIBLE ----------------------------->
# we will find out the premium whose age is 27 height is 168 and weight is 60 whose age is 60 height si 149and weigth is 80 
import pandas as pd 
from sklearn import linear_model

data = pd.read_csv("insurance.csv")
# print(data)

mean = data.height.mean()
data.height = data.height.fillna(mean)

# print(data)

regression = linear_model.LinearRegression()
regression.fit(data[["age","height","weight"]],data["premium"])
print(regression.coef_)
print(regression.intercept_)

pred_1 = regression.predict([[27,168,60]])
print(pred_1)
pred_2 = regression.predict([[60,149,80]])
print(pred_2)