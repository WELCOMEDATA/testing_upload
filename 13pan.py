import pandas as pd 

a=[1,2,3,4,5,6,7,8,9,0]

s=pd.Series(a)

print(s.head(2))

print(s.tail(2))

print(s[4:6])

print(s.describe())
print(s.info())

print(s.sum())
print(s.count())
print(type(s))
print(s.mean())

print(s.describe().round())
print(s.min(),s.max())

print(s.unique())
print(s.nunique())




