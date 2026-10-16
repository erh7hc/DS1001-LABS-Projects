print("Missing:", data["score"].isna().sum())
print("Exactly zero:", data["score"].eq(0).sum())
print(data.loc[data["score"].eq(0)].head())