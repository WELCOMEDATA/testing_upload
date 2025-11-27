import pandas as pd

df=pd.read_csv("files/sample_orders_1000.csv")

c=["Customer Name","Product"]

print(df[c])
print(df)

print(df.Quantity.sum())
'''

print(df.index[1])
print(df.describe())
print(df.head())
print(df.Product,df.Quantity)
print(df.nunique())
print(df)
print(df.info())
print(df.describe())
print(df[200:300:5])
print(df.head(6))
print(df)
print(df.to_string())
'''

