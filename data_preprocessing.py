import numpy as np 
import pandas as pd 

dataset = pd.read_csv("data_preprocessing.csv")
dataset.columns = dataset.columns.str.strip()

# print(dataset)
x = dataset[["country","age","salary"]].values
# print(x)

y = dataset["purchased"].values
# print(y)

from sklearn.impute import SimpleImputer

 #In data science and statistics, an imputer is a tool or method used to fill in missing values in a dataset. Instead of discarding incomplete data, which can reduce the quality of your analysis, imputers help maintain the dataset's integrity by substituting missing entries with estimated values.
# For example, in Python’s scikit-learn library, the SimpleImputer class can replace missing values using strategies like:
# - Mean: fills in with the average of the column
# - Median: uses the middle value
# - Most frequent: fills in with the most common value
# - Constant: replaces with a fixed value you specify

imputer = SimpleImputer(missing_values = np.nan , strategy = "mean")
impute = imputer.fit(x[:,1:3])
x[:,1:3] = impute.transform(x[:,1:3])

# print(x)

from sklearn.preprocessing import LabelEncoder #A label encoder is like a translator for machine learning models—it turns words into numbers.

label_encoder = LabelEncoder()
x[:,0] = label_encoder.fit_transform(x[:,0])
# print(x)

label_encoder_y = LabelEncoder()
y = label_encoder_y.fit_transform(y)
# print(y)

# from sklearn.preprocessing import OneHotEncoder #A OneHotEncoder is a tool used to convert categorical data into a format that machine learning models can understand—specifically, into binary (0 or 1) values.

# one_hot_encoder = OneHotEncoder()
# x = one_hot_encoder.fit_transform(dataset.columns.values.reshape(-1,1)).toarray()
# # print(x)

# from sklearn.compose import ColumnTransformer
# from sklearn.preprocessing import OneHotEncoder

# ct = ColumnTransformer(
#     transformers=[("encoder", OneHotEncoder(), [0])],  # column 0 = 'country'
#     remainder="passthrough"
# )

# x = ct.fit_transform(x)


# from sklearn.model_selection import train_test_split
# x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.3,random_state=0)

# print(x_train)