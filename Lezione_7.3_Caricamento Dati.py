import pandas as pd

df = pd.read_csv('dati.csv')
print(df.head())

df.to_csv("output.csv", index=False)

df = pd.read_json('dati.json')

from pandas import json_normalize
data = {'person': [{'name': 'Anna', 'age': 23}, {'name': 'Luca', 'age': 30}]}
df = json_normalize(data['person'])

df.to_json('output.json', orient='records')