import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset
dataset = pd.read_csv(r'c:\Users\akash\Downloads\Position_Salaries.csv')

# Select feature and target
X = dataset[['Level']].values
y = dataset['Salary'].values

# Fit Polynomial Regression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

poly_reg = PolynomialFeatures(degree=4)
X_poly = poly_reg.fit_transform(X)

lin_reg = LinearRegression()
lin_reg.fit(X_poly, y)

# Visualize Polynomial Regression results
plt.scatter(X, y, color='red')
plt.plot(X, lin_reg.predict(X_poly), color='blue')
plt.title('Polynomial Regression: Position Level vs Salary')
plt.xlabel('Level')
plt.ylabel('Salary')
plt.show()

# Predict a new result (e.g., Level 6.5)
level = np.array([[6.5]])
level_poly = poly_reg.transform(level)
predicted_salary = lin_reg.predict(level_poly)
print(f"Predicted salary for level 6.5: {predicted_salary[0]}")