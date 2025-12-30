import pandas as pd
s = pd.Series([10, 20, 30], index=['A', 'B', 'C'])
print(s)

data = {
    'Name': ['Anna', 'Luca', 'Marco'], 
    'Age': [23, 30, 27]
    }
df = pd.DataFrame(data)
print(df)

