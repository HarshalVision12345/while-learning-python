# # # # linear regression  -----> Linear regression is one of the simplest and most widely used algorithms in machine learning and statistics. It models the relationship between a dependent variable (target) and one or more independent variables (features) by fitting a straight line through the data.

# import pandas as pd 
# import numpy as np 
# import matplotlib.pyplot as plt
# from sklearn import datasets 

# iris = datasets.load_iris()
# print(iris)

# df = pd.DataFrame(data=iris.data, columns=iris.feature_names)#- data=iris.data: This grabs the main numerical data of the dataset—each row represents a flower sample, and each column is a measurement like petal length, sepal width, etc.

# # #[columns=iris.feature_names]-----> - This assigns names to the columns in the DataFrame using the dataset’s feature names (like "sepal length (cm)", "petal width (cm)", etc.). Without this, the columns would be just numbers (0, 1, 2…), which isn’t very readable or useful for analysis.

# # # print(df)

# # # INDEPENDENT AND DEPENDENT FEATURES ----->
# x = iris.data
# y = iris.target
# print(x)
# print(y)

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
# plt.show()

# from sklearn.metrics import r2_score 

# score = r2_score(reg_pred,y_test)
# print(score)

# # PROJECT 2 ------------------------------------------------------->

# # #importing libraries 
# # import numpy as np 
# # import pandas as pd 
# # import matplotlib.pyplot as plt 
# # import seaborn as sns
# # from sklearn import datasets 

# # ## taking data from the sklearn library ---->
# # diabetes = datasets.load_diabetes()
# # ## print(data)

# # ## converting data in to data frame ------>
# # df = pd.DataFrame(data=diabetes.data , columns= diabetes.feature_names )
# # # print(df)

# # ## taking dependent and independent varaibles --------->
# # x = diabetes.data 
# # y =diabetes.target

# # # print(x)
# # # print(y)

# # ## train test and spilt --------->
# # from sklearn.model_selection import train_test_split 
# # x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=0.3,random_state=0)
# # # print(x_train)

# # ## standarlization ---------->
# # from sklearn.preprocessing import StandardScaler 
# # scaler = StandardScaler() 
# # x_train = scaler.fit_transform(x_train)
# # x_test = scaler.transform(x_test)
# # # print(x_test)

# ## linear regression ---------->
# # from sklearn.linear_model import LinearRegression
# # regression = LinearRegression()
# # regression.fit(x_train,y_train)

# # ## cross validation --------------->
# # from sklearn.model_selection import cross_val_score
# # mes = cross_val_score(regression , x , y , scoring = "neg_mean_squared_error",cv = 15 )
# # # print(mes)
# # np.mean(mes)

# # ## prediction ---------->
# # reg_pred = regression.predict(x_test)
# # # print(reg_pred)

# # sns.displot(reg_pred-y_test,kind="kde")
# # # plt.show()

# # from sklearn.metrics import r2_score 
# # r2 = r2_score(reg_pred,y_test)
# # print(r2)

# # project 3 --------------------->

# # import necessary libraries ----------->
# # import numpy as np 
# # import pandas as pd  
# # import matplotlib.pyplot as plt
# # import seaborn as sns 
# # from sklearn import datasets 

# # cancer  = datasets.load_breast_cancer()
# # # print(cancer)

# # df = pd.DataFrame(data=cancer.data , columns= cancer.feature_names)
# # # print(df)

# # x = cancer.data
# # y = cancer.target
# # # print(x)
# # # print(y)

# # from sklearn.model_selection import train_test_split
# # x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=0.3,random_state=0)


# # from sklearn.preprocessing import StandardScaler
# # scaler = StandardScaler()
# # scaler.fit_transform(x_train)
# # scaler.transform(x_test)

# # from sklearn.linear_model import LinearRegression 
# # regression = LinearRegression()
# # regression.fit(x_train,y_train)

# # from sklearn.model_selection import cross_val_score
# # mes = cross_val_score(regression,x,y,scoring="neg_mean_squared_error",cv=10)
# # # print(mes)
# # # print(np.mean(mes))

# # reg_pred = regression.predict(x_test)
# # # print(reg_pred)

# # sns.displot(reg_pred-y_test,kind="kde")
# # plt.show()

# # from sklearn.metrics import r2_score
# # r2 = r2_score(reg_pred,y_test)
# # print(r2)


# # ## LINEAR REGRESSION MULTIPLE VARIABLE PRACTICE ------------------------------------------->

# # import numpy as np 
# # import pandas as pd 
# # import matplotlib.pyplot as plt  
# # import seaborn as sns 

# # start = pd.read_csv("startup.csv")
# # # print(data)

# # # print(start.isnull().sum()) 
# # df_numeric = start.drop("State",axis=1)
# # print(df_numeric.head())

# # x = start[["R&D Spend","Administration","Marketing Spend"]]
# # y = start["Profit"]

# # from sklearn.model_selection import train_test_split
# # x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=0)


# # from sklearn.linear_model import LinearRegression
# # regression = LinearRegression()
# # regression.fit(x_train,y_train)

# # from sklearn.model_selection import cross_val_score
# # mes = cross_val_score(regression,x,y,scoring="neg_mean_squared_error",cv=10)
# # # print(mes)

# # x_pred = regression.predict(x_test)
# # sns.displot(x_pred-y_test,kind="kde")
# # plt.show()

# # from sklearn.metrics import r2_score 
# # r2 = r2_score(x_pred,y_test)
# # print(r2)



# app.py
import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

st.title("Iris Regression Model")
st.write("This app trains a Linear Regression model on the Iris dataset.")

# Load data
iris = datasets.load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
x = iris.data
y = iris.target

# Train-test split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=0)

# Standardize
scaler = StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)

# Train model
regression = LinearRegression()
regression.fit(x_train, y_train)

# Cross-validation
mes = cross_val_score(regression, x, y, scoring="neg_mean_squared_error", cv=10)
st.write(f"Mean Squared Error (CV): {-np.mean(mes):.2f}")

# Prediction
reg_pred = regression.predict(x_test)
score = r2_score(y_test, reg_pred)
st.write(f"R² Score: {score:.2f}")

# Plot
st.subheader("Prediction Error Distribution")
fig = sns.displot(reg_pred - y_test, kind="kde")
st.pyplot(fig)