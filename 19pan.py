"#Load csv file "

import pandas as pd 

df=pd.read_table("files/sample_orders_1000.tsv")

print(df.info())
print(df.head())
print(df.describe())
