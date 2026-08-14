import pandas as pd 
from sklearn import datasets

iris = pd.read_csv("iris.csv")
# print(iris)

x = iris.iloc[:,0:4]
y = iris.iloc[:,-1]
# print(x)
# print(y)

from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=0)

from sklearn.svm import SVC
model = SVC(kernel="linear")
# model = SVC(kernel="rbf")
model.fit(x_train,y_train)

pred = model.predict(x_test)
print(pred)

score = model.score(x_test,y_test)
print(score)