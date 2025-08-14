import pandas as pd
#loc label based selection
d={'name':["a","b","c"],
   'age':[1,2,3],
   'marks':[10,20,30]}
df=pd.DataFrame(d,index=["a","b","c"])
print(df.loc["a"])
print(df.loc["a":"b"])
print(df.loc["a":"b",["name","age"]])
print(df.loc[df["marks"]>20])
import pandas as pd

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Age': [25, 30, 35, 40, 28],
    'City': ['New York', 'Paris', 'London', 'Tokyo', 'Berlin']
})

print(df)

print("*********************")
#.iloc position based selection
print(df.iloc[0])
print("*********************")
#Selecting a Single Row
print(df.iloc[1])
print("*********************")
#Selecting a Single Column
print(df.iloc[:,0])
#Selecting a Specific Cell
print(df.iloc[2, 1])   # Row index 2, Column index 1
print(df.iloc[1:4, 0:2])   # Rows 1 to 3, Columns 0 and 1
