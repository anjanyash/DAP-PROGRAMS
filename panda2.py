import pandas as pd
print("\n----- 1st panda series -----\n")
s=pd.Series([1,2,3,4,5], index=['a','b','c','d','e'])
print(s)
print("s.values:",s.values)
print("s.index:",s.index)
print("accessing element at index 2:",s[2])