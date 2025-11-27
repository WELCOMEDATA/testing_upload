import pandas as pd

df1=pd.read_csv("files/sample_orders_1000.csv")
df = pd.DataFrame()

print(df,df1)
print(df.empty,df1.empty)