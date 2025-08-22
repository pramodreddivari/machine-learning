import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset from the correct path
ds = pd.read_csv(r"c:\Users\akash\Downloads\titanic.csv")

# Display the first 5 rows
"""print(ds.head(10))
print(ds.tail(5))
print(ds.describe())"""

# ...existing code...

"""# Plot Age vs Fare as a scatter plot
plt.scatter(ds['Age'], ds['Fare'])
plt.xlabel('Age')
plt.ylabel('Fare')
plt.title('Age vs Fare')
plt.show()"""
# ...existing code...
#feature matrix
# Select only numeric columns for feature matrix to avoid errors during imputation
"""numeric_features = ds.select_dtypes(include=[np.number]).iloc[:, :-1]
x = numeric_features.values
#target vector
y = ds.iloc[:, -1].values
print(x)
print(y)
print("*************************")
#handling missing values
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(missing_values=np.nan, strategy='mean')
x = imputer.fit_transform(x)
print(x)
print(y)"""
# ...existing code...

# Select all numeric columns (including Fare, Age, etc.)
numeric_features = ds.select_dtypes(include=[np.number])

# Fill NaN values with mean for all numeric columns
from sklearn.impute import SimpleImputer
imputer = SimpleImputer(missing_values=np.nan, strategy='mean')
numeric_features_imputed = imputer.fit_transform(numeric_features)

# If you want x and y separately:
x = numeric_features_imputed[:, :-1]  # All columns except last
y = numeric_features_imputed[:, -1]   # Last column

print(x)
print(y)
# ...existing code...
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
# Identify categorical columns
categorical_cols = ds.select_dtypes(include=['object']).columns.tolist()

# Apply OneHotEncoder to categorical columns using ColumnTransformer
ct = ColumnTransformer(
	transformers=[
		('cat', OneHotEncoder(), categorical_cols)
	],
	remainder='passthrough'
)

# Transform the dataset
x_encoded = ct.fit_transform(ds)

print(x_encoded)
from sklearn.preprocessing import StandardScaler
# Standardize the feature matrix
scaler = StandardScaler()
x_scaled = scaler.fit_transform(x_encoded)
print(x_scaled)

from sklearn.model_selection import train_test_split
# Split the dataset into training and testing sets
x_train, x_test, y_train, y_test = train_test_split(x_scaled, y, test_size=0.2, random_state=42)    
print("Training set shape:", x_train.shape, y_train.shape)
print("Testing set shape:", x_test.shape, y_test.shape)
# Optional: Print the first few rows of the dataset  

