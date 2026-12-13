
import pandas as pd

df = pd.read_csv("Data_set 2 - Copy.csv")

expectations = df["Expect"].value_counts()

print("Investment Expectations:")
print(expectations)
