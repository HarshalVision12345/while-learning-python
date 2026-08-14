# # 1. Medical Diagnosis: Diabetes Prediction
 
# import numpy as np 
# import pandas as pd 
# import matplotlib.pyplot as plt 
# import seaborn as sns 

# diabeties = pd.read_csv("diabetes.csv")
# # print(diabeties)


# # print(diabeties.isnull().sum())   ## use for finding missing values   

# x = diabeties[["Pregnancies","Glucose","BloodPressure","SkinThickness","Insulin","BMI","DiabetesPedigreeFunction","Age"]]
# y = diabeties["Outcome"]

# # print(x)
# # print(y)

# from sklearn.model_selection import train_test_split 
# X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=0)

# # print(len(X_train))
# # print(len(X_test))

# from sklearn.tree import DecisionTreeClassifier
# dtc = DecisionTreeClassifier(criterion="gini")
# dtc.fit(X_train,y_train)

# from sklearn.model_selection import cross_val_score
# mes = cross_val_score(dtc,x,y,scoring="neg_mean_squared_error",cv=10)
# # print(mes)

# pred = dtc.predict(X_test)

# score = dtc.score(X_test,y_test)
# # print(score)

# from sklearn import tree 
# tree.plot_tree(dtc)
# # plt.show()


