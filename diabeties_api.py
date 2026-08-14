import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

# Load dataset
diabetes = pd.read_csv("diabetes.csv")

# Features and target
x = diabetes.iloc[:, :-1]
y = diabetes.iloc[:, -1]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=0)

# Train logistic regression
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "diabetes_model.pkl")

print("✅ Model trained and saved as 'diabetes_model.pkl'")
