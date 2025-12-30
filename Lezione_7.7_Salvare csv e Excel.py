import pandas as pd

data = {"Nome":["Anna", "Luca", "Marco"], "Età": [23, 30, 27]}
df = pd.DataFrame(data, index=["a","b","c"])


with pd.ExcelWriter("multi_foglio.xlx") as writer:
    df.to_excel(writer, sheet_name = "Foglio1")
    df.to_excel(writer, sheet_name = "Foglio2")