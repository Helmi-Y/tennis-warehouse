import pandas as pd

df = pd.read_csv("2025.csv")

print(df.shape)
print(df.columns)
print(df.head())
print(len(df))
print(df["tourney_name"].nunique())
print(df["winner_name"].nunique() + df["loser_name"].nunique())
