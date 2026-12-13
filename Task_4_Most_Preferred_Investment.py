
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Data_set 2 - Copy.csv")

investment_count = df["Avenue"].value_counts()

print(investment_count)

plt.bar(investment_count.index, investment_count.values)
plt.title("Most Preferred Investment Avenue")
plt.xlabel("Investment Avenue")
plt.ylabel("Number of People")
plt.xticks(rotation=20)
plt.show()
