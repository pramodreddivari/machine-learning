import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVR

# Sample data
X = np.arange(1, 11).reshape(-1, 1)   # Features
y = np.array([1.5, 1.7, 3.6, 2.8, 5.1, 6.2, 6.8, 8.0, 8.4, 9.5])  # Target

# Create SVR model with RBF kernel
svr = SVR(kernel='rbf', C=100, epsilon=0.1)
svr.fit(X, y)

# Predict values
y_pred = svr.predict(X)

# Plot
plt.scatter(X, y, color='red', label="Data Points")
plt.plot(X, y_pred, color='blue', label="SVR Regression Line")
plt.xlabel("X")
plt.ylabel("y")
plt.legend()
plt.show()


