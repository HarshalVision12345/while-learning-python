import numpy as np 
import pandas as pd 

dataset = pd.read_csv("Social_Network_Ads.csv")
# print(dataset)

x = dataset.iloc[:,[1,2,3]].values
# print(x)
y = dataset.iloc[:,-1].values
# print(y)

from sklearn.preprocessing import LabelEncoder
le  = LabelEncoder()
x = le.fit_transform(x[:,0])
# print(x)

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.3,random_state=0)

from sklearn.naive_bayes import GaussianNB
model = GaussianNB()
model.fit(X_train,y_train)

pred = model.predict(X_test)
# print(pred)

score = model.score(X_test,y_test)
print(score)