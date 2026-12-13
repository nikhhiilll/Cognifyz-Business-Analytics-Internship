
import pandas as pd

df = pd.read_csv("Data_set 2 - Copy.csv")

duration_count = df["Duration"].value_counts()
print("Investment Duration:")
print(duration_count)

duration_values = {
    "Less than 1 year": 0.5,
    "1-3 years": 2,
    "3-5 years": 4,
    "More than 5 years": 6
}

average = df["Duration"].map(duration_values).mean()

print("\nAverage Investment Duration:", average, "years")
