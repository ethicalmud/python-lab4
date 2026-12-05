import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []
for _ in range(n):
    line = input().strip()
    while line == "":
        line = input().strip()
    label, sales = line.split()
    records.append({"Label": label, "Sales": float(sales)})

df = pd.DataFrame(records)

plt.figure()
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_line.png")
plt.close()

sns.set_style("whitegrid")
sns.barplot(x="Label", y="Sales", data=df, order=df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.savefig("sales_bar.png")
plt.close()

total = df["Sales"].sum()
max_idx = df["Sales"].idxmax()
print(f"Total Sales: {total:.2f}")
print(f"Highest: {df.loc[max_idx, 'Label']} {df.loc[max_idx, 'Sales']:.2f}")   