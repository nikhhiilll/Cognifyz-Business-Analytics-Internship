
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Data_set 2 - Copy.csv")

source_count = df["Source"].value_counts()

print("Common Information Sources:")
print(source_count)

plt.bar(source_count.index, source_count.values)
plt.title("Common Investment Information Sources")
plt.xlabel("Information Sources")
plt.ylabel("Number of Participants")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()
