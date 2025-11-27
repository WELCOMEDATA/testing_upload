import pandas as pd 

a =[10,20,30,40]
b=["Kranthi","kumar","gandavaram","family"]

df = pd.Series(a)
bf = pd.DataFrame(a)
pf=pd.DataFrame(b)

print(bf)
print(df)
print(pf)