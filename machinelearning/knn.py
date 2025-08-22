import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Importing the dataset
dataset = pd.read_csv(r'c:\Users\akash\Downloads\titanic.csv')

# Ensure 'Age' and 'Fare' columns exist
if 'Age' not in dataset.columns or 'Fare' not in dataset.columns:
    raise ValueError("Dataset must contain 'Age' and 'Fare' columns.")

# Select numeric columns and fill NaN with mean
numeric_features = dataset[['Age', 'Fare']]
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(strategy='mean')
numeric_features_imputed = imputer.fit_transform(numeric_features)

# Use Age as X and Fare as y for KNN regression
X = numeric_features_imputed[:, 0].reshape(-1, 1)  # Age
y = numeric_features_imputed[:, 1]                 # Fare

# Splitting the dataset into the Training set and Test set
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=1/3, random_state=0)

# Fitting KNN Regression to the Training set
from sklearn.neighbors import KNeighborsRegressor
knn = KNeighborsRegressor(n_neighbors=3)
knn.fit(X_train, y_train)

# Predicting the Test set results
y_pred = knn.predict(X_test)

# Print R2 score
from sklearn.metrics import r2_score
print("KNN R2 score:", r2_score(y_test, y_pred))

# Visualising the Test set results
plt.scatter(X_test, y_test, color='red', label='Actual')
plt.scatter(X_test, y_pred, color='blue', label='Predicted')
plt.title('KNN Regression: Fare vs Age (Test set)')
plt.xlabel('Age')
plt.ylabel('Fare')
plt.legend()
plt.show()