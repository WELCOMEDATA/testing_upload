import pandas as pd

a=[
   ["Daniel",17],
   ["raju",32],
   ["kumar",33]
 ]
cols=["Name","age"]
row=[22,33,55]

print(a)

df=pd.DataFrame(a,columns=cols,index =row)

print(df)
