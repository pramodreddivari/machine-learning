import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

# Load the dataset
dataset = pd.read_csv(r'c:\Users\akash\Downloads\titanic.csv')

# Ensure required columns exist
if 'Age' not in dataset.columns or 'Fare' not in dataset.columns or 'Survived' not in dataset.columns:
    raise ValueError("Dataset must contain 'Age', 'Fare', and 'Survived' columns.")

# Select features and target, fill NaN with mean
features = dataset[['Age', 'Fare']]
target = dataset['Survived']

imputer = SimpleImputer(strategy='mean')
features_imputed = imputer.fit_transform(features)

X = features_imputed
y = target.values

# Split the dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=1/3, random_state=0)

# Fit Naive Bayes model
nb = GaussianNB()
nb.fit(X_train, y_train)

# Predict and evaluate
y_pred = nb.predict(X_test)
print("Naive Bayes accuracy:", accuracy_score(y_test, y_pred))