
import pandas as pd

df = pd.read_csv("Data_set 2 - Copy.csv")

columns = ["Reason_Equity", "Reason_Mutual", "Reason_Bonds", "Reason_FD"]

for col in columns:
    print("\n", col)
    print(df[col].value_counts())
