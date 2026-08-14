# LOGISTICS REGRESSION (MULTIPLE CLLASIFICATION)

import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
from sklearn import datasets 

datasets  = pd.read_csv(r'https://gist.githubusercontent.com/curran/a08a1080b88344b0c8a7/raw/iris.csv')
# print(datasets)

# print(datasets["species"].unique())
datasets["species"].replace({'setosa':1, 'versicolor':2, 'virginica':3},inplace=True)
# print(datasets)

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(datasets[["sepal_length" , "sepal_width" , "petal_length" , "petal_width" ]],datasets["species"],test_size=0.2,)

# print(len(X_train))
# print(len(X_test))

from sklearn.linear_model import LogisticRegression
lr = LogisticRegression()
lr.fit(X_train,y_train)

pred = lr.predict(X_test)
# print(pred)

sns.pairplot(datasets[["sepal_length" , "sepal_width" , "petal_length" , "petal_width","species"]],hue='species')
plt.show()


print(lr.score(X_test,y_test))
from sklearn.metrics import r2_score
r2 = r2_score(pred,y_test)
print(r2)

