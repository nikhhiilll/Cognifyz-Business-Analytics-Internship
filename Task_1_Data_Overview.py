
import pandas as pd

df = pd.read_csv("Data_set 2 - Copy.csv")

# Display dataset details
print(df.head())
print(df.info())
print("Shape:", df.shape)
print("Columns:", df.columns)

# Display statistical summary
print(df.describe())
