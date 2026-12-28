import pandas as pd

df = pd.read_csv("raw_data.csv")

df = df.drop_duplicates()

df["age"] = df["age"].fillna(df["age"].mean())

df["salary"] = df["salary"].fillna(df["salary"].median())

df.to_csv("cleaned_data.csv", index=False)

df.describe().to_csv("summary_report.csv")

print("Data cleaning and reporting complete!")

