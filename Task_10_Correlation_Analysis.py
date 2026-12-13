
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Data_set 2 - Copy.csv")

df["Duration"] = df["Duration"].map({
    "Less than 1 year": 0.5,
    "1-3 years": 2,
    "3-5 years": 4,
    "More than 5 years": 6
})

df["Expect"] = df["Expect"].map({
    "10%-20%": 15,
    "20%-30%": 25,
    "30%-40%": 35
})

data = df[["age", "Duration", "Expect"]]

correlation = data.corr()

print("Correlation Matrix:")
print(correlation)

sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Correlation Analysis")
plt.show()
