import pandas as pd

df = pd.read_json('./cars.json')

#Types of the dataframe
print(df.dtypes)

#
print(df.info())

#
print(df.describe(include='all'))