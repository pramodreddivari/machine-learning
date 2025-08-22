import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Importing the dataset
dataset = pd.read_csv(r'c:\Users\akash\Downloads\titanic.csv')

# Ensure required columns exist
required_cols = ['Age', 'Pclass', 'Survived', 'Fare']
for col in required_cols:
    if col not in dataset.columns:
        raise ValueError(f"Dataset must contain '{col}' column.")

# Select features and target
features = dataset[['Age', 'Pclass', 'Survived']]
target = dataset[['Fare']]

# Fill NaN values with mean
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy='mean')
features_imputed = imputer.fit_transform(features)
target_imputed = imputer.fit_transform(target)

X = features_imputed
y = target_imputed.ravel()

# Split the dataset
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=1/3, random_state=0)

# Fit Multiple Linear Regression
from sklearn.linear_model import LinearRegression
regressor = LinearRegression()
regressor.fit(X_train, y_train)

# Predict the Test set results
y_pred = regressor.predict(X_test)

# Print coefficients and intercept
print("Coefficients:", regressor.coef_)
print("Intercept:", regressor.intercept_)

# Visualise predictions vs actual
plt.scatter(y_test, y_pred, color='blue')
plt.xlabel('Actual Fare')
plt.ylabel('Predicted Fare')
plt.title('Actual vs Predicted Fare (Test set)')
plt.show()
from sklearn.metrics import mean_squared_error, r2_score
# Calculate and print performance metrics
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)  
print("Mean Squared Error:", mse)
print("R-squared:", r2)     