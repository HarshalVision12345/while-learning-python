# import numpy as np 
# import pandas as pd 
# import matplotlib.pyplot as plt 
# import seaborn as sns 
# from sklearn import datasets

# iris = datasets.load_iris()
# # print(iris)

# df = pd.DataFrame(data=iris.data , columns=iris.feature_names)
# # print(df)

# x = iris.data
# y = iris.target

# # print(x)
# # print(y)

# from sklearn.model_selection import train_test_split
# X_train, X_test, y_train, y_test  = train_test_split(x,y,test_size=0.3,random_state=0)

# from sklearn.linear_model import LinearRegression
# regression = LinearRegression()
# regression.fit(X_train,y_train)

# from sklearn.model_selection import cross_val_score
# mse = cross_val_score(regression,x,y,scoring="neg_mean_squared_error",cv=10)
# # print(mse)
# mean = np.mean(mse)
# # print(mean)
# # prediction :------------------------------------
# pred = regression.predict(X_test)
# print(pred)

# sns.displot(pred-y_test,kind="kde")
# plt.show()

# from sklearn.metrics import r2_score
# score = r2_score(pred,y_test)
# print(score)

# ----------------------------------------------------------------------------------------------------
