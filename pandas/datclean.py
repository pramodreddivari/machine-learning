
"""Data cleaning means fixing bad data in your data set.

Bad data could be:

Empty cells
Data in wrong format
Wrong data
Duplicates"""

import pandas as pd

df = pd.read_csv('data.csv')

df.fillna(130, inplace = True)

df.fillna({"Calories": 130}, inplace=True)
df.drop_duplicates(inplace = True)
#handling missing data

df.dropna()               # Remove rows with NaN
df.fillna(0)              # Replace NaN with 0
df.fillna(df.mean())      # Replace NaN with column mean
 