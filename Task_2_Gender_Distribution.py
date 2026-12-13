
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Data_set 2 - Copy.csv")

gender_count = df["gender"].value_counts()

print(gender_count)

plt.bar(gender_count.index, gender_count.values)
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()
