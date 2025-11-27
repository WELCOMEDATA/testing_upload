import pandas as pd
print("pandas")

products=["Nokia","Samsung","Oppo","Iphone"]
prices=[1000,2000,3000,4000]

s=pd.Series(
            prices,
            name = 'mobiles',
	    index= products
            )

print(s)
