import pandas as pd

data = {"Nome":["Anna", "Luca", "Marco"], "Età": [23, 30, 27]}
df = pd.DataFrame(data, index=["a","b","c"])
print (df.loc["a"])

# -------------------LOC-------------------

# selezione riga
df.loc["a"]

#selezione di più righe
df.loc[("a", "c")]

#selezione di una colonna
df.loc[:,"Età"]

#selezione di più colonna
df.loc[:,["Nome", "Età"]]

# una cella precisa
df.loc["a", "Nome"]


#stampare la prima riga del db con ILOC
print(df.iloc[0])

# selezione più righe con iloc
df.iloc[0:2]

# selezione colonna con iloc
df.iloc[:,1]

# selezione più colonne on iloc
df.iloc[:, 0:2]

# selezione di una cella precisa
df.iloc [0,1]