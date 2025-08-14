"""What is Pandas?
Pandas is a Python library used for working with data sets.

It has functions for analyzing, cleaning, exploring, and manipulating data.

The name "Pandas" has a reference to both "Panel Data", and "Python Data Analysis" and was created by Wes McKinney in 2008.

Why Use Pandas?
Pandas allows us to analyze big data and make conclusions based on statistical theories.

Pandas can clean messy data sets, and make them readable and relevant.

Relevant data is very important in data science."""
import pandas as pd
"""d=pd.read_csv("StressLevelDataset.csv")
df=pd.DataFrame(d)
print(df)"""
"""Main Data Structures in pandas

Series → 1D (like a column in Excel)

DataFrame → 2D (like a full Excel sheet)
"""
#creating a series
d=[10,20,30,40]
s=pd.Series(d)
print(s)

s = pd.Series([10, 20, 30], index=['A', 'B', 'C'])
print(s)
#Creating a DataFrame
d={'name':["a","b","c"],
   'age':[1,2,3],
   'marks':[10,20,30]}
df=pd.DataFrame(d)
print(df)

"""#Reading Data from Files
df = pd.read_csv("data.csv")   # Read CSV
df = pd.read_excel("data.xlsx")  # Read Excel

#Viewing Data
df.head()   # First 5 rows
df.tail()   # Last 5 rows
df.shape    # (rows, columns)
df.info()   # Column info
df.describe()  # Summary stats"""
"""
What is a DataFrame?
A Pandas DataFrame is a 2 dimensional data structure, like a 2 dimensional array, or a table with rows and columns.
"""

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

#load data into a DataFrame object:
df = pd.DataFrame(data)

print(df) 
print(df.loc[0])

#use a list of indexes:
print(df.loc[[0, 1]])

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

df = pd.DataFrame(data, index = ["day1", "day2", "day3"])

print(df) 
print(df.loc["day2"])