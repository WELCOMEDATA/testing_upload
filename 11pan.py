import pandas as pd 

a=[10,20,30,40,50,60]

print("values of a",a,type(a))

s=pd.Series(a)

print("index of values s",s.index)
print("values of s.values)
print(pd.DataFrame(a))