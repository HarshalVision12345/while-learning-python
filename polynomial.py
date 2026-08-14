# import numpy as np 
# import pandas as pd 
# import matplotlib.pyplot as plt 
# import seaborn as sns 

# salary = pd.read_csv("salary.csv")
# # print(salary)

# x = salary.iloc[:,1:2].values
# y = salary.iloc[:,-1].values

# # print(x,y)
# # plt.plot(x,y)
# # plt.scatter(x,y)
# # plt.show()

# from sklearn.linear_model import LinearRegression
# reg = LinearRegression()
# reg.fit(x,y)

# # print(reg.predict([[6.3]]))

# from sklearn.preprocessing import PolynomialFeatures
# poly = PolynomialFeatures(degree=2)
# x_poly = poly.fit_transform(x)

# reg2 = LinearRegression()
# reg2.fit(x_poly,y)

# print(reg2.predict(poly.fit_transform([[6.3]])))

# --------------------------------------------------------------------------------------------
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 

fuel = pd.read_csv("FuelConsumptionCo2.csv")
print(fuel)