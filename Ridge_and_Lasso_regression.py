import numpy as np 
import pandas as pd  
import matplotlib.pyplot as plt 
import seaborn as sns 

iris = pd.read_csv("iris.csv")
# print(iris)
# print(list(iris["species"]))

iris["species"] = iris["species"].replace({"setosa":0,"versicolor":1,"virginica":2})
# print(iris)

x = iris.iloc[:,:-1]
y = iris.iloc[:,-1]

# print(x)
# print(y)

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)

from sklearn.linear_model import LinearRegression
regression = LinearRegression()
regression.fit(X_train,y_train)

from sklearn.model_selection import cross_val_score
mse = cross_val_score(regression,x,y,scoring="neg_mean_squared_error",cv=10)
# print(mse)
# print(np.mean(mse))

reg_pred = regression.predict(X_test)
# print(reg_pred)

# sns.displot(reg_pred-y_test,kind="kde")
# sns.displot(reg_pred-y_test,kind="ecdf")
sns.displot(reg_pred-y_test,kind="hist")
# plt.show()

from sklearn.metrics import r2_score
score = r2_score(y_test,reg_pred)
# print(score)

# NOW WE WILL USE RIDGE REGRESSION ----------------------------->We use ridge regression to solve the problem of overfitting 

from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV

ridge_regressor = Ridge()

parameter = {'alpha':[1,2,4,5,6,7,8,9,10,3,20,30,40,50,60,70,80,90,100]}
ridgecv = GridSearchCV(ridge_regressor,parameter,scoring="neg_mean_squared_error",cv=15)
ridgecv.fit(X_train,y_train)

print(ridgecv.best_params_)
print(ridgecv.best_score_)

ridge_pred = ridgecv.predict(X_test)
# print(ridge_pred)

sns.displot(ridge_pred-y_test,kind="kde")
# plt.show()

ridge_score = r2_score(y_test,ridge_pred)
# print(ridge_score)

# NOW WE WILL USE LASSO REGRESSION ------------------------------->
from sklearn.linear_model import Lasso
from sklearn.model_selection import GridSearchCV
lasso_regressor = Lasso()

parameter = {"alpha":[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100]}
lassocv = GridSearchCV(lasso_regressor,parameter,scoring="neg_mean_squared_error",cv=10)
lassocv.fit(X_test,y_test)

# print(lassocv.best_params_)
# print(lassocv.best_score_)


lasso_pred = lassocv.predict(X_test)
# print(lasso_pred)

sns.displot(lasso_pred-y_test,kind="kde")
plt.show()


