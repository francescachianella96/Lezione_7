import pandas as pd

data = {"Nome":["Anna", "Luca", "Marco"], "Età": [23, 30, 27]}
df = pd.DataFrame(data, index=["a","b","c"])


#iterare sulle righe
for index, row in df.iterrows():
    print (index, row["Nome"], row["Età"])

#iterare con itertuples
for row in df.itertuples():
    print (row.Nome, row.Età)

#iterare su colonne
for col in df:
    print(col)
    print(df[col].head())

#ordinare il db
df.sort_values("Età")

#ordinare il db con valori diversi
df.sort_values(["Età", "Nome"], ascending=["True", "False"])

