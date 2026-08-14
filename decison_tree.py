import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 

data = pd.read_csv("PlayTennis.csv")

# print(data)

from sklearn.preprocessing import LabelEncoder

Outlook = LabelEncoder()
Temperature = LabelEncoder()
Humidity  = LabelEncoder()
Wind = LabelEncoder()
Play = LabelEncoder()

data["Outlook"] = Outlook.fit_transform(data["Outlook"])
data["Temperature"] = Temperature.fit_transform(data["Temperature"])
data["Humidity"] = Humidity.fit_transform(data["Humidity"])
data["Wind"] = Wind.fit_transform(data["Wind"])
data["Play"] = Play.fit_transform(data["Play"])

# print(data)

features_coloumns = ["Outlook","Temperature","Humidity","Wind"]
x = data[features_coloumns]
y = data.Play

# print(x)
# print(y)

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=0)

from sklearn.tree import DecisionTreeClassifier
# classifier = DecisionTreeClassifier(criterion="gini")
classifier = DecisionTreeClassifier(criterion="entropy")
classifier.fit(X_train,y_train)

pred = classifier.predict(X_test) # 0 --> no , 1 --> yes ,outlook [sunny -> 2 , ovrecast -> 0 , rainy -> 1]
# print(pred)

score = classifier.score(X_test,y_test)
print(score)

from sklearn import tree 
tree.plot_tree(classifier)
plt.show()


## RANDOM FOREST CLASSIFICATION IN MACHINE LEARNING --------------->>
# import numpy as np 
# import pandas as pd 
# import matplotlib.pyplot as plt 
# import seaborn as sns 
# from sklearn import datasets
# from sklearn.preprocessing import LabelEncoder


# iris = pd.read_csv("iris.csv")
# # print(iris)

# species = LabelEncoder()
# iris["species"] = species.fit_transform(iris["species"])

# # print(iris.head())

# x = iris[[ "sepal_length" , "sepal_width" , "petal_length" , "petal_width" ]]
# y = iris["species"]

# # print(x)
# # print(y)

# from sklearn.model_selection import train_test_split
# X_train, X_test, y_train, y_test = train_test_split(x,y,test_size=0.3,random_state=0)

# from sklearn.ensemble import RandomForestClassifier
# clf = RandomForestClassifier(n_estimators = 100, criterion = "gini")

# clf.fit(X_train,y_train)
# pred = clf.predict(X_test)
# # print(pred)  # 0 --> setosa , 1 --> versicolor , 2 --> virginica 

# score = clf.score(X_test,y_test)
# # print(score)

# feature_imp = pd.Series(clf.feature_importances_,index=iris.feature_names).sort_values(ascending=False)
# print(feature_imp)