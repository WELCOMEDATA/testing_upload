import pandas as pd

a=[1,2,3,4,5,6,7,8,9]
val=[10,20,30,40,50,60,70,80,90]
result=pd.Series(val)
print(result)

a=[1,2,3,4,5,6,7,8,9]
val=[10,20,30,40,50,60,70,80,90]
result=pd.Series(val,
                 index=a,
                 name='kranthi'
                 )
print(result)