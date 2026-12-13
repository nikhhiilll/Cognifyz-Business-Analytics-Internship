
import pandas as pd

df = pd.read_csv("Data_set 2 - Copy.csv")

# Select numerical columns
num_data = df.select_dtypes(include="number")

print("Numerical Columns:")
print(num_data.columns)

print("\nDescriptive Statistics:")
print(num_data.agg(["mean", "median", "std"]))
