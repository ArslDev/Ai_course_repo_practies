import pandas as pd

df = pd.read_excel("sleep.xls", engine="xlrd")
print(df.head())
