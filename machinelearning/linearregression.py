import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Importing the dataset (use absolute path)
dataset = pd.read_csv(r'c:\Users\akash\Downloads\titanic.csv')

# Ensure 'Age' and 'Fare' columns exist
if 'Age' not in dataset.columns or 'Fare' not in dataset.columns:
    raise ValueError("Dataset must contain 'Age' and 'Fare' columns.")

# Select numeric columns and fill NaN with mean
numeric_features = dataset[['Age', 'Fare']]
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy='mean')
numeric_features_imputed = imputer.fit_transform(numeric_features)

# Use Age as X and Fare as y for simple linear regression
X = numeric_features_imputed[:, 0].reshape(-1, 1)  # Age
y = numeric_features_imputed[:, 1]                 # Fare

# Splitting the dataset into the Training set and Test set
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=1/3, random_state=0)

# Fitting Simple Linear Regression to the Training set
from sklearn.linear_model import LinearRegression
regressor = LinearRegression()
regressor.fit(X_train, y_train)

# Predicting the Test set results
y_pred = regressor.predict(X_test)

# Print coefficients and intercept
print("Coefficients:", regressor.coef_)
print("Intercept:", regressor.intercept_)

# Visualising the Training set results
plt.scatter(X_train, y_train, color='red')
plt.plot(X_train, regressor.predict(X_train), color='blue')
plt.title('Fare vs Age (Training set)')
plt.xlabel('Age')
plt.ylabel('Fare')
plt.show()

# Visualising the Test set results
plt.scatter(X_test, y_test, color='red')
plt.plot(X_test, y_pred, color='blue')
plt.title('Fare vs Age (Test set)')
plt.xlabel('Age')
plt.ylabel('Fare')
plt.show()