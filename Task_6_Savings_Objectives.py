
import pandas as pd

df = pd.read_csv("Data_set 2 - Copy.csv")

savings = df["What are your savings objectives?"].value_counts()

print("Savings Objectives:")
print(savings)
