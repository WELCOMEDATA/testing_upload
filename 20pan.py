import pandas as pd

df=pd.read_csv("files/sample_orders_1000.csv")

print(df.style)
'''
print(dir(df))
print(df.T)
print(df.shape[1])
print(df.columns)
print(df.values)
print(df.shape)
print(df.size)
print(df.shape[0]*df.shape[1])
print(df.dtypes)
print(df.index)
print(df.shape)
print(df.shape[0])
print(df.shape[1])
print(df)
print(df.to_string())
print(len(df))

print(type(df.columns),df.index)
for column in df.columns:
       print(column)

for ind in df.index:
	print(ind)
 		
'''