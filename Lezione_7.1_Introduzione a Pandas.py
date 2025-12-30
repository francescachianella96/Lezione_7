import pandas as pd

s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])

print(s)

data = {'name': ['Anna', 'Luca', 'Marco'], 'age': [23, 30, 27]}
df = pd.DataFrame(data)
print(df)

# 1. Filtrare i dati

subfilter = df([df["eta"]>25])

# 2. Ordinare i dati

ordered = (df.sort_values("age"))

# 3. Fare statistiche

stats = (df["age"].mean())