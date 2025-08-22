
import numpy as np
import pandas as pd

dataset = pd.read_csv('./Data.csv')



dataset.head()

dataset.isna().sum()

X= dataset.iloc[: , :-1].values
y= dataset.iloc[: , -1: ].values

from sklearn.model_selection import train_test_split
x_train , x_test , y_train , y_test = train_test_split(X, y , test_size=0.2 , random_state=0)
     

from sklearn.preprocessing import StandardScaler
sc = StandardScaler()


x_train = sc.fit_transform(x_train)
x_test = sc.transform(x_test)
y_train = sc.fit_transform(y_train)


y_train



from sklearn.tree import DecisionTreeRegressor
regressor = DecisionTreeRegressor()
regressor.fit(x_train , y_train)
     

y_pred = regressor.predict(x_test)
print("Predicted values:", y_pred)


y_pred = sc.inverse_transform(y_pred)
y_pred


from sklearn.metrics import r2_score
print(f'The r2 score is : {r2_score(y_test , y_pred)}')

import matplotlib.pyplot as plt
plt.scatter(x_train, y_train, color='red')
plt.scatter(x_test, y_test, color='blue')