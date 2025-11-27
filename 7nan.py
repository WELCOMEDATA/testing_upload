

'''
3. pandas - nan value
                           --data type---
python -> none empty_object  nonetype 
pandas -> Nan  missing_values float

Nan -> not a number

'''


import pandas as pd

a=[10,20,30,40,None,50,60,70,80,90]

s= pd.Series(a)

print(s)

print(type(s))

print(len(s))

import numpy as np
names= ["kranthi", np.nan,"GANDAVARAM"]

s=pd.Series(names)

print(s)
print(type(s))

print(len(s))



